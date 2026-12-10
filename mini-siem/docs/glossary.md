# Glossary (DRAFT for Ramon to rewrite in his own words)
- Rewrite glossary and explain MEDIUM and HIGH severity (#PR)

> At least 8 terms, 1-2 sentences each, understandable for a classmate from another field.

# Glossary
 
Short explanations of the terms used in Mini SIEM, written for someone who has never worked with security tools.
 
## SIEM
A SIEM (Security Information and Event Management) tool collects log lines from many systems in one place and looks for suspicious patterns. Our Mini SIEM is a small student version of this idea.
 
## Log line
One line of text that a system writes when something happens. In our app a line looks like this: `2026-11-09 10:15:02 192.0.2.10 FAILED_LOGIN admin`. It contains the time, the source IP, the event and the user name.
 
## Event
The type of thing that happened, for example `FAILED_LOGIN` or `LOGIN_OK`. We count events to see what is going on in the system.
 
## FAILED_LOGIN
An event that means someone tried to log in and the attempt did not work, for example because of a wrong password. Many failed logins in a short time can mean that someone is guessing passwords.
 
## Source IP
The network address of the computer that caused an event. We use it to see which computer is behind many events. The IPs in our sample data are fake (ranges reserved for examples, such as 192.0.2.x).
 
## Parser
The part of the code that reads a log line and splits it into its fields (time, IP, event, user). Lines that do not follow the format are skipped, so one broken line does not crash the app.
 
## Alert
A warning that the app creates when one IP has too many failed logins. It tells us which IP to look at first.
 
## Threshold
The number that decides when something counts as a problem. In our app, an IP gets an alert when it has at least 3 failed logins. The threshold is a parameter, so it can be changed without rewriting the logic.
 
## Severity
How serious an alert is. We use two levels: MEDIUM and HIGH.
 
## MEDIUM
An alert with 3 or 4 failed logins from one IP. It looks suspicious, but it could also be a person who mistyped a password a few times.
 
## HIGH
An alert with 5 or more failed logins from one IP. This is much less likely to be a normal mistake and should be checked first.
 
## Top IPs
A list of the IP addresses that appear most often in the logs. It helps to spot the computers that are the most active.