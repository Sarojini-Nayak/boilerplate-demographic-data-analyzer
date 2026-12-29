import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv('adult.data.csv')

    # Number of people of each race
    race_count = df['race'].value_counts()

    # Average age of men
    average_age_men = round(float(df[df['sex'] == 'Male']['age'].mean()), 1)

    # Percentage with a Bachelor's degree
    percentage_bachelors = round(float((df['education'] == 'Bachelors').mean() * 100), 1)

    # Percentage earning >50K, with and without advanced education
    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    rich = df['salary'] == '>50K'
    higher_education_rich = round(float(rich[higher_education].mean() * 100), 1)
    lower_education_rich = round(float(rich[~higher_education].mean() * 100), 1)

    # Minimum hours per week, and percentage of those workers earning >50K
    min_work_hours = int(df['hours-per-week'].min())
    rich_percentage = round(float(rich[df['hours-per-week'] == min_work_hours].mean() * 100), 1)

    # Country with the highest percentage of >50K earners
    country_rich = rich.groupby(df['native-country']).mean() * 100
    highest_earning_country = country_rich.idxmax()
    highest_earning_country_percentage = round(float(country_rich.max()), 1)

    # Most popular occupation for >50K earners in India
    india_rich = df[(df['native-country'] == 'India') & rich]
    top_IN_occupation = india_rich['occupation'].value_counts().idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }