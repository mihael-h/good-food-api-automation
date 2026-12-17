# Private Good Food Recipe API Automation Test Suite
---

This repository host automation tests for private API wrapper on the original Good Food API from RapidAPI that does not exists anymore.
I leave the test as a demo of automation test suite that showcase the strocture of a project that test small amount of API enpoints.

The project runs over the Pytest and contains.

### Table of Content
#### Root
1. conftest.py - (fixtures, base url, auth and static url)
2. pytest.ini - (pytest configurations)
3. test_bbc_good_food_api.py - (automation API tests suite)
4. run_test_n_times.sh - (simple bash script that loop 10 times a single test)

#### helper (folder)
1. Constants.py - (constans used in the project, mostly for HTML report send from the recipe)
2. EmailUtil.py - (email util used to send the daily recipe in HTML format to different channels as EMAIL, DISCORD, TELEGRAM)
3. HTMLContentUtil.py - (util to build the actual HTML message send to the channels from emailutil.py)
4. ImageUtil.py - (sending the final image build from HTML to the channels)
5. Utils.py - (recipies data utils)
6. redis_util.py - (pickle the daily recipe and save it to remote redis databse server)

#### model (folder)
All models used in the projects - AuthorRecipe, AuthorRecipesPage, ChanelType enum etc.

This is it the project is not maintaned is just a template since the API is not live.

## License
MIT® 

