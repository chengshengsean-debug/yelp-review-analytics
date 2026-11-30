import numpy as np, pandas as pd, os, sys
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(0)
nb, nu, nr = 3000, 5000, 60000
bid = [f'b{i:05d}' for i in range(nb)]; bid[0] = 'eLFfWcdb7VkqNyTONksHiQ'
uid = [f'u{i:05d}' for i in range(nu)]
cities = rng.choice(['Las Vegas', 'Phoenix', 'Toronto', 'Stuttgart'], nb)
cent = {'Las Vegas': (36.17, -115.17), 'Phoenix': (33.45, -112.07), 'Toronto': (43.65, -79.38), 'Stuttgart': (48.776, 9.188)}
lat = [cent[c][0] + rng.normal(0, .05) for c in cities]; lon = [cent[c][1] + rng.normal(0, .05) for c in cities]
pd.DataFrame({'business_id': bid, 'name': ['"Biz %d"' % i for i in range(nb)], 'neighborhood': '', 'address': '"1 St"',
              'city': cities, 'state': 'NV', 'postal_code': '1', 'latitude': lat, 'longitude': lon,
              'stars': rng.choice(np.arange(1, 5.5, .5), nb), 'review_count': rng.integers(3, 500, nb), 'is_open': 1,
              'categories': rng.choice(['Restaurants;Korean;Barbeque', 'Shopping', 'Food;Coffee & Tea', 'Nightlife;Bars'], nb)}
             ).to_csv(f'{out}/yelp_business.csv', index=False)
pd.DataFrame({'business_id': rng.choice(bid, 20000), 'weekday': rng.choice(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], 20000),
              'hour': [f'{h}:00' for h in rng.integers(0, 24, 20000)], 'checkins': rng.integers(1, 20, 20000)}).to_csv(f'{out}/yelp_checkin.csv', index=False)
pd.DataFrame({'user_id': uid, 'name': 'x', 'review_count': rng.geometric(.2, nu), 'yelping_since': '2012-01-01', 'friends': 'None',
              'useful': 0, 'funny': 0, 'cool': 0, 'fans': 0, 'elite': rng.choice(['None', '2015, 2016'], nu, p=[.9, .1]),
              'average_stars': 3.5}).to_csv(f'{out}/yelp_user.csv', index=False)
words = ('great food service meat wait bbq pork korean amazing terrible slow friendly staff rude delicious long table '
         'brisket price good bad love hate cold hot').split()
txt = [' '.join(rng.choice(words, rng.integers(10, 80))) for _ in range(nr)]
bsel = np.where(rng.random(nr) < .05, bid[0], rng.choice(bid, nr))
pd.DataFrame({'review_id': [f'r{i}' for i in range(nr)], 'user_id': rng.choice(uid, nr), 'business_id': bsel,
              'stars': rng.integers(1, 6, nr), 'date': pd.to_datetime('2008-01-01') + pd.to_timedelta(rng.integers(0, 3600, nr), 'D'),
              'text': txt, 'useful': rng.geometric(.3, nr) - 1, 'funny': rng.geometric(.5, nr) - 1, 'cool': rng.geometric(.4, nr) - 1}
             ).assign(date=lambda d: d.date.dt.strftime('%Y-%m-%d')).to_csv(f'{out}/yelp_review.csv', index=False)
