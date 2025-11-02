# ADR 0001: Monolithic Architecture

## Status
Accepted

## Context
The app is supposed to help people find furry conventions around the country by showing them on an interactive map. Users can see how far conventions are from them, get rough estimates for travel costs (gas and flights), check out nearby hotels, and see how many people went last year.

The main features are:
- Showing conventions on the USA map
- Figuring out distances from wherever the user inputs their address
- Estimating driving and flight costs if google has an open API 
- Listing hotels near the convention
- Letting people search and filter conventions

This is just me working on it for eight weeks, and it only needs to run locally on my computer for this class. There's no user login system or anything like that, and I'm not planning to deploy it publicly for now. The goal is to get a working prototype done that shows I understand good software design and egonomics.

## Decision
I'm going with a **monolithic architecture**.

Everything (the API, all the logic, database access, and the web pages) will be part of one FastAPI app running as a single process. I'll use SQLite for the database since it doesn't need a separate server. All the different parts of the app will just call each other directly instead of going through network requests. Although eventually I might potentially scale it up. For now I will focus on functionality of the prototype.

## Consequences

### Good Things
- Easier to get running. just one command to start the whole thing
- Simpler to debug - everything runs together so I can see errors in one place
- Faster to build - I don't have to mess with setting up multiple services or figuring out how they talk to each other
- Less overhead - no need for message queues or complicated deployment tools
- Easier overall - Since this is my first time with all of this tech, I can understand the whole system without dealing with distribution.

### Downsides
- Harder to scale if I ever needed to handle tons of users later down - I'd have to run multiple copies of the entire app, which I most likely won't do.
- Everything's connected - changing one thing might accidentally break something else, as with everything else in software development
- If it crashes, the whole system fails and needs to be fixed.

## Risks
- **Adding too many features** - Even with a simple setup, I could end up with messy code if I try to do too much. Fix: stick to the 12 REQ's I made, I already wrote.
- **Slow performance** - If the map or API calls are laggy, the whole app will feel slow. Fix: cache convention data and only load hotel info when someone actually asks for it instead of running live calls.
- **SQLite limitations** - I looked up that SQLite isn't great with multiple writes happening at once, but this app is mostly just reading data anyway, so it shouldn't be too much.

## Alternatives Considered

### Microservices
With microservices, I'd split everything into separate services - one for the map, one for searching, one for cost estimates, one for data storage. Each would run on its own and talk over HTTP.

**Why I didn't pick this:**
- Way too complicated just for me - microservices are for big teams working on huge systems
- Takes too much time to set up - I'd spend more time configuring services than actually building features
- Harder to debug - tracking down bugs across multiple services is a pain
- We're supposed to focus on design and testing, not distributed systems

### Serverless / Cloud Functions
I could deploy individual functions (like on AWS) that get triggered by API requests.

**Why I didn't pick this:**
- We're suppose to run locally anyways. A risk of running on a cloud is security.
- Serverless functions can be very slow to start up, which would make the map feel very laggy with the limited coding I know
- It adds cost and complexity I don't need for this project

## Conclusion
The monolithic setup makes the most sense here for 1 person. It's fast to develop and easy to run. If I ever wanted to turn this into a real production app later, I could re-code it into microservices, but for now keeping it simple is the solution to make this work.
