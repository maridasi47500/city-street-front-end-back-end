
mkdir templates 
python3 scaffold.py country name
python3 scaffold.py city country_id:references name
python3 scaffold.py street city_id:references name
python3 scaffold.py shop street_id:references name description
python3 scaffold.py backendsecret shop_id:references content
python3 scaffold.py frontendsecret shop_id:references content
python3 scaffold.py joboffer shop_id:references title description
python3 scaffold.py user username country_id:references phone email password
python3 scaffold.py jobofferapply user_id:references joboffer_id:references lettercontent resume
