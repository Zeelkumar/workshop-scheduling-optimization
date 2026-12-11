# Workshop Scheduling Optimization

## Project Overview

A collaborative Operations Analytics project that uses
constraint programming to automate workshop scheduling,
facilitator allocation and room assignments.

## Technologies

- Python
- Google OR-Tools
- CP-SAT Solver
- Pandas
- Microsoft Excel
- Jupyter Notebook

## Dataset

The Excel dataset contains four sheets:

- Facilitators
- Workshops
- Rooms
- Attendees

## Scheduling Framework

- Three working days
- Four time slots per day
- Automated session allocation
- Facilitator conflict prevention
- Room conflict prevention
- Workshop overlap prevention

## Methodology

1. Import and process Excel data.
2. Calculate required workshop sessions.
3. Define binary decision variables.
4. Implement scheduling constraints.
5. Solve using the CP-SAT solver.
6. Export the generated schedule to Excel.

## Results

| Metric | Result |
|---|---|
| Scheduling days | 3 |
| Daily time slots | 4 |
| Available time slots | 12 |
| Solver status | OPTIMAL |
| Output format | Excel |

## Business Applications

- Resource allocation
- Workforce scheduling
- Event management
- Operational planning
- Automated timetable generation

## Limitations

The current model solves a scheduling feasibility problem
without an explicit optimization objective.

Individual room capacity, facilitator qualifications
and availability require additional constraints.

## Author

Zeelkumar Patel

Master's in Data Analytics

University of Niagara Falls Canada

Collaborative academic project.

## Scheduling Visualizations

### Workshop Scheduling Timetable
![Workshop Timetable](images/workshop-timetable.png)

### Facilitator Workload Distribution
![Facilitator Workload](images/facilitator-workload.png)

### Room Usage
![Room Usage](images/room-utilization.png)

### Daily Session Distribution
![Daily Sessions](images/daily-sessions.png)

