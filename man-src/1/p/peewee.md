---
title: "peewee(1)"
name: "peewee"
section: "1"
letter: "p"
url: "/docs/linux/man/1-peewee/"
description: "peewee – peewee Documentation [image]"
---

<p>peewee – peewee Documentation [image]</p>
<p>Peewee is a simple and small ORM. It has few (but expressive) concepts, making it easy to learn and intuitive to use.</p> <ul> <li>a small, expressive ORM</li> <li>python 2.7+ and 3.4+</li> <li>supports sqlite, mysql, mariadb, postgresql.</li> <li>tons of extensions</li>
</ul><p><br/>
[image: postgresql] [image]
<br/> &lt;peewee/database.html#using-postgresql&gt;[image: mysql] [image]
<br/> &lt;peewee/database.html#using-mysql&gt;[image: mariadb] [image]
<br/> &lt;peewee/database.html#using-mariadb&gt;[image: sqlite] [image]
<br/> &lt;peewee/database.html#using-sqlite&gt;</p><p>Peewee's source code hosted on GitHub &lt;https://github.com/coleifer/peewee&gt;.</p>
<p>New to peewee? These may help:</p> <ul> <li>Quickstart</li> <li>Example twitter app</li> <li>Using peewee interactively</li> <li>Models and fields</li> <li>Querying</li> <li>Relationships and joins</li>
</ul><h2>CONTENTS:</h2> <h3>Installing and Testing</h3>
<p>Most users will want to simply install the latest version, hosted on PyPI:</p> 
<pre>pip install peewee
</pre>
<p>Peewee comes with a couple C extensions that will be built if Cython is available.</p> <dl> 
<dt>•</dt> 
<dd>Sqlite extensions, which includes Cython implementations of the SQLite date manipulation functions, the REGEXP operator, and full-text search result ranking algorithms.</dd>
</dl><h3>Installing with git</h3>
<p>The project is hosted at &lt;https://github.com/coleifer/peewee&gt; and can be installed using git:</p> 
<pre>git clone https://github.com/coleifer/peewee.git
cd peewee
python setup.py install
</pre>
<p><b>Note:</b></p> <p>On some systems you may need to use <b>sudo python setup.py install</b> to install peewee system-wide.</p><p>If you would like to build the SQLite extension in a git checkout, you can run:</p> 
<pre># Build the C extension and place shared libraries alongside other modules.
python setup.py build_ext -i
</pre>
<h3>Running tests</h3>
<p>You can test your installation by running the test suite.</p> 
<pre>python runtests.py
</pre>
<p>You can test specific features or specific database drivers using the <b>runtests.py</b> script. To view the available test runner options, use:</p> 
<pre>python runtests.py --help
</pre>
<p><b>Note:</b></p> <p>To run tests against Postgres or MySQL you need to create a database named &quot;peewee_test&quot;. To test the Postgres extension module, you will also want to install the HStore extension in the postgres test database:</p> 
<pre>-- install the hstore extension on the peewee_test postgres db.
CREATE EXTENSION hstore;
</pre>
<h3>Optional dependencies</h3>
<p><b>Note:</b></p> <p>To use Peewee, you typically won't need anything outside the standard library, since most Python distributions are compiled with SQLite support. You can test by running <b>import sqlite3</b> in the Python console. If you wish to use another database, there are many DB-API 2.0-compatible drivers out there, such as <b>pymysql</b> or <b>psycopg2</b> for MySQL and Postgres respectively.</p><ul> <li>Cython &lt;http://cython.org/&gt;: used to expose additional functionality when using SQLite and to implement things like search result ranking in a performant manner. Since the generated C files are included with the package distribution, Cython is no longer required to use the C extensions.</li> <li>apsw &lt;https://github.com/rogerbinns/apsw&gt;: an optional 3rd-party SQLite binding offering greater performance and comprehensive support for SQLite's C APIs. Use with <b>APSWDatabase</b>.</li> <li>gevent &lt;http://www.gevent.org/&gt; is an optional dependency for <b>SqliteQueueDatabase</b> (though it works with <b>threading</b> just fine).</li> <li>BerkeleyDB &lt;http://www.oracle.com/technetwork/database/database-technologies/berkeleydb/downloads/index.html&gt; can be compiled with a SQLite frontend, which works with Peewee. Compiling can be tricky so here are instructions &lt;https://charlesleifer.com/blog/updated-instructions-for-compiling-berkeleydb-with-sqlite-for-use-with-python/&gt;.</li> <li>Lastly, if you use the <i>Flask</i> framework, there are helper extension modules available.</li>
</ul><h3>Note on the SQLite extensions</h3>
<p>Peewee includes two SQLite-specific C extensions which provide additional functionality and improved performance for SQLite database users. Peewee will attempt to determine ahead-of-time if SQLite3 is installed, and only build the SQLite extensions if the SQLite shared-library is available on your system.</p>
<p>If, however, you receive errors like the following when attempting to install Peewee, you can explicitly disable the compilation of the SQLite C extensions by settings the <b>NO_SQLITE</b> environment variable.</p> 
<pre>fatal error: sqlite3.h: No such file or directory
</pre>
<p>Here is how to install Peewee with the SQLite extensions explicitly disabled:</p> 
<pre>$ NO_SQLITE=1 python setup.py install
</pre>
<h3>Quickstart</h3>
<p>This document presents a brief, high-level overview of Peewee's primary features. This guide will cover:</p> <ul> <li>Model Definition</li> <li>Storing data</li> <li>Retrieving Data</li>
</ul><p><b>Note:</b></p> <p>If you'd like something a bit more meaty, there is a thorough tutorial on creating a &quot;twitter&quot;-style web app using peewee and the Flask framework. In the projects <b>examples/</b> folder you can find more self-contained Peewee examples, like a blog app &lt;https://github.com/coleifer/peewee/tree/master/examples/blog&gt;.</p><p>I <b>strongly</b> recommend opening an interactive shell session and running the code. That way you can get a feel for typing in queries.</p> <h3>Model Definition</h3>
<p>Model classes, fields and model instances all map to database concepts:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Object</td> <td>Corresponds to...</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Model class</td> <td>Database table</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field instance</td> <td>Column on a table</td> </tr> <tr> <td style="border-right-style: solid;">Model instance</td> <td>Row in a database table</td> </tr>
</table>
<p>When starting a project with peewee, it's typically best to begin with your data model, by defining one or more <b>Model</b> classes:</p> 
<pre>from peewee import *
db = SqliteDatabase('people.db')
class Person(Model):
    name = CharField()
    birthday = DateField()
    class Meta:
        database = db # This model uses the &quot;people.db&quot; database.
</pre>
<p><b>Note:</b></p> <p>Peewee will automatically infer the database table name from the name of the class. You can override the default name by specifying a <b>table_name</b> attribute in the inner &quot;Meta&quot; class (alongside the <b>database</b> attribute). To learn more about how Peewee generates table names, refer to the Table Names section.</p><p>Also note that we named our model <b>Person</b> instead of <b>People</b>. This is a convention you should follow -- even though the table will contain multiple people, we always name the class using the singular form.</p>
<p>There are lots of field types suitable for storing various types of data. Peewee handles converting between <i>pythonic</i> values and those used by the database, so you can use Python types in your code without having to worry.</p>
<p>Things get interesting when we set up relationships between models using foreign key relationships. This is simple with peewee:</p> 
<pre>class Pet(Model):
    owner = ForeignKeyField(Person, backref='pets')
    name = CharField()
    animal_type = CharField()
    class Meta:
        database = db # this model uses the &quot;people.db&quot; database
</pre>
<p>Now that we have our models, let's connect to the database. Although it's not necessary to open the connection explicitly, it is good practice since it will reveal any errors with your database connection immediately, as opposed to some arbitrary time later when the first query is executed. It is also good to close the connection when you are done -- for instance, a web app might open a connection when it receives a request, and close the connection when it sends the response.</p> 
<pre>db.connect()
</pre>
<p>We'll begin by creating the tables in the database that will store our data. This will create the tables with the appropriate columns, indexes, sequences, and foreign key constraints:</p> 
<pre>db.create_tables([Person, Pet])
</pre>
<h3>Storing data</h3>
<p>Let's begin by populating the database with some people. We will use the <b>save()</b> and <b>create()</b> methods to add and update people's records.</p> 
<pre>from datetime import date
uncle_bob = Person(name='Bob', birthday=date(1960, 1, 15))
uncle_bob.save() # bob is now stored in the database
# Returns: 1
</pre>
<p><b>Note:</b></p> <p>When you call <b>save()</b>, the number of rows modified is returned.</p><p>You can also add a person by calling the <b>create()</b> method, which returns a model instance:</p> 
<pre>grandma = Person.create(name='Grandma', birthday=date(1935, 3, 1))
herb = Person.create(name='Herb', birthday=date(1950, 5, 5))
</pre>
<p>To update a row, modify the model instance and call <b>save()</b> to persist the changes. Here we will change Grandma's name and then save the changes in the database:</p> 
<pre>grandma.name = 'Grandma L.'
grandma.save()  # Update grandma's name in the database.
# Returns: 1
</pre>
<p>Now we have stored 3 people in the database. Let's give them some pets. Grandma doesn't like animals in the house, so she won't have any, but Herb is an animal lover:</p> 
<pre>bob_kitty = Pet.create(owner=uncle_bob, name='Kitty', animal_type='cat')
herb_fido = Pet.create(owner=herb, name='Fido', animal_type='dog')
herb_mittens = Pet.create(owner=herb, name='Mittens', animal_type='cat')
herb_mittens_jr = Pet.create(owner=herb, name='Mittens Jr', animal_type='cat')
</pre>
<p>After a long full life, Mittens sickens and dies. We need to remove him from the database:</p> 
<pre>herb_mittens.delete_instance() # he had a great life
# Returns: 1
</pre>
<p><b>Note:</b></p> <p>The return value of <b>delete_instance()</b> is the number of rows removed from the database.</p><p>Uncle Bob decides that too many animals have been dying at Herb's house, so he adopts Fido:</p> 
<pre>herb_fido.owner = uncle_bob
herb_fido.save()
</pre>
<h3>Retrieving Data</h3>
<p>The real strength of our database is in how it allows us to retrieve data through <i>queries</i>. Relational databases are excellent for making ad-hoc queries.</p> <h3>Getting single records</h3>
<p>Let's retrieve Grandma's record from the database. To get a single record from the database, use <b>Select.get()</b>:</p> 
<pre>grandma = Person.select().where(Person.name == 'Grandma L.').get()
</pre>
<p>We can also use the equivalent shorthand <b>Model.get()</b>:</p> 
<pre>grandma = Person.get(Person.name == 'Grandma L.')
</pre>
<h3>Lists of records</h3>
<p>Let's list all the people in the database:</p> 
<pre>for person in Person.select():
    print(person.name)
# prints:
# Bob
# Grandma L.
# Herb
</pre>
<p>Let's list all the cats and their owner's name:</p> 
<pre>query = Pet.select().where(Pet.animal_type == 'cat')
for pet in query:
    print(pet.name, pet.owner.name)
# prints:
# Kitty Bob
# Mittens Jr Herb
</pre>
<p><b>Attention:</b></p> <p>There is a big problem with the previous query: because we are accessing <b>pet.owner.name</b> and we did not select this relation in our original query, peewee will have to perform an additional query to retrieve the pet's owner. This behavior is referred to as N+1 and it should generally be avoided.</p><p>For an in-depth guide to working with relationships and joins, refer to the Relationships and Joins documentation.</p>
<p>We can avoid the extra queries by selecting both <i>Pet</i> and <i>Person</i>, and adding a <i>join</i>.</p> 
<pre>query = (Pet
         .select(Pet, Person)
         .join(Person)
         .where(Pet.animal_type == 'cat'))
for pet in query:
    print(pet.name, pet.owner.name)
# prints:
# Kitty Bob
# Mittens Jr Herb
</pre>
<p>Let's get all the pets owned by Bob:</p> 
<pre>for pet in Pet.select().join(Person).where(Person.name == 'Bob'):
    print(pet.name)
# prints:
# Kitty
# Fido
</pre>
<p>We can do another cool thing here to get bob's pets. Since we already have an object to represent Bob, we can do this instead:</p> 
<pre>for pet in Pet.select().where(Pet.owner == uncle_bob):
    print(pet.name)
</pre>
<h3>Sorting</h3>
<p>Let's make sure these are sorted alphabetically by adding an <b>order_by()</b> clause:</p> 
<pre>for pet in Pet.select().where(Pet.owner == uncle_bob).order_by(Pet.name):
    print(pet.name)
# prints:
# Fido
# Kitty
</pre>
<p>Let's list all the people now, youngest to oldest:</p> 
<pre>for person in Person.select().order_by(Person.birthday.desc()):
    print(person.name, person.birthday)
# prints:
# Bob 1960-01-15
# Herb 1950-05-05
# Grandma L. 1935-03-01
</pre>
<h3>Combining filter expressions</h3>
<p>Peewee supports arbitrarily-nested expressions. Let's get all the people whose birthday was either:</p> <ul> <li>before 1940 (grandma)</li> <li>after 1959 (bob)</li>
</ul>
<pre>d1940 = date(1940, 1, 1)
d1960 = date(1960, 1, 1)
query = (Person
         .select()
         .where((Person.birthday &lt; d1940) | (Person.birthday &gt; d1960)))
for person in query:
    print(person.name, person.birthday)
# prints:
# Bob 1960-01-15
# Grandma L. 1935-03-01
</pre>
<p>Now let's do the opposite. People whose birthday is between 1940 and 1960 (inclusive of both years):</p> 
<pre>query = (Person
         .select()
         .where(Person.birthday.between(d1940, d1960)))
for person in query:
    print(person.name, person.birthday)
# prints:
# Herb 1950-05-05
</pre>
<h3>Aggregates and Prefetch</h3>
<p>Now let's list all the people <i>and</i> how many pets they have:</p> 
<pre>for person in Person.select():
    print(person.name, person.pets.count(), 'pets')
# prints:
# Bob 2 pets
# Grandma L. 0 pets
# Herb 1 pets
</pre>
<p>Once again we've run into a classic example of N+1 query behavior. In this case, we're executing an additional query for every <b>Person</b> returned by the original <b>SELECT</b>! We can avoid this by performing a <i>JOIN</i> and using a SQL function to aggregate the results.</p> 
<pre>query = (Person
         .select(Person, fn.COUNT(Pet.id).alias('pet_count'))
         .join(Pet, JOIN.LEFT_OUTER)  # include people without pets.
         .group_by(Person)
         .order_by(Person.name))
for person in query:
    # &quot;pet_count&quot; becomes an attribute on the returned model instances.
    print(person.name, person.pet_count, 'pets')
# prints:
# Bob 2 pets
# Grandma L. 0 pets
# Herb 1 pets
</pre>
<p><b>Note:</b></p> <p>Peewee provides a magical helper <b>fn()</b>, which can be used to call any SQL function. In the above example, <b>fn.COUNT(Pet.id).alias('pet_count')</b> would be translated into <b>COUNT(pet.id) AS pet_count</b>.</p><p>Now let's list all the people and the names of all their pets. As you may have guessed, this could easily turn into another N+1 situation if we're not careful.</p>
<p>Before diving into the code, consider how this example is different from the earlier example where we listed all the pets and their owner's name. A pet can only have one owner, so when we performed the join from <b>Pet</b> to <b>Person</b>, there was always going to be a single match. The situation is different when we are joining from <b>Person</b> to <b>Pet</b> because a person may have zero pets or they may have several pets. Because we're using a relational databases, if we were to do a join from <b>Person</b> to <b>Pet</b> then every person with multiple pets would be repeated, once for each pet.</p>
<p>It would look like this:</p> 
<pre>query = (Person
         .select(Person, Pet)
         .join(Pet, JOIN.LEFT_OUTER)
         .order_by(Person.name, Pet.name))
for person in query:
    # We need to check if they have a pet instance attached, since not all
    # people have pets.
    if hasattr(person, 'pet'):
        print(person.name, person.pet.name)
    else:
        print(person.name, 'no pets')
# prints:
# Bob Fido
# Bob Kitty
# Grandma L. no pets
# Herb Mittens Jr
</pre>
<p>Usually this type of duplication is undesirable. To accommodate the more common (and intuitive) workflow of listing a person and attaching <b>a list</b> of that person's pets, we can use a special method called <b>prefetch()</b>:</p> 
<pre>query = Person.select().order_by(Person.name).prefetch(Pet)
for person in query:
    print(person.name)
    for pet in person.pets:
        print('  *', pet.name)
# prints:
# Bob
#   * Kitty
#   * Fido
# Grandma L.
# Herb
#   * Mittens Jr
</pre>
<h3>SQL Functions</h3>
<p>One last query. This will use a SQL function to find all people whose names start with either an upper or lower-case <i>G</i>:</p> 
<pre>expression = fn.Lower(fn.Substr(Person.name, 1, 1)) == 'g'
for person in Person.select().where(expression):
    print(person.name)
# prints:
# Grandma L.
</pre>
<p>This is just the basics! You can make your queries as complex as you like. Check the documentation on Querying for more info.</p> <h3>Database</h3>
<p>We're done with our database, let's close the connection:</p> 
<pre>db.close()
</pre>
<p>In an actual application, there are some established patterns for how you would manage your database connection lifetime. For example, a web application will typically open a connection at start of request, and close the connection after generating the response. A connection pool can help eliminate latency associated with startup costs.</p>
<p>To learn about setting up your database, see the Database documentation, which provides many examples. Peewee also supports configuring the database at run-time as well as setting or changing the database at any time.</p> <h3>Working with existing databases</h3>
<p>If you already have a database, you can autogenerate peewee models using pwiz, a model generator. For instance, if I have a postgresql database named <i>charles_blog</i>, I might run:</p> 
<pre>python -m pwiz -e postgresql charles_blog &gt; blog_models.py
</pre>
<h3>What next?</h3>
<p>That's it for the quickstart. If you want to look at a full web-app, check out the Example app.</p> <h3>Example app</h3>
<p>We'll be building a simple <i>twitter</i>-like site. The source code for the example can be found in the <b>examples/twitter</b> directory. You can also browse the source-code &lt;https://github.com/coleifer/peewee/tree/master/examples/twitter&gt; on github. There is also an example blog app &lt;https://github.com/coleifer/peewee/tree/master/examples/blog&gt; if that's more to your liking, however it is not covered in this guide.</p>
<p>The example app uses the flask &lt;http://flask.pocoo.org/&gt; web framework which is very easy to get started with. If you don't have flask already, you will need to install it to run the example:</p> 
<pre>pip install flask
</pre>
<h3>Running the example</h3>
<p>[image]</p>
<p>After ensuring that flask is installed, <b>cd</b> into the twitter example directory and execute the <b>run_example.py</b> script:</p> 
<pre>python run_example.py
</pre>
<p>The example app will be accessible at &lt;http://localhost:5000/&gt;</p> <h3>Diving into the code</h3>
<p>For simplicity all example code is contained within a single module, <b>examples/twitter/app.py</b>. For a guide on structuring larger Flask apps with peewee, check out Structuring Flask Apps &lt;https://charlesleifer.com/blog/structuring-flask-apps-a-how-to-for-those-coming-from-django/&gt;.</p> <h3>Models</h3>
<p>In the spirit of the popular web framework Django, peewee uses declarative model definitions. If you're not familiar with Django, the idea is that you declare a model class for each table. The model class then defines one or more field attributes which correspond to the table's columns. For the twitter clone, there are just three models:</p> <dl> 
<dt><b><i>User</i>:</b></dt> 
<dd>Represents a user account and stores the username and password, an email address for generating avatars using <i>gravatar</i>, and a datetime field indicating when that account was created.</dd> 
<dt><b><i>Relationship</i>:</b></dt> 
<dd>This is a utility model that contains two foreign-keys to the <i>User</i> model and stores which users follow one another.</dd> 
<dt><b><i>Message</i>:</b></dt> 
<dd>Analogous to a tweet. The Message model stores the text content of the tweet, when it was created, and who posted it (foreign key to User).</dd>
</dl><p>If you like UML, these are the tables and relationships: [image]</p>
<p>In order to create these models we need to instantiate a <b>SqliteDatabase</b> object. Then we define our model classes, specifying the columns as <b>Field</b> instances on the class.</p> 
<pre># create a peewee database instance -- our models will use this database to
# persist information
database = SqliteDatabase(DATABASE)
# model definitions -- the standard &quot;pattern&quot; is to define a base model class
# that specifies which database to use.  then, any subclasses will automatically
# use the correct storage.
class BaseModel(Model):
    class Meta:
        database = database
# the user model specifies its fields (or columns) declaratively, like django
class User(BaseModel):
    username = CharField(unique=True)
    password = CharField()
    email = CharField()
    join_date = DateTimeField()
# this model contains two foreign keys to user -- it essentially allows us to
# model a &quot;many-to-many&quot; relationship between users.  by querying and joining
# on different columns we can expose who a user is &quot;related to&quot; and who is
# &quot;related to&quot; a given user
class Relationship(BaseModel):
    from_user = ForeignKeyField(User, backref='relationships')
    to_user = ForeignKeyField(User, backref='related_to')
    class Meta:
        # `indexes` is a tuple of 2-tuples, where the 2-tuples are
        # a tuple of column names to index and a boolean indicating
        # whether the index is unique or not.
        indexes = (
            # Specify a unique multi-column index on from/to-user.
            (('from_user', 'to_user'), True),
        )
# a dead simple one-to-many relationship: one user has 0..n messages, exposed by
# the foreign key. a users messages will be accessible as a special attribute,
# User.messages.
class Message(BaseModel):
    user = ForeignKeyField(User, backref='messages')
    content = TextField()
    pub_date = DateTimeField()
</pre>
<p><b>Note:</b></p> <p>Note that we create a <i>BaseModel</i> class that simply defines what database we would like to use. All other models then extend this class and will also use the correct database connection.</p><p>Peewee supports many different field types which map to different column types commonly supported by database engines. Conversion between python types and those used in the database is handled transparently, allowing you to use the following in your application:</p> <ul> <li>Strings (unicode or otherwise)</li> <li>Integers, floats, and <b>Decimal</b> numbers.</li> <li>Boolean values</li> <li>Dates, times and datetimes</li> <li><b>None</b> (NULL)</li> <li>Binary data</li>
</ul><h3>Creating tables</h3>
<p>In order to start using the models, its necessary to create the tables. This is a one-time operation and can be done quickly using the interactive interpreter. We can create a small helper function to accomplish this:</p> 
<pre>def create_tables():
    with database:
        database.create_tables([User, Relationship, Message])
</pre>
<p>Open a python shell in the directory alongside the example app and execute the following:</p> 
<pre>&gt;&gt;&gt; from app import *
&gt;&gt;&gt; create_tables()
</pre>
<p><b>Note:</b></p> <p>If you encounter an <i>ImportError</i> it means that either <i>flask</i> or <i>peewee</i> was not found and may not be installed correctly. Check the Installing and Testing document for instructions on installing peewee.</p><p>Every model has a <b>create_table()</b> classmethod which runs a SQL <i>CREATE TABLE</i> statement in the database. This method will create the table, including all columns, foreign-key constraints, indexes, and sequences. Usually this is something you'll only do once, whenever a new model is added.</p>
<p>Peewee provides a helper method <b>Database.create_tables()</b> which will resolve inter-model dependencies and call <b>create_table()</b> on each model, ensuring the tables are created in order.</p>
<p><b>Note:</b></p> <p>Adding fields after the table has been created will require you to either drop the table and re-create it or manually add the columns using an <i>ALTER TABLE</i> query.</p><p>Alternatively, you can use the schema migrations extension to alter your database schema using Python.</p>
<h3>Establishing a database connection</h3>
<p>You may have noticed in the above model code that there is a class defined on the base model named <i>Meta</i> that sets the <b>database</b> attribute. Peewee allows every model to specify which database it uses. There are many Meta options you can specify which control the behavior of your model.</p>
<p>This is a peewee idiom:</p> 
<pre>DATABASE = 'tweepee.db'
# Create a database instance that will manage the connection and
# execute queries
database = SqliteDatabase(DATABASE)
# Create a base-class all our models will inherit, which defines
# the database we'll be using.
class BaseModel(Model):
    class Meta:
        database = database
</pre>
<p>When developing a web application, it's common to open a connection when a request starts, and close it when the response is returned. <b>You should always</b> <b>manage your connections explicitly</b>. For instance, if you are using a connection pool, connections will only be recycled correctly if you call <b>connect()</b> and <b>close()</b>.</p>
<p>We will tell flask that during the request/response cycle we need to create a connection to the database. Flask provides some handy decorators to make this a snap:</p> 
<pre>@app.before_request
def before_request():
    database.connect()
@app.after_request
def after_request(response):
    database.close()
    return response
</pre>
<p><b>Note:</b></p> <p>Peewee uses thread local storage to manage connection state, so this pattern can be used with multi-threaded WSGI servers.</p><h3>Making queries</h3>
<p>In the <i>User</i> model there are a few instance methods that encapsulate some user-specific functionality:</p> <ul> <li><b>following()</b>: who is this user following?</li> <li><b>followers()</b>: who is following this user?</li>
</ul><p>These methods are similar in their implementation but with an important difference in the SQL <i>JOIN</i> and <i>WHERE</i> clauses:</p> 
<pre>def following(self):
    # query other users through the &quot;relationship&quot; table
    return (User
            .select()
            .join(Relationship, on=Relationship.to_user)
            .where(Relationship.from_user == self)
            .order_by(User.username))
def followers(self):
    return (User
            .select()
            .join(Relationship, on=Relationship.from_user)
            .where(Relationship.to_user == self)
            .order_by(User.username))
</pre>
<h3>Creating new objects</h3>
<p>When a new user wants to join the site we need to make sure the username is available, and if so, create a new <i>User</i> record. Looking at the <i>join()</i> view, we can see that our application attempts to create the User using <b>Model.create()</b>. We defined the <i>User.username</i> field with a unique constraint, so if the username is taken the database will raise an <b>IntegrityError</b>.</p> 
<pre>try:
    with database.atomic():
        # Attempt to create the user. If the username is taken, due to the
        # unique constraint, the database will raise an IntegrityError.
        user = User.create(
            username=request.form['username'],
            password=md5(request.form['password']).hexdigest(),
            email=request.form['email'],
            join_date=datetime.datetime.now())
    # mark the user as being 'authenticated' by setting the session vars
    auth_user(user)
    return redirect(url_for('homepage'))
except IntegrityError:
    flash('That username is already taken')
</pre>
<p>We will use a similar approach when a user wishes to follow someone. To indicate a following relationship, we create a row in the <i>Relationship</i> table pointing from one user to another. Due to the unique index on <b>from_user</b> and <b>to_user</b>, we will be sure not to end up with duplicate rows:</p> 
<pre>user = get_object_or_404(User, username=username)
try:
    with database.atomic():
        Relationship.create(
            from_user=get_current_user(),
            to_user=user)
except IntegrityError:
    pass
</pre>
<h3>Performing subqueries</h3>
<p>If you are logged-in and visit the twitter homepage, you will see tweets from the users that you follow. In order to implement this cleanly, we can use a subquery:</p>
<p><b>Note:</b></p> <p>The subquery, <b>user.following()</b>, by default would ordinarily select all the columns on the <b>User</b> model. Because we're using it as a subquery, peewee will only select the primary key.</p>
<pre># python code
user = get_current_user()
messages = (Message
            .select()
            .where(Message.user.in_(user.following()))
            .order_by(Message.pub_date.desc()))
</pre>
<p>This code corresponds to the following SQL query:</p> 
<pre>SELECT t1.&quot;id&quot;, t1.&quot;user_id&quot;, t1.&quot;content&quot;, t1.&quot;pub_date&quot;
FROM &quot;message&quot; AS t1
WHERE t1.&quot;user_id&quot; IN (
    SELECT t2.&quot;id&quot;
    FROM &quot;user&quot; AS t2
    INNER JOIN &quot;relationship&quot; AS t3
        ON t2.&quot;id&quot; = t3.&quot;to_user_id&quot;
    WHERE t3.&quot;from_user_id&quot; = ?
)
</pre>
<h3>Other topics of interest</h3>
<p>There are a couple other neat things going on in the example app that are worth mentioning briefly.</p> <dl> 
<dt>•</dt> 
<dd>Support for paginating lists of results is implemented in a simple function called <b>object_list</b> (after it's corollary in Django). This function is used by all the views that return lists of objects.</dd>
</dl> 
<pre>def object_list(template_name, qr, var_name='object_list', **kwargs):
    kwargs.update(
        page=int(request.args.get('page', 1)),
        pages=qr.count() / 20 + 1)
    kwargs[var_name] = qr.paginate(kwargs['page'])
    return render_template(template_name, **kwargs)
</pre>
<dl> 
<dt>•</dt> 
<dd>Simple authentication system with a <b>login_required</b> decorator. The first function simply adds user data into the current session when a user successfully logs in. The decorator <b>login_required</b> can be used to wrap view functions, checking for whether the session is authenticated and if not redirecting to the login page.</dd>
</dl> 
<pre>def auth_user(user):
    session['logged_in'] = True
    session['user'] = user
    session['username'] = user.username
    flash('You are logged in as %s' % (user.username))
def login_required(f):
    @wraps(f)
    def inner(*args, **kwargs):
        if not session.get('logged_in'):
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return inner
</pre>
<dl> 
<dt>•</dt> 
<dd>Return a 404 response instead of throwing exceptions when an object is not found in the database.</dd>
</dl> 
<pre>def get_object_or_404(model, *expressions):
    try:
        return model.get(*expressions)
    except model.DoesNotExist:
        abort(404)
</pre>
<p><b>Note:</b></p> <p>To avoid having to frequently copy/paste <b>object_list()</b> or <b>get_object_or_404()</b>, these functions are included as part of the playhouse flask extension module.</p> 
<pre>from playhouse.flask_utils import get_object_or_404, object_list
</pre>
<h3>More examples</h3>
<p>There are more examples included in the peewee examples directory &lt;https://github.com/coleifer/peewee/blob/master/examples/&gt;, including:</p> <ul> <li>Example blog app &lt;https://github.com/coleifer/peewee/tree/master/examples/blog&gt; using Flask and peewee. Also see accompanying blog post &lt;https://charlesleifer.com/blog/how-to-make-a-flask-blog-in-one-hour-or-less/&gt;.</li> <li>An encrypted command-line diary &lt;https://github.com/coleifer/peewee/blob/master/examples/diary.py&gt;. There is a companion blog post &lt;https://charlesleifer.com/blog/dear-diary-an-encrypted-command-line-diary-with-python/&gt; you might enjoy as well.</li> <li>Analytics web-service &lt;https://github.com/coleifer/peewee/tree/master/examples/analytics&gt; (like a lite version of Google Analytics). Also check out the companion blog post &lt;https://charlesleifer.com/blog/saturday-morning-hacks-building-an-analytics-app-with-flask/&gt;.</li>
</ul><p><b>Note:</b></p> <p>Like these snippets and interested in more? Check out flask-peewee &lt;https://github.com/coleifer/flask-peewee&gt; - a flask plugin that provides a django-like Admin interface, RESTful API, Authentication and more for your peewee models.</p><h3>Using Peewee Interactively</h3>
<p>Peewee contains helpers for working interactively from a Python interpreter or something like a Jupyter notebook. For this example, we'll assume that we have a pre-existing Sqlite database with the following simple schema:</p> 
<pre>CREATE TABLE IF NOT EXISTS &quot;event&quot; (
    &quot;id&quot; INTEGER NOT NULL PRIMARY KEY,
    &quot;key&quot; TEXT NOT NULL,
    &quot;timestamp&quot; DATETIME NOT NULL,
    &quot;metadata&quot; TEXT NOT NULL);
</pre>
<p>To experiment with querying this database from an interactive interpreter session, we would start our interpreter and import the following helpers:</p> <ul> <li><b>peewee.SqliteDatabase</b> - to reference the &quot;events.db&quot;</li> <li><b>playhouse.reflection.generate_models</b> - to generate models from an existing database.</li> <li><b>playhouse.reflection.print_model</b> - to view the model definition.</li> <li><b>playhouse.reflection.print_table_sql</b> - to view the table SQL.</li>
</ul><p>Our terminal session might look like this:</p> 
<pre>&gt;&gt;&gt; from peewee import SqliteDatabase
&gt;&gt;&gt; from playhouse.reflection import generate_models, print_model, print_table_sql
&gt;&gt;&gt;
</pre>
<p>The <b>generate_models()</b> function will introspect the database and generate model classes for all the tables that are found. This is a handy way to get started and can save a lot of typing. The function returns a dictionary keyed by the table name, with the generated model as the corresponding value:</p> 
<pre>&gt;&gt;&gt; db = SqliteDatabase('events.db')
&gt;&gt;&gt; models = generate_models(db)
&gt;&gt;&gt; list(models.items())
[('events', &lt;Model: event&gt;)]
&gt;&gt;&gt; globals().update(models)  # Inject models into global namespace.
&gt;&gt;&gt; event
&lt;Model: event&gt;
</pre>
<p>To take a look at the model definition, which lists the model's fields and data-type, we can use the <b>print_model()</b> function:</p> 
<pre>&gt;&gt;&gt; print_model(event)
event
  id AUTO
  key TEXT
  timestamp DATETIME
  metadata TEXT
</pre>
<p>We can also generate a SQL <b>CREATE TABLE</b> for the introspected model, if you find that easier to read. This should match the actual table definition in the introspected database:</p> 
<pre>&gt;&gt;&gt; print_table_sql(event)
CREATE TABLE IF NOT EXISTS &quot;event&quot; (
  &quot;id&quot; INTEGER NOT NULL PRIMARY KEY,
  &quot;key&quot; TEXT NOT NULL,
  &quot;timestamp&quot; DATETIME NOT NULL,
  &quot;metadata&quot; TEXT NOT NULL)
</pre>
<p>Now that we are familiar with the structure of the table we're working with, we can run some queries on the generated <b>event</b> model:</p> 
<pre>&gt;&gt;&gt; for e in event.select().order_by(event.timestamp).limit(5):
...     print(e.key, e.timestamp)
...
e00 2019-01-01 00:01:00
e01 2019-01-01 00:02:00
e02 2019-01-01 00:03:00
e03 2019-01-01 00:04:00
e04 2019-01-01 00:05:00
&gt;&gt;&gt; event.select(fn.MIN(event.timestamp), fn.MAX(event.timestamp)).scalar(as_tuple=True)
(datetime.datetime(2019, 1, 1, 0, 1), datetime.datetime(2019, 1, 1, 1, 0))
&gt;&gt;&gt; event.select().count()  # Or, len(event)
60
</pre>
<p>For more information about these APIs and other similar reflection utilities, see the Reflection section of the playhouse extensions document.</p>
<p>To generate an actual Python module containing model definitions for an existing database, you can use the command-line pwiz tool. Here is a quick example:</p> 
<pre>$ pwiz -e sqlite events.db &gt; events.py
</pre>
<p>The <b>events.py</b> file will now be an import-able module containing a database instance (referencing the <b>events.db</b>) along with model definitions for any tables found in the database. <b>pwiz</b> does some additional nice things like introspecting indexes and adding proper flags for <b>NULL</b>/<b>NOT NULL</b> constraints, etc.</p>
<p>The APIs discussed in this section:</p> <ul> <li><b>generate_models()</b></li> <li><b>print_model()</b></li> <li><b>print_table_sql()</b></li>
</ul><p>More low-level APIs are also available on the <b>Database</b> instance:</p> <ul> <li><b>Database.get_tables()</b></li> <li><b>Database.get_indexes()</b></li> <li><b>Database.get_columns()</b> (for a given table)</li> <li><b>Database.get_primary_keys()</b> (for a given table)</li> <li><b>Database.get_foreign_keys()</b> (for a given table)</li>
</ul><h3>Contributing</h3>
<p>In order to continually improve, Peewee needs the help of developers like you. Whether it's contributing patches, submitting bug reports, or just asking and answering questions, you are helping to make Peewee a better library.</p>
<p>In this document I'll describe some of the ways you can help.</p> <h3>Patches</h3>
<p>Do you have an idea for a new feature, or is there a clunky API you'd like to improve? Before coding it up and submitting a pull-request, open a new issue &lt;https://github.com/coleifer/peewee/issues/new&gt; on GitHub describing your proposed changes. This doesn't have to be anything formal, just a description of what you'd like to do and why.</p>
<p>When you're ready, you can submit a pull-request with your changes. Successful patches will have the following:</p> <ul> <li>Unit tests.</li> <li>Documentation, both prose form and general API documentation.</li> <li>Code that conforms stylistically with the rest of the Peewee codebase.</li>
</ul><h3>Bugs</h3>
<p>If you've found a bug, please check to see if it has already been reported &lt;https://github.com/coleifer/peewee/issues/&gt;, and if not create an issue on GitHub &lt;https://github.com/coleifer/peewee/issues/new&gt;. The more information you include, the more quickly the bug will get fixed, so please try to include the following:</p> <ul> <li>Traceback and the error message (please format your code &lt;https://help.github.com/articles/markdown-basics/&gt;!)</li> <li>Relevant portions of your code or code to reproduce the error</li> <li>Peewee version: <b>python -c &quot;from peewee import __version__; print(__version__)&quot;</b></li> <li>Which database you're using</li>
</ul><p>If you have found a bug in the code and submit a failing test-case, then hats-off to you, you are a hero!</p> <h3>Questions</h3>
<p>If you have questions about how to do something with peewee, then I recommend either:</p> <ul> <li>Ask on StackOverflow. I check SO just about every day for new peewee questions and try to answer them. This has the benefit also of preserving the question and answer for other people to find.</li> <li>Ask on the mailing list, &lt;https://groups.google.com/group/peewee-orm&gt;</li>
</ul><h3>Database</h3>
<p>The Peewee <b>Database</b> object represents a connection to a database. The <b>Database</b> class is instantiated with all the information needed to open a connection to a database, and then can be used to:</p> <ul> <li>Open and close connections.</li> <li>Execute queries.</li> <li>Manage transactions (and savepoints).</li> <li>Introspect tables, columns, indexes, and constraints.</li>
</ul><p>Peewee comes with support for SQLite, MySQL, MariaDB and Postgres. Each database class provides some basic, database-specific configuration options.</p> 
<pre>from peewee import *
# SQLite database using WAL journal mode and 64MB cache.
sqlite_db = SqliteDatabase('/path/to/app.db', pragmas={
    'journal_mode': 'wal',
    'cache_size': -1024 * 64})
# Connect to a MySQL database on network.
mysql_db = MySQLDatabase('my_app', user='app', password='db_password',
                         host='10.1.0.8', port=3306)
# Connect to a Postgres database.
pg_db = PostgresqlDatabase('my_app', user='postgres', password='secret',
                           host='10.1.0.9', port=5432)
</pre>
<p>Peewee provides advanced support for SQLite, Postgres and others via database-specific extension modules. To use the extended-functionality, import the appropriate database-specific module and use the database class provided:</p> 
<pre>from playhouse.sqlite_ext import SqliteExtDatabase
# Use SQLite (will register a REGEXP function and set busy timeout to 3s).
db = SqliteExtDatabase('/path/to/app.db', regexp_function=True, timeout=3,
                       pragmas={'journal_mode': 'wal'})
from playhouse.postgres_ext import PostgresqlExtDatabase
# Use Postgres (and register hstore extension).
db = PostgresqlExtDatabase('my_app', user='postgres', register_hstore=True)
</pre>
<p>For more information on database extensions, see:</p> <ul> <li>Postgresql Extensions</li> <li>SQLite Extensions</li> <li>Sqlcipher backend (encrypted SQLite database).</li> <li>apsw, an advanced sqlite driver</li> <li>SqliteQ</li>
</ul><h3>Initializing a Database</h3>
<p>The <b>Database</b> initialization method expects the name of the database as the first parameter. Subsequent keyword arguments are passed to the underlying database driver when establishing the connection, allowing you to pass vendor-specific parameters easily.</p>
<p>For instance, with Postgresql it is common to need to specify the <b>host</b>, <b>user</b> and <b>password</b> when creating your connection. These are not standard Peewee <b>Database</b> parameters, so they will be passed directly back to <b>psycopg2</b> when creating connections:</p> 
<pre>db = PostgresqlDatabase(
    'database_name',  # Required by Peewee.
    user='postgres',  # Will be passed directly to psycopg2.
    password='secret',  # Ditto.
    host='db.mysite.com')  # Ditto.
</pre>
<p>As another example, the <b>pymysql</b> driver accepts a <b>charset</b> parameter which is not a standard Peewee <b>Database</b> parameter. To set this value, simply pass in <b>charset</b> alongside your other values:</p> 
<pre>db = MySQLDatabase('database_name', user='www-data', charset='utf8mb4')
</pre>
<p>Consult your database driver's documentation for the available parameters:</p> <ul> <li>Postgres: psycopg2 &lt;https://www.psycopg.org/docs/module.html#psycopg2.connect&gt;</li> <li>MySQL: pymysql &lt;https://github.com/PyMySQL/PyMySQL/blob/f08f01fe8a59e8acfb5f5add4a8fe874bec2a196/pymysql/connections.py#L494-L513&gt;</li> <li>MySQL: mysqlclient &lt;https://github.com/PyMySQL/mysqlclient&gt;</li> <li>SQLite: sqlite3 &lt;https://docs.python.org/2/library/sqlite3.html#sqlite3.connect&gt;</li>
</ul><h3>Using Postgresql</h3>
<p>To connect to a Postgresql database, we will use <b>PostgresqlDatabase</b>. The first parameter is always the name of the database, and after that you can specify arbitrary psycopg2 parameters &lt;https://www.psycopg.org/docs/module.html#psycopg2.connect&gt;.</p> 
<pre>psql_db = PostgresqlDatabase('my_database', user='postgres')
class BaseModel(Model):
    &quot;&quot;&quot;A base model that will use our Postgresql database&quot;&quot;&quot;
    class Meta:
        database = psql_db
class User(BaseModel):
    username = CharField()
</pre>
<p>The Playhouse, extensions to Peewee contains a Postgresql extension module which provides many postgres-specific features such as:</p> <ul> <li>Arrays</li> <li>HStore</li> <li>JSON</li> <li>Server-side cursors</li> <li>And more!</li>
</ul><p>If you would like to use these awesome features, use the <b>PostgresqlExtDatabase</b> from the <b>playhouse.postgres_ext</b> module:</p> 
<pre>from playhouse.postgres_ext import PostgresqlExtDatabase
psql_db = PostgresqlExtDatabase('my_database', user='postgres')
</pre>
<h3>Isolation level</h3>
<p>As of Peewee 3.9.7, the isolation level can be specified as an initialization parameter, using the symbolic constants in <b>psycopg2.extensions</b>:</p> 
<pre>from psycopg2.extensions import ISOLATION_LEVEL_SERIALIZABLE
db = PostgresqlDatabase('my_app', user='postgres', host='db-host',
                        isolation_level=ISOLATION_LEVEL_SERIALIZABLE)
</pre>
<p><b>Note:</b></p> <p>In older versions, you can manually set the isolation level on the underlying psycopg2 connection. This can be done in a one-off fashion:</p> 
<pre>db = PostgresqlDatabase(...)
conn = db.connection()  # returns current connection.
from psycopg2.extensions import ISOLATION_LEVEL_SERIALIZABLE
conn.set_isolation_level(ISOLATION_LEVEL_SERIALIZABLE)
</pre>
<p>To run this every time a connection is created, subclass and implement the <b>_initialize_database()</b> hook, which is designed for this purpose:</p> 
<pre>class SerializedPostgresqlDatabase(PostgresqlDatabase):
    def _initialize_connection(self, conn):
        conn.set_isolation_level(ISOLATION_LEVEL_SERIALIZABLE)
</pre>
<h3>Using SQLite</h3>
<p>To connect to a SQLite database, we will use <b>SqliteDatabase</b>. The first parameter is the filename containing the database, or the string <b>':memory:'</b> to create an in-memory database. After the database filename, you can specify a list or pragmas or any other arbitrary sqlite3 parameters &lt;https://docs.python.org/2/library/sqlite3.html#sqlite3.connect&gt;.</p> 
<pre>sqlite_db = SqliteDatabase('my_app.db', pragmas={'journal_mode': 'wal'})
class BaseModel(Model):
    &quot;&quot;&quot;A base model that will use our Sqlite database.&quot;&quot;&quot;
    class Meta:
        database = sqlite_db
class User(BaseModel):
    username = TextField()
    # etc, etc
</pre>
<p>Peewee includes a SQLite extension module which provides many SQLite-specific features such as full-text search, json extension support, and much, much more. If you would like to use these awesome features, use the <b>SqliteExtDatabase</b> from the <b>playhouse.sqlite_ext</b> module:</p> 
<pre>from playhouse.sqlite_ext import SqliteExtDatabase
sqlite_db = SqliteExtDatabase('my_app.db', pragmas={
    'journal_mode': 'wal',  # WAL-mode.
    'cache_size': -64 * 1000,  # 64MB cache.
    'synchronous': 0})  # Let the OS manage syncing.
</pre>
<h3>PRAGMA statements</h3>
<p>SQLite allows run-time configuration of a number of parameters through <b>PRAGMA</b> statements (SQLite documentation &lt;https://www.sqlite.org/pragma.html&gt;). These statements are typically run when a new database connection is created. To run one or more <b>PRAGMA</b> statements against new connections, you can specify them as a dictionary or a list of 2-tuples containing the pragma name and value:</p> 
<pre>db = SqliteDatabase('my_app.db', pragmas={
    'journal_mode': 'wal',
    'cache_size': 10000,  # 10000 pages, or ~40MB
    'foreign_keys': 1,  # Enforce foreign-key constraints
})
</pre>
<p>PRAGMAs may also be configured dynamically using either the <b>pragma()</b> method or the special properties exposed on the <b>SqliteDatabase</b> object:</p> 
<pre># Set cache size to 64MB for *current connection*.
db.pragma('cache_size', -1024 * 64)
# Same as above.
db.cache_size = -1024 * 64
# Read the value of several pragmas:
print('cache_size:', db.cache_size)
print('foreign_keys:', db.foreign_keys)
print('journal_mode:', db.journal_mode)
print('page_size:', db.page_size)
# Set foreign_keys pragma on current connection *AND* on all
# connections opened subsequently.
db.pragma('foreign_keys', 1, permanent=True)
</pre>
<p><b>Attention:</b></p> <p>Pragmas set using the <b>pragma()</b> method, by default, do not persist after the connection is closed. To configure a pragma to be run whenever a connection is opened, specify <b>permanent=True</b>.</p><p><b>Note:</b></p> <p>A full list of PRAGMA settings, their meaning and accepted values can be found in the SQLite documentation: &lt;http://sqlite.org/pragma.html&gt;</p><h3>Recommended Settings</h3>
<p>The following settings are what I use with SQLite for a typical web application database.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">pragma</td> <td style="border-right-style: solid;">recommended setting</td> <td>explanation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">journal_mode</td> <td style="border-right-style: solid;">wal</td> <td>allow readers and writers to co-exist</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">cache_size</td> <td style="border-right-style: solid;">-1 * data_size_kb</td> <td>set page-cache size in KiB, e.g. -32000 = 32MB</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">foreign_keys</td> <td style="border-right-style: solid;">1</td> <td>enforce foreign-key constraints</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ignore_check_constraints</td> <td style="border-right-style: solid;">0</td> <td>enforce CHECK constraints</td> </tr> <tr> <td style="border-right-style: solid;">synchronous</td> <td style="border-right-style: solid;">0</td> <td>let OS handle fsync (use with caution)</td> </tr>
</table>
<p>Example database using the above options:</p> 
<pre>db = SqliteDatabase('my_app.db', pragmas={
    'journal_mode': 'wal',
    'cache_size': -1 * 64000,  # 64MB
    'foreign_keys': 1,
    'ignore_check_constraints': 0,
    'synchronous': 0})
</pre>
<h3>User-defined functions</h3>
<p>SQLite can be extended with user-defined Python code. The <b>SqliteDatabase</b> class supports three types of user-defined extensions:</p> <ul> <li>Functions - which take any number of parameters and return a single value.</li> <li>Aggregates - which aggregate parameters from multiple rows and return a single value.</li> <li>Collations - which describe how to sort some value.</li>
</ul><p><b>Note:</b></p> <p>For even more extension support, see <b>SqliteExtDatabase</b>, which is in the <b>playhouse.sqlite_ext</b> module.</p><p>Example user-defined function:</p> 
<pre>db = SqliteDatabase('analytics.db')
from urllib.parse import urlparse
@db.func('hostname')
def hostname(url):
    if url is not None:
        return urlparse(url).netloc
# Call this function in our code:
# The following finds the most common hostnames of referrers by count:
query = (PageView
         .select(fn.hostname(PageView.referrer), fn.COUNT(PageView.id))
         .group_by(fn.hostname(PageView.referrer))
         .order_by(fn.COUNT(PageView.id).desc()))
</pre>
<p>Example user-defined aggregate:</p> 
<pre>from hashlib import md5
@db.aggregate('md5')
class MD5Checksum(object):
    def __init__(self):
        self.checksum = md5()
    def step(self, value):
        self.checksum.update(value.encode('utf-8'))
    def finalize(self):
        return self.checksum.hexdigest()
# Usage:
# The following computes an aggregate MD5 checksum for files broken
# up into chunks and stored in the database.
query = (FileChunk
         .select(FileChunk.filename, fn.MD5(FileChunk.data))
         .group_by(FileChunk.filename)
         .order_by(FileChunk.filename, FileChunk.sequence))
</pre>
<p>Example collation:</p> 
<pre>@db.collation('ireverse')
def collate_reverse(s1, s2):
    # Case-insensitive reverse.
    s1, s2 = s1.lower(), s2.lower()
    return (s1 &lt; s2) - (s1 &gt; s2)  # Equivalent to -cmp(s1, s2)
# To use this collation to sort books in reverse order...
Book.select().order_by(collate_reverse.collation(Book.title))
# Or...
Book.select().order_by(Book.title.asc(collation='reverse'))
</pre>
<p>Example user-defined table-value function (see <b>TableFunction</b> and <b>table_function</b>) for additional details:</p> 
<pre>from playhouse.sqlite_ext import TableFunction
db = SqliteDatabase('my_app.db')
@db.table_function('series')
class Series(TableFunction):
    columns = ['value']
    params = ['start', 'stop', 'step']
    def initialize(self, start=0, stop=None, step=1):
        &quot;&quot;&quot;
        Table-functions declare an initialize() method, which is
        called with whatever arguments the user has called the
        function with.
        &quot;&quot;&quot;
        self.start = self.current = start
        self.stop = stop or float('Inf')
        self.step = step
    def iterate(self, idx):
        &quot;&quot;&quot;
        Iterate is called repeatedly by the SQLite database engine
        until the required number of rows has been read **or** the
        function raises a `StopIteration` signalling no more rows
        are available.
        &quot;&quot;&quot;
        if self.current &gt; self.stop:
            raise StopIteration
        ret, self.current = self.current, self.current + self.step
        return (ret,)
# Usage:
cursor = db.execute_sql('SELECT * FROM series(?, ?, ?)', (0, 5, 2))
for value, in cursor:
    print(value)
# Prints:
# 0
# 2
# 4
</pre>
<p>For more information, see:</p> <ul> <li><b>SqliteDatabase.func()</b></li> <li><b>SqliteDatabase.aggregate()</b></li> <li><b>SqliteDatabase.collation()</b></li> <li><b>SqliteDatabase.table_function()</b></li> <li>For even more SQLite extensions, see SQLite Extensions</li>
</ul><h3>Set locking mode for transaction</h3>
<p>SQLite transactions can be opened in three different modes:</p> <ul> <li><i>Deferred</i> (<b>default</b>) - only acquires lock when a read or write is performed. The first read creates a shared lock &lt;https://sqlite.org/lockingv3.html#locking&gt; and the first write creates a reserved lock &lt;https://sqlite.org/lockingv3.html#locking&gt;. Because the acquisition of the lock is deferred until actually needed, it is possible that another thread or process could create a separate transaction and write to the database after the BEGIN on the current thread has executed.</li> <li><i>Immediate</i> - a reserved lock &lt;https://sqlite.org/lockingv3.html#locking&gt; is acquired immediately. In this mode, no other database may write to the database or open an <i>immediate</i> or <i>exclusive</i> transaction. Other processes can continue to read from the database, however.</li> <li><i>Exclusive</i> - opens an exclusive lock &lt;https://sqlite.org/lockingv3.html#locking&gt; which prevents all (except for read uncommitted) connections from accessing the database until the transaction is complete.</li>
</ul><p>Example specifying the locking mode:</p> 
<pre>db = SqliteDatabase('app.db')
with db.atomic('EXCLUSIVE'):
    do_something()
@db.atomic('IMMEDIATE')
def some_other_function():
    # This function is wrapped in an &quot;IMMEDIATE&quot; transaction.
    do_something_else()
</pre>
<p>For more information, see the SQLite locking documentation &lt;https://sqlite.org/lockingv3.html#locking&gt;. To learn more about transactions in Peewee, see the Managing Transactions documentation.</p> <h3>APSW, an Advanced SQLite Driver</h3>
<p>Peewee also comes with an alternate SQLite database that uses apsw, an advanced sqlite driver. More information on APSW can be obtained on the APSW project website &lt;https://rogerbinns.github.io/apsw/&gt;. APSW provides special features like:</p> <ul> <li>Virtual tables, virtual file-systems, Blob I/O, backups and file control.</li> <li>Connections can be shared across threads without any additional locking.</li> <li>Transactions are managed explicitly by your code.</li> <li>Unicode is handled <i>correctly</i>.</li> <li>APSW is faster that the standard library sqlite3 module.</li> <li>Exposes pretty much the entire SQLite C API to your Python app.</li>
</ul><p>If you would like to use APSW, use the <b>APSWDatabase</b> from the <i>apsw_ext</i> module:</p> 
<pre>from playhouse.apsw_ext import APSWDatabase
apsw_db = APSWDatabase('my_app.db')
</pre>
<h3>Using MariaDB</h3>
<p>Peewee supports MariaDB. To use MariaDB, use the MySQL backend, which is shared between the two. See &quot;Using MySQL&quot; for more details.</p> <h3>Using MySQL</h3>
<p>To connect to a MySQL database, we will use <b>MySQLDatabase</b>. After the database name, you can specify arbitrary connection parameters that will be passed back to the driver (e.g. <b>pymysql</b> or <b>mysqlclient</b>).</p> 
<pre>mysql_db = MySQLDatabase('my_database')
class BaseModel(Model):
    &quot;&quot;&quot;A base model that will use our MySQL database&quot;&quot;&quot;
    class Meta:
        database = mysql_db
class User(BaseModel):
    username = CharField()
    # etc, etc
</pre>
<p>Driver information:</p> <ul> <li>pymysql &lt;https://github.com/PyMySQL/PyMySQL&gt; is a pure-python mysql client, works with python 2 and 3. Peewee will use attempt to use pymysql first.</li> <li>mysqlclient &lt;https://github.com/PyMySQL/mysqlclient-python&gt; uses a c extension and supports python 3. It exposes a <b>MySQLdb</b> module. Peewee will attempt to use this module if pymysql is not installed.</li> <li><b>mysql-python</b> is also called MySQLdb1 &lt;https://github.com/farcepest/MySQLdb1&gt; and is legacy and should not be used. Since this shares the same module name as mysqlclient, same applies.</li> <li>mysql-connector python &lt;https://github.com/mysql/mysql-connector-python&gt; pure-python (I think??) supports python 3. To use this driver you can use MySQLConnectorDatabase from the <b>playhouse.mysql_ext</b> extension.</li>
</ul><h3>Error 2006: MySQL server has gone away</h3>
<p>This particular error can occur when MySQL kills an idle database connection. This typically happens with web apps that do not explicitly manage database connections. What happens is your application starts, a connection is opened to handle the first query that executes, and, since that connection is never closed, it remains open, waiting for more queries.</p>
<p>To fix this, make sure you are explicitly connecting to the database when you need to execute queries, and close your connection when you are done. In a web-application, this typically means you will open a connection when a request comes in, and close the connection when you return a response.</p>
<p>See the Framework Integration section for examples of configuring common web frameworks to manage database connections.</p> <h3>Connecting using a Database URL</h3>
<p>The playhouse module Database URL provides a helper <b>connect()</b> function that accepts a database URL and returns a <b>Database</b> instance.</p>
<p>Example code:</p> 
<pre>import os
from peewee import *
from playhouse.db_url import connect
# Connect to the database URL defined in the environment, falling
# back to a local Sqlite database if no database URL is specified.
db = connect(os.environ.get('DATABASE') or 'sqlite:///default.db')
class BaseModel(Model):
    class Meta:
        database = db
</pre>
<p>Example database URLs:</p> <ul> <li><b>sqlite:///my_database.db</b> will create a <b>SqliteDatabase</b> instance for the file <b>my_database.db</b> in the current directory.</li> <li><b>sqlite:///:memory:</b> will create an in-memory <b>SqliteDatabase</b> instance.</li> <li><b>postgresql://postgres:my_password@localhost:5432/my_database</b> will create a <b>PostgresqlDatabase</b> instance. A username and password are provided, as well as the host and port to connect to.</li> <li><b>mysql://user:passwd@ip:port/my_db</b> will create a <b>MySQLDatabase</b> instance for the local MySQL database <i>my_db</i>.</li> <li>More examples in the db_url documentation.</li>
</ul><h3>Run-time database configuration</h3>
<p>Sometimes the database connection settings are not known until run-time, when these values may be loaded from a configuration file or the environment. In these cases, you can <i>defer</i> the initialization of the database by specifying <b>None</b> as the database_name.</p> 
<pre>database = PostgresqlDatabase(None)  # Un-initialized database.
class SomeModel(Model):
    class Meta:
        database = database
</pre>
<p>If you try to connect or issue any queries while your database is uninitialized you will get an exception:</p> 
<pre>&gt;&gt;&gt; database.connect()
Exception: Error, database not properly initialized before opening connection
</pre>
<p>To initialize your database, call the <b>init()</b> method with the database name and any additional keyword arguments:</p> 
<pre>database_name = input('What is the name of the db? ')
database.init(database_name, host='localhost', user='postgres')
</pre>
<p>For even more control over initializing your database, see the next section, Dynamically defining a database.</p> <h3>Dynamically defining a database</h3>
<p>For even more control over how your database is defined/initialized, you can use the <b>DatabaseProxy</b> helper. <b>DatabaseProxy</b> objects act as a placeholder, and then at run-time you can swap it out for a different object. In the example below, we will swap out the database depending on how the app is configured:</p> 
<pre>database_proxy = DatabaseProxy()  # Create a proxy for our db.
class BaseModel(Model):
    class Meta:
        database = database_proxy  # Use proxy for our DB.
class User(BaseModel):
    username = CharField()
# Based on configuration, use a different database.
if app.config['DEBUG']:
    database = SqliteDatabase('local.db')
elif app.config['TESTING']:
    database = SqliteDatabase(':memory:')
else:
    database = PostgresqlDatabase('mega_production_db')
# Configure our proxy to use the db we specified in config.
database_proxy.initialize(database)
</pre>
<p><b>Warning:</b></p> <p>Only use this method if your actual database driver varies at run-time. For instance, if your tests and local dev environment run on SQLite, but your deployed app uses PostgreSQL, you can use the <b>DatabaseProxy</b> to swap out engines at run-time.</p><p>However, if it is only connection values that vary at run-time, such as the path to the database file, or the database host, you should instead use <b>Database.init()</b>. See Run-time database configuration for more details.</p>
<p><b>Note:</b></p> <p>It may be easier to avoid the use of <b>DatabaseProxy</b> and instead use <b>Database.bind()</b> and related methods to set or change the database. See Setting the database at run-time for details.</p><h3>Setting the database at run-time</h3>
<p>We have seen three ways that databases can be configured with Peewee:</p> 
<pre># The usual way:
db = SqliteDatabase('my_app.db', pragmas={'journal_mode': 'wal'})
# Specify the details at run-time:
db = SqliteDatabase(None)
...
db.init(db_filename, pragmas={'journal_mode': 'wal'})
# Or use a placeholder:
db = DatabaseProxy()
...
db.initialize(SqliteDatabase('my_app.db', pragmas={'journal_mode': 'wal'}))
</pre>
<p>Peewee can also set or change the database for your model classes. This technique is used by the Peewee test suite to bind test model classes to various database instances when running the tests.</p>
<p>There are two sets of complementary methods:</p> <ul> <li><b>Database.bind()</b> and <b>Model.bind()</b> - bind one or more models to a database.</li> <li><b>Database.bind_ctx()</b> and <b>Model.bind_ctx()</b> - which are the same as their <b>bind()</b> counterparts, but return a context-manager and are useful when the database should only be changed temporarily.</li>
</ul><p>As an example, we'll declare two models <b>without</b> specifying any database:</p> 
<pre>class User(Model):
    username = TextField()
class Tweet(Model):
    user = ForeignKeyField(User, backref='tweets')
    content = TextField()
    timestamp = TimestampField()
</pre>
<p>Bind the models to a database at run-time:</p> 
<pre>postgres_db = PostgresqlDatabase('my_app', user='postgres')
sqlite_db = SqliteDatabase('my_app.db')
# At this point, the User and Tweet models are NOT bound to any database.
# Let's bind them to the Postgres database:
postgres_db.bind([User, Tweet])
# Now we will temporarily bind them to the sqlite database:
with sqlite_db.bind_ctx([User, Tweet]):
    # User and Tweet are now bound to the sqlite database.
    assert User._meta.database is sqlite_db
# User and Tweet are once again bound to the Postgres database.
assert User._meta.database is postgres_db
</pre>
<p>The <b>Model.bind()</b> and <b>Model.bind_ctx()</b> methods work the same for binding a given model class:</p> 
<pre># Bind the user model to the sqlite db. By default, Peewee will also
# bind any models that are related to User via foreign-key as well.
User.bind(sqlite_db)
assert User._meta.database is sqlite_db
assert Tweet._meta.database is sqlite_db  # Related models bound too.
# Here we will temporarily bind *just* the User model to the postgres db.
with User.bind_ctx(postgres_db, bind_backrefs=False):
    assert User._meta.database is postgres_db
    assert Tweet._meta.database is sqlite_db  # Has not changed.
# And now User is back to being bound to the sqlite_db.
assert User._meta.database is sqlite_db
</pre>
<p>The Testing Peewee Applications section of this document also contains some examples of using the <b>bind()</b> methods.</p> <h3>Thread-Safety and Multiple Databases</h3>
<p>If you plan to change the database at run-time in a multi-threaded application, storing the model's database in a thread-local will prevent race-conditions. This can be accomplished with a custom model <b>Metadata</b> class (see <b>ThreadSafeDatabaseMetadata</b>, included in <b>playhouse.shortcuts</b>):</p> 
<pre>from peewee import *
from playhouse.shortcuts import ThreadSafeDatabaseMetadata
class BaseModel(Model):
    class Meta:
        # Instruct peewee to use our thread-safe metadata implementation.
        model_metadata_class = ThreadSafeDatabaseMetadata
</pre>
<p>The database can now be swapped safely while running in a multi-threaded environment using the familiar <b>Database.bind()</b> or <b>Database.bind_ctx()</b> methods.</p> <h3>Connection Management</h3>
<p>To open a connection to a database, use the <b>Database.connect()</b> method:</p> 
<pre>&gt;&gt;&gt; db = SqliteDatabase(':memory:')  # In-memory SQLite database.
&gt;&gt;&gt; db.connect()
True
</pre>
<p>If we try to call <b>connect()</b> on an already-open database, we get a <b>OperationalError</b>:</p> 
<pre>&gt;&gt;&gt; db.connect()
Traceback (most recent call last):
  File &quot;&lt;stdin&gt;&quot;, line 1, in &lt;module&gt;
  File &quot;/home/charles/pypath/peewee.py&quot;, line 2390, in connect
    raise OperationalError('Connection already opened.')
peewee.OperationalError: Connection already opened.
</pre>
<p>To prevent this exception from being raised, we can call <b>connect()</b> with an additional argument, <b>reuse_if_open</b>:</p> 
<pre>&gt;&gt;&gt; db.close()  # Close connection.
True
&gt;&gt;&gt; db.connect()
True
&gt;&gt;&gt; db.connect(reuse_if_open=True)
False
</pre>
<p>Note that the call to <b>connect()</b> returns <b>False</b> if the database connection was already open.</p>
<p>To close a connection, use the <b>Database.close()</b> method:</p> 
<pre>&gt;&gt;&gt; db.close()
True
</pre>
<p>Calling <b>close()</b> on an already-closed connection will not result in an exception, but will return <b>False</b>:</p> 
<pre>&gt;&gt;&gt; db.connect()  # Open connection.
True
&gt;&gt;&gt; db.close()  # Close connection.
True
&gt;&gt;&gt; db.close()  # Connection already closed, returns False.
False
</pre>
<p>You can test whether the database is closed using the <b>Database.is_closed()</b> method:</p> 
<pre>&gt;&gt;&gt; db.is_closed()
True
</pre>
<h3>Using autoconnect</h3>
<p>It is not necessary to explicitly connect to the database before using it if the database is initialized with <b>autoconnect=True</b> (the default). Managing connections explicitly is considered a <b>best practice</b>, therefore you may consider disabling the <b>autoconnect</b> behavior.</p>
<p>It is very helpful to be explicit about your connection lifetimes. If the connection fails, for instance, the exception will be caught when the connection is being opened, rather than some arbitrary time later when a query is executed. Furthermore, if using a connection pool, it is necessary to call <b>connect()</b> and <b>close()</b> to ensure connections are recycled properly.</p>
<p>For the best guarantee of correctness, disable <b>autoconnect</b>:</p> 
<pre>db = PostgresqlDatabase('my_app', user='postgres', autoconnect=False)
</pre>
<h3>Thread Safety</h3>
<p>Peewee keeps track of the connection state using thread-local storage, making the Peewee <b>Database</b> object safe to use with multiple threads. Each thread will have it's own connection, and as a result any given thread will only have a single connection open at a given time.</p> <h3>Context managers</h3>
<p>The database object itself can be used as a context-manager, which opens a connection for the duration of the wrapped block of code. Additionally, a transaction is opened at the start of the wrapped block and committed before the connection is closed (unless an error occurs, in which case the transaction is rolled back).</p> 
<pre>&gt;&gt;&gt; db.is_closed()
True
&gt;&gt;&gt; with db:
...     print(db.is_closed())  # db is open inside context manager.
...
False
&gt;&gt;&gt; db.is_closed()  # db is closed.
True
</pre>
<p>If you want to manage transactions separately, you can use the <b>Database.connection_context()</b> context manager.</p> 
<pre>&gt;&gt;&gt; with db.connection_context():
...     # db connection is open.
...     pass
...
&gt;&gt;&gt; db.is_closed()  # db connection is closed.
True
</pre>
<p>The <b>connection_context()</b> method can also be used as a decorator:</p> 
<pre>@db.connection_context()
def prepare_database():
    # DB connection will be managed by the decorator, which opens
    # a connection, calls function, and closes upon returning.
    db.create_tables(MODELS)  # Create schema.
    load_fixture_data(db)
</pre>
<h3>DB-API Connection Object</h3>
<p>To obtain a reference to the underlying DB-API 2.0 connection, use the <b>Database.connection()</b> method. This method will return the currently-open connection object, if one exists, otherwise it will open a new connection.</p> 
<pre>&gt;&gt;&gt; db.connection()
&lt;sqlite3.Connection object at 0x7f94e9362f10&gt;
</pre>
<h3>Connection Pooling</h3>
<p>Connection pooling is provided by the pool module, included in the playhouse extensions library. The pool supports:</p> <ul> <li>Timeout after which connections will be recycled.</li> <li>Upper bound on the number of open connections.</li>
</ul>
<pre>from playhouse.pool import PooledPostgresqlExtDatabase
db = PooledPostgresqlExtDatabase(
    'my_database',
    max_connections=8,
    stale_timeout=300,
    user='postgres')
class BaseModel(Model):
    class Meta:
        database = db
</pre>
<p>The following pooled database classes are available:</p> <ul> <li><b>PooledPostgresqlDatabase</b></li> <li><b>PooledPostgresqlExtDatabase</b></li> <li><b>PooledMySQLDatabase</b></li> <li><b>PooledSqliteDatabase</b></li> <li><b>PooledSqliteExtDatabase</b></li>
</ul><p>For an in-depth discussion of peewee's connection pool, see the Connection pool section of the playhouse documentation.</p> <h3>Testing Peewee Applications</h3>
<p>When writing tests for an application that uses Peewee, it may be desirable to use a special database for tests. Another common practice is to run tests against a clean database, which means ensuring tables are empty at the start of each test.</p>
<p>To bind your models to a database at run-time, you can use the following methods:</p> <ul> <li><b>Database.bind_ctx()</b>, which returns a context-manager that will bind the given models to the database instance for the duration of the wrapped block.</li> <li><b>Model.bind_ctx()</b>, which likewise returns a context-manager that binds the model (and optionally its dependencies) to the given database for the duration of the wrapped block.</li> <li><b>Database.bind()</b>, which is a one-time operation that binds the models (and optionally its dependencies) to the given database.</li> <li><b>Model.bind()</b>, which is a one-time operation that binds the model (and optionally its dependencies) to the given database.</li>
</ul><p>Depending on your use-case, one of these options may make more sense. For the examples below, I will use <b>Model.bind()</b>.</p>
<p>Example test-case setup:</p> 
<pre># tests.py
import unittest
from my_app.models import EventLog, Relationship, Tweet, User
MODELS = [User, Tweet, EventLog, Relationship]
# use an in-memory SQLite for tests.
test_db = SqliteDatabase(':memory:')
class BaseTestCase(unittest.TestCase):
    def setUp(self):
        # Bind model classes to test db. Since we have a complete list of
        # all models, we do not need to recursively bind dependencies.
        test_db.bind(MODELS, bind_refs=False, bind_backrefs=False)
        test_db.connect()
        test_db.create_tables(MODELS)
    def tearDown(self):
        # Not strictly necessary since SQLite in-memory databases only live
        # for the duration of the connection, and in the next step we close
        # the connection...but a good practice all the same.
        test_db.drop_tables(MODELS)
        # Close connection to db.
        test_db.close()
        # If we wanted, we could re-bind the models to their original
        # database here. But for tests this is probably not necessary.
</pre>
<p>As an aside, and speaking from experience, I recommend testing your application using the same database backend you use in production, so as to avoid any potential compatibility issues.</p>
<p>If you'd like to see some more examples of how to run tests using Peewee, check out Peewee's own test-suite &lt;https://github.com/coleifer/peewee/tree/master/tests&gt;.</p> <h3>Async with Gevent</h3>
<p>gevent &lt;http://www.gevent.org/&gt; is recommended for doing asynchronous I/O with Postgresql or MySQL. Reasons I prefer gevent:</p> <ul> <li>No need for special-purpose &quot;loop-aware&quot; re-implementations of <i>everything</i>. Third-party libraries using asyncio usually have to re-implement layers and layers of code as well as re-implementing the protocols themselves.</li> <li>Gevent allows you to write your application in normal, clean, idiomatic Python. No need to litter every line with &quot;async&quot;, &quot;await&quot; and other noise. No callbacks, futures, tasks, promises. No cruft.</li> <li>Gevent works with both Python 2 <i>and</i> Python 3.</li> <li>Gevent is <i>Pythonic</i>. Asyncio is an un-pythonic abomination.</li>
</ul><p>Besides monkey-patching socket, no special steps are required if you are using <b>MySQL</b> with a pure Python driver like pymysql &lt;https://github.com/PyMySQL/PyMySQL&gt; or are using mysql-connector &lt;https://dev.mysql.com/doc/connector-python/en/&gt; in pure-python mode. MySQL drivers written in C will require special configuration which is beyond the scope of this document.</p>
<p>For <b>Postgres</b> and psycopg2 &lt;https://www.psycopg.org/docs/&gt;, which is a C extension, you can use the following code snippet to register event hooks that will make your connection async:</p> 
<pre>from gevent.socket import wait_read, wait_write
from psycopg2 import extensions
# Call this function after monkey-patching socket (etc).
def patch_psycopg2():
    extensions.set_wait_callback(_psycopg2_gevent_callback)
def _psycopg2_gevent_callback(conn, timeout=None):
    while True:
        state = conn.poll()
        if state == extensions.POLL_OK:
            break
        elif state == extensions.POLL_READ:
            wait_read(conn.fileno(), timeout=timeout)
        elif state == extensions.POLL_WRITE:
            wait_write(conn.fileno(), timeout=timeout)
        else:
            raise ValueError('poll() returned unexpected result')
</pre>
<p><b>SQLite</b>, because it is embedded in the Python application itself, does not do any socket operations that would be a candidate for non-blocking. Async has no effect one way or the other on SQLite databases.</p> <h3>Framework Integration</h3>
<p>For web applications, it is common to open a connection when a request is received, and to close the connection when the response is delivered. In this section I will describe how to add hooks to your web app to ensure the database connection is handled properly.</p>
<p>These steps will ensure that regardless of whether you're using a simple SQLite database, or a pool of multiple Postgres connections, peewee will handle the connections correctly.</p>
<p><b>Note:</b></p> <p>Applications that receive lots of traffic may benefit from using a connection pool to mitigate the cost of setting up and tearing down connections on every request.</p><h3>Flask</h3>
<p>Flask and peewee are a great combo and my go-to for projects of any size. Flask provides two hooks which we will use to open and close our db connection. We'll open the connection when a request is received, then close it when the response is returned.</p> 
<pre>from flask import Flask
from peewee import *
database = SqliteDatabase('my_app.db')
app = Flask(__name__)
# This hook ensures that a connection is opened to handle any queries
# generated by the request.
@app.before_request
def _db_connect():
    database.connect()
# This hook ensures that the connection is closed when we've finished
# processing the request.
@app.teardown_request
def _db_close(exc):
    if not database.is_closed():
        database.close()
</pre>
<h3>Django</h3>
<p>While it's less common to see peewee used with Django, it is actually very easy to use the two. To manage your peewee database connections with Django, the easiest way in my opinion is to add a middleware to your app. The middleware should be the very first in the list of middlewares, to ensure it runs first when a request is handled, and last when the response is returned.</p>
<p>If you have a django project named <i>my_blog</i> and your peewee database is defined in the module <b>my_blog.db</b>, you might add the following middleware class:</p> 
<pre># middleware.py
from my_blog.db import database  # Import the peewee database instance.
def PeeweeConnectionMiddleware(get_response):
    def middleware(request):
        database.connect()
        try:
            response = get_response(request)
        finally:
            if not database.is_closed():
                database.close()
        return response
    return middleware
# Older Django &lt; 1.10 middleware.
class PeeweeConnectionMiddleware(object):
    def process_request(self, request):
        database.connect()
    def process_response(self, request, response):
        if not database.is_closed():
            database.close()
        return response
</pre>
<p>To ensure this middleware gets executed, add it to your <b>settings</b> module:</p> 
<pre># settings.py
MIDDLEWARE_CLASSES = (
    # Our custom middleware appears first in the list.
    'my_blog.middleware.PeeweeConnectionMiddleware',
    # These are the default Django 1.7 middlewares. Yours may differ,
    # but the important this is that our Peewee middleware comes first.
    'django.middleware.common.CommonMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
)
# ... other Django settings ...
</pre>
<h3>Bottle</h3>
<p>I haven't used bottle myself, but looking at the documentation I believe the following code should ensure the database connections are properly managed:</p> 
<pre># app.py
from bottle import hook  #, route, etc, etc.
from peewee import *
db = SqliteDatabase('my-bottle-app.db')
@hook('before_request')
def _connect_db():
    db.connect()
@hook('after_request')
def _close_db():
    if not db.is_closed():
        db.close()
# Rest of your bottle app goes here.
</pre>
<h3>Web.py</h3>
<p>See the documentation for application processors &lt;http://webpy.org/cookbook/application_processors&gt;.</p> 
<pre>db = SqliteDatabase('my_webpy_app.db')
def connection_processor(handler):
    db.connect()
    try:
        return handler()
    finally:
        if not db.is_closed():
            db.close()
app.add_processor(connection_processor)
</pre>
<h3>Tornado</h3>
<p>It looks like Tornado's <b>RequestHandler</b> class implements two hooks which can be used to open and close connections when a request is handled.</p> 
<pre>from tornado.web import RequestHandler
db = SqliteDatabase('my_db.db')
class PeeweeRequestHandler(RequestHandler):
    def prepare(self):
        db.connect()
        return super(PeeweeRequestHandler, self).prepare()
    def on_finish(self):
        if not db.is_closed():
            db.close()
        return super(PeeweeRequestHandler, self).on_finish()
</pre>
<p>In your app, instead of extending the default <b>RequestHandler</b>, now you can extend <b>PeeweeRequestHandler</b>.</p>
<p>Note that this does not address how to use peewee asynchronously with Tornado or another event loop.</p> <h3>Wheezy.web</h3>
<p>The connection handling code can be placed in a middleware &lt;https://pythonhosted.org/wheezy.http/userguide.html#middleware&gt;.</p> 
<pre>def peewee_middleware(request, following):
    db.connect()
    try:
        response = following(request)
    finally:
        if not db.is_closed():
            db.close()
    return response
app = WSGIApplication(middleware=[
    lambda x: peewee_middleware,
    # ... other middlewares ...
])
</pre>
<p>Thanks to GitHub user <i>@tuukkamustonen</i> for submitting this code.</p> <h3>Falcon</h3>
<p>The connection handling code can be placed in a middleware component &lt;https://falcon.readthedocs.io/en/stable/api/middleware.html&gt;.</p> 
<pre>import falcon
from peewee import *
database = SqliteDatabase('my_app.db')
class PeeweeConnectionMiddleware(object):
    def process_request(self, req, resp):
        database.connect()
    def process_response(self, req, resp, resource, req_succeeded):
        if not database.is_closed():
            database.close()
application = falcon.API(middleware=[
    PeeweeConnectionMiddleware(),
    # ... other middlewares ...
])
</pre>
<h3>Pyramid</h3>
<p>Set up a Request factory that handles database connection lifetime as follows:</p> 
<pre>from pyramid.request import Request
db = SqliteDatabase('pyramidapp.db')
class MyRequest(Request):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        db.connect()
        self.add_finished_callback(self.finish)
    def finish(self, request):
        if not db.is_closed():
            db.close()
</pre>
<p>In your application <i>main()</i> make sure <i>MyRequest</i> is used as <i>request_factory</i>:</p> 
<pre>def main(global_settings, **settings):
    config = Configurator(settings=settings, ...)
    config.set_request_factory(MyRequest)
</pre>
<h3>CherryPy</h3>
<p>See Publish/Subscribe pattern &lt;http://docs.cherrypy.org/en/latest/extend.html#publish-subscribe-pattern&gt;.</p> 
<pre>def _db_connect():
    db.connect()
def _db_close():
    if not db.is_closed():
        db.close()
cherrypy.engine.subscribe('before_request', _db_connect)
cherrypy.engine.subscribe('after_request', _db_close)
</pre>
<h3>Sanic</h3>
<p>In Sanic, the connection handling code can be placed in the request and response middleware sanic middleware &lt;http://sanic.readthedocs.io/en/latest/sanic/middleware.html&gt;.</p> 
<pre># app.py
@app.middleware('request')
async def handle_request(request):
    db.connect()
@app.middleware('response')
async def handle_response(request, response):
    if not db.is_closed():
        db.close()
</pre>
<h3>FastAPI</h3>
<p>FastAPI is an asyncio-compatible framework. Peewee relies on thread locals (which are also compatible with gevent) to manage the connection state across requests. For use with asyncio, some overrides are necessary to replace the thread-local behavior with an asyncio-compatible context-local. Peewee recommends using Flask + gevent for lightweight async web-framework.</p> <h3>Other frameworks</h3>
<p>Don't see your framework here? Please open a GitHub ticket &lt;https://github.com/coleifer/peewee/issues/new&gt; and I'll see about adding a section, or better yet, submit a documentation pull-request.</p> <h3>Executing Queries</h3>
<p>SQL queries will typically be executed by calling <b>execute()</b> on a query constructed using the query-builder APIs (or by simply iterating over a query object in the case of a <b>Select</b> query). For cases where you wish to execute SQL directly, you can use the <b>Database.execute_sql()</b> method.</p> 
<pre>db = SqliteDatabase('my_app.db')
db.connect()
# Example of executing a simple query and ignoring the results.
db.execute_sql(&quot;ATTACH DATABASE ':memory:' AS cache;&quot;)
# Example of iterating over the results of a query using the cursor.
cursor = db.execute_sql('SELECT * FROM users WHERE status = ?', (ACTIVE,))
for row in cursor.fetchall():
    # Do something with row, which is a tuple containing column data.
    pass
</pre>
<h3>Managing Transactions</h3>
<p>Peewee provides several interfaces for working with transactions. The most general is the <b>Database.atomic()</b> method, which also supports nested transactions. <b>atomic()</b> blocks will be run in a transaction or savepoint, depending on the level of nesting.</p>
<p>If an unhandled exception occurs in a wrapped block, the current transaction/savepoint will be rolled back. Otherwise the statements will be committed at the end of the wrapped block.</p>
<p>Examples:</p> 
<pre># Transaction will commit automatically at the end of the &quot;with&quot; block:
with db.atomic() as txn:
    User.create(username='u1')
# Unhandled exceptions will cause transaction to be rolled-back:
with db.atomic() as txn:
    User.create(username='huey')
    # User has been INSERTed into the database but the transaction is not
    # yet committed because we haven't left the scope of the &quot;with&quot; block.
    raise ValueError('uh-oh')
    # This exception is unhandled - the transaction will be rolled-back and
    # the ValueError will be raised.
</pre>
<p><b>Note:</b></p> <p>While inside a block wrapped by the <b>atomic()</b> context manager, you can explicitly rollback or commit at any point by calling <b>Transaction.rollback()</b> or <b>Transaction.commit()</b>. When you do this inside a wrapped block of code, a new transaction will be started automatically.</p> 
<pre>with db.atomic() as transaction:  # Opens new transaction.
    try:
        save_some_objects()
    except ErrorSavingData:
        # Because this block of code is wrapped with &quot;atomic&quot;, a
        # new transaction will begin automatically after the call
        # to rollback().
        transaction.rollback()
        error_saving = True
    create_report(error_saving=error_saving)
    # Note: no need to call commit. Since this marks the end of the
    # wrapped block of code, the `atomic` context manager will
    # automatically call commit for us.
</pre>
<p><b>Note:</b></p> <p><b>atomic()</b> can be used as either a <b>context manager</b> or a <b>decorator</b>.</p><p><b>Note:</b></p> <p>Peewee's behavior differs from the DB-API 2.0 behavior you may be used to (see PEP-249 for details). By default, Peewee puts all connections into <b>autocommit-mode</b> and transaction management is handled by Peewee.</p><h3>Context manager</h3>
<p>Using <b>atomic</b> as context manager:</p> 
<pre>db = SqliteDatabase(':memory:')
with db.atomic() as txn:
    # This is the outer-most level, so this block corresponds to
    # a transaction.
    User.create(username='charlie')
    with db.atomic() as nested_txn:
        # This block corresponds to a savepoint.
        User.create(username='huey')
        # This will roll back the above create() query.
        nested_txn.rollback()
    User.create(username='mickey')
# When the block ends, the transaction is committed (assuming no error
# occurs). At that point there will be two users, &quot;charlie&quot; and &quot;mickey&quot;.
</pre>
<p>You can use the <b>atomic</b> method to perform <i>get or create</i> operations as well:</p> 
<pre>try:
    with db.atomic():
        user = User.create(username=username)
    return 'Success'
except peewee.IntegrityError:
    return 'Failure: %s is already in use.' % username
</pre>
<h3>Decorator</h3>
<p>Using <b>atomic</b> as a decorator:</p> 
<pre>@db.atomic()
def create_user(username):
    # This statement will run in a transaction. If the caller is already
    # running in an `atomic` block, then a savepoint will be used instead.
    return User.create(username=username)
create_user('charlie')
</pre>
<h3>Nesting Transactions</h3>
<p><b>atomic()</b> provides transparent nesting of transactions. When using <b>atomic()</b>, the outer-most call will be wrapped in a transaction, and any nested calls will use savepoints.</p> 
<pre>with db.atomic() as txn:
    perform_operation()
    with db.atomic() as nested_txn:
        perform_another_operation()
</pre>
<p>Peewee supports nested transactions through the use of savepoints (for more information, see <b>savepoint()</b>).</p> <h3>Explicit transaction</h3>
<p>If you wish to explicitly run code in a transaction, you can use <b>transaction()</b>. Like <b>atomic()</b>, <b>transaction()</b> can be used as a context manager or as a decorator.</p>
<p>If an exception occurs in a wrapped block, the transaction will be rolled back. Otherwise the statements will be committed at the end of the wrapped block.</p> 
<pre>db = SqliteDatabase(':memory:')
with db.transaction() as txn:
    # Delete the user and their associated tweets.
    user.delete_instance(recursive=True)
</pre>
<p>Transactions can be explicitly committed or rolled-back within the wrapped block. When this happens, a new transaction will be started.</p> 
<pre>with db.transaction() as txn:
    User.create(username='mickey')
    txn.commit()  # Changes are saved and a new transaction begins.
    User.create(username='huey')
    # Roll back. &quot;huey&quot; will not be saved, but since &quot;mickey&quot; was already
    # committed, that row will remain in the database.
    txn.rollback()
with db.transaction() as txn:
    User.create(username='whiskers')
    # Roll back changes, which removes &quot;whiskers&quot;.
    txn.rollback()
    # Create a new row for &quot;mr. whiskers&quot; which will be implicitly committed
    # at the end of the `with` block.
    User.create(username='mr. whiskers')
</pre>
<p><b>Note:</b></p> <p>If you attempt to nest transactions with peewee using the <b>transaction()</b> context manager, only the outer-most transaction will be used. If an exception occurs in a nested block, the transaction will NOT be rolled-back -- only exceptions that bubble-up to the outer-most transaction will trigger a rollback.</p><p>As this may lead to unpredictable behavior, it is recommended that you use <b>atomic()</b>.</p>
<h3>Explicit Savepoints</h3>
<p>Just as you can explicitly create transactions, you can also explicitly create savepoints using the <b>savepoint()</b> method. Savepoints must occur within a transaction, but can be nested arbitrarily deep.</p> 
<pre>with db.transaction() as txn:
    with db.savepoint() as sp:
        User.create(username='mickey')
    with db.savepoint() as sp2:
        User.create(username='zaizee')
        sp2.rollback()  # &quot;zaizee&quot; will not be saved, but &quot;mickey&quot; will be.
</pre>
<p><b>Warning:</b></p> <p>If you manually commit or roll back a savepoint, a new savepoint <b>will</b> <b>not</b> automatically be created. This differs from the behavior of <b>transaction</b>, which will automatically open a new transaction after manual commit/rollback.</p><h3>Autocommit Mode</h3>
<p>By default, Peewee operates in <i>autocommit mode</i>, such that any statements executed outside of a transaction are run in their own transaction. To group multiple statements into a transaction, Peewee provides the <b>atomic()</b> context-manager/decorator. This should cover all use-cases, but in the unlikely event you want to temporarily disable Peewee's transaction management completely, you can use the <b>Database.manual_commit()</b> context-manager/decorator.</p>
<p>Here is how you might emulate the behavior of the <b>transaction()</b> context manager:</p> 
<pre>with db.manual_commit():
    db.begin()  # Have to begin transaction explicitly.
    try:
        user.delete_instance(recursive=True)
    except:
        db.rollback()  # Rollback! An error occurred.
        raise
    else:
        try:
            db.commit()  # Commit changes.
        except:
            db.rollback()
            raise
</pre>
<p>Again -- I don't anticipate anyone needing this, but it's here just in case.</p> <h3>Database Errors</h3>
<p>The Python DB-API 2.0 spec describes several types of exceptions &lt;https://www.python.org/dev/peps/pep-0249/#exceptions&gt;. Because most database drivers have their own implementations of these exceptions, Peewee simplifies things by providing its own wrappers around any implementation-specific exception classes. That way, you don't need to worry about importing any special exception classes, you can just use the ones from peewee:</p> <ul> <li><b>DatabaseError</b></li> <li><b>DataError</b></li> <li><b>IntegrityError</b></li> <li><b>InterfaceError</b></li> <li><b>InternalError</b></li> <li><b>NotSupportedError</b></li> <li><b>OperationalError</b></li> <li><b>ProgrammingError</b></li>
</ul><p><b>Note:</b></p> <p>All of these error classes extend <b>PeeweeException</b>.</p><h3>Logging queries</h3>
<p>All queries are logged to the <i>peewee</i> namespace using the standard library <b>logging</b> module. Queries are logged using the <i>DEBUG</i> level. If you're interested in doing something with the queries, you can simply register a handler.</p> 
<pre># Print all queries to stderr.
import logging
logger = logging.getLogger('peewee')
logger.addHandler(logging.StreamHandler())
logger.setLevel(logging.DEBUG)
</pre>
<h3>Adding a new Database Driver</h3>
<p>Peewee comes with built-in support for Postgres, MySQL, MariaDB and SQLite. These databases are very popular and run the gamut from fast, embeddable databases to heavyweight servers suitable for large-scale deployments. That being said, there are a ton of cool databases out there and adding support for your database-of-choice should be really easy, provided the driver supports the DB-API 2.0 spec &lt;http://www.python.org/dev/peps/pep-0249/&gt;.</p>
<p><b>Warning:</b></p> <p>Peewee requires the database connection be put into autocommit-mode.</p><p>The DB-API 2.0 spec should be familiar to you if you've used the standard library sqlite3 driver, psycopg2 or the like. Peewee currently relies on a handful of parts:</p> <ul> <li><i>Connection.commit</i></li> <li><i>Connection.execute</i></li> <li><i>Connection.rollback</i></li> <li><i>Cursor.description</i></li> <li><i>Cursor.fetchone</i></li>
</ul><p>These methods are generally wrapped up in higher-level abstractions and exposed by the <b>Database</b>, so even if your driver doesn't do these exactly you can still get a lot of mileage out of peewee. An example is the apsw sqlite driver &lt;http://code.google.com/p/apsw/&gt; in the &quot;playhouse&quot; module.</p>
<p>The first thing is to provide a subclass of <b>Database</b> that will open a connection, and ensure the connection is in autocommit-mode (thus disabling all the DB-API transaction semantics):</p> 
<pre>from peewee import Database
import foodb  # Our fictional DB-API 2.0 driver.
class FooDatabase(Database):
    def _connect(self, database):
        return foodb.connect(self.database, autocommit=True, **self.connect_params)
</pre>
<p>The <b>Database</b> provides a higher-level API and is responsible for executing queries, creating tables and indexes, and introspecting the database to get lists of tables. The above implementation is the absolute minimum needed, though some features will not work -- for best results you will want to additionally add a method for extracting a list of tables and indexes for a table from the database. We'll pretend that <b>FooDB</b> is a lot like MySQL and has special &quot;SHOW&quot; statements:</p> 
<pre>class FooDatabase(Database):
    def _connect(self):
        return foodb.connect(self.database, autocommit=True, **self.connect_params)
    def get_tables(self):
        res = self.execute('SHOW TABLES;')
        return [r[0] for r in res.fetchall()]
</pre>
<p>Other things the database handles that are not covered here include:</p> <ul> <li><b>last_insert_id()</b> and <b>rows_affected()</b></li> <li><b>param</b> and <b>quote</b>, which tell the SQL-generating code how to add parameter placeholders and quote entity names.</li> <li><b>field_types</b> for mapping data-types like INT or TEXT to their vendor-specific type names.</li> <li><b>operations</b> for mapping operations such as &quot;LIKE/ILIKE&quot; to their database equivalent</li>
</ul><p>Refer to the <b>Database</b> API reference or the source code &lt;https://github.com/coleifer/peewee/blob/master/peewee.py&gt;. for details.</p>
<p><b>Note:</b></p> <p>If your driver conforms to the DB-API 2.0 spec, there shouldn't be much work needed to get up and running.</p><p>Our new database can be used just like any of the other database subclasses:</p> 
<pre>from peewee import *
from foodb_ext import FooDatabase
db = FooDatabase('my_database', user='foo', password='secret')
class BaseModel(Model):
    class Meta:
        database = db
class Blog(BaseModel):
    title = CharField()
    contents = TextField()
    pub_date = DateTimeField()
</pre>
<h3>Models and Fields</h3>
<p><b>Model</b> classes, <b>Field</b> instances and model instances all map to database concepts:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Thing</td> <td>Corresponds to...</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Model class</td> <td>Database table</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field instance</td> <td>Column on a table</td> </tr> <tr> <td style="border-right-style: solid;">Model instance</td> <td>Row in a database table</td> </tr>
</table>
<p>The following code shows the typical way you will define your database connection and model classes.</p> 
<pre>import datetime
from peewee import *
db = SqliteDatabase('my_app.db')
class BaseModel(Model):
    class Meta:
        database = db
class User(BaseModel):
    username = CharField(unique=True)
class Tweet(BaseModel):
    user = ForeignKeyField(User, backref='tweets')
    message = TextField()
    created_date = DateTimeField(default=datetime.datetime.now)
    is_published = BooleanField(default=True)
</pre>
<dl> 
<dt>1.</dt> 
<dd>Create an instance of a <b>Database</b>.</dd>
</dl> 
<pre>db = SqliteDatabase('my_app.db')
</pre>
<p>The <b>db</b> object will be used to manage the connections to the Sqlite database. In this example we're using <b>SqliteDatabase</b>, but you could also use one of the other database engines.</p>
<dl> 
<dt>2.</dt> 
<dd>Create a base model class which specifies our database.</dd>
</dl> 
<pre>class BaseModel(Model):
    class Meta:
        database = db
</pre>
<p>It is good practice to define a base model class which establishes the database connection. This makes your code DRY as you will not have to specify the database for subsequent models.</p>
<p>Model configuration is kept namespaced in a special class called <b>Meta</b>. This convention is borrowed from Django. Meta configuration is passed on to subclasses, so our project's models will all subclass <i>BaseModel</i>. There are many different attributes you can configure using <i>Model.Meta</i>.</p>
<dl> 
<dt>3.</dt> 
<dd>Define a model class.</dd>
</dl> 
<pre>class User(BaseModel):
    username = CharField(unique=True)
</pre>
<p>Model definition uses the declarative style seen in other popular ORMs like SQLAlchemy or Django. Note that we are extending the <i>BaseModel</i> class so the <i>User</i> model will inherit the database connection.</p>
<p>We have explicitly defined a single <i>username</i> column with a unique constraint. Because we have not specified a primary key, peewee will automatically add an auto-incrementing integer primary key field named <i>id</i>.</p>
<p><b>Note:</b></p> <p>If you would like to start using peewee with an existing database, you can use pwiz, a model generator to automatically generate model definitions.</p><h3>Fields</h3>
<p>The <b>Field</b> class is used to describe the mapping of <b>Model</b> attributes to database columns. Each field type has a corresponding SQL storage class (i.e. varchar, int), and conversion between python data types and underlying storage is handled transparently.</p>
<p>When creating a <b>Model</b> class, fields are defined as class attributes. This should look familiar to users of the django framework. Here's an example:</p> 
<pre>class User(Model):
    username = CharField()
    join_date = DateTimeField()
    about_me = TextField()
</pre>
<p>In the above example, because none of the fields are initialized with <b>primary_key=True</b>, an auto-incrementing primary key will automatically be created and named &quot;id&quot;. Peewee uses <b>AutoField</b> to signify an auto-incrementing integer primary key, which implies <b>primary_key=True</b>.</p>
<p>There is one special type of field, <b>ForeignKeyField</b>, which allows you to represent foreign-key relationships between models in an intuitive way:</p> 
<pre>class Message(Model):
    user = ForeignKeyField(User, backref='messages')
    body = TextField()
    send_date = DateTimeField(default=datetime.datetime.now)
</pre>
<p>This allows you to write code like the following:</p> 
<pre>&gt;&gt;&gt; print(some_message.user.username)
Some User
&gt;&gt;&gt; for message in some_user.messages:
...     print(message.body)
some message
another message
yet another message
</pre>
<p><b>Note:</b></p> <p>Refer to the Relationships and Joins document for an in-depth discussion of foreign-keys, joins and relationships between models.</p><p>For full documentation on fields, see the Fields API notes</p> <h3>Field types table</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field Type</td> <td style="border-right-style: solid;">Sqlite</td> <td style="border-right-style: solid;">Postgresql</td> <td>MySQL</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>AutoField</b></td> <td style="border-right-style: solid;">integer</td> <td style="border-right-style: solid;">serial</td> <td>integer</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BigAutoField</b></td> <td style="border-right-style: solid;">integer</td> <td style="border-right-style: solid;">bigserial</td> <td>bigint</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>IntegerField</b></td> <td style="border-right-style: solid;">integer</td> <td style="border-right-style: solid;">integer</td> <td>integer</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BigIntegerField</b></td> <td style="border-right-style: solid;">integer</td> <td style="border-right-style: solid;">bigint</td> <td>bigint</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>SmallIntegerField</b></td> <td style="border-right-style: solid;">integer</td> <td style="border-right-style: solid;">smallint</td> <td>smallint</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>IdentityField</b></td> <td style="border-right-style: solid;">not supported</td> <td style="border-right-style: solid;">int identity</td> <td>not supported</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FloatField</b></td> <td style="border-right-style: solid;">real</td> <td style="border-right-style: solid;">real</td> <td>real</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DoubleField</b></td> <td style="border-right-style: solid;">real</td> <td style="border-right-style: solid;">double precision</td> <td>double precision</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DecimalField</b></td> <td style="border-right-style: solid;">decimal</td> <td style="border-right-style: solid;">numeric</td> <td>numeric</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CharField</b></td> <td style="border-right-style: solid;">varchar</td> <td style="border-right-style: solid;">varchar</td> <td>varchar</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FixedCharField</b></td> <td style="border-right-style: solid;">char</td> <td style="border-right-style: solid;">char</td> <td>char</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TextField</b></td> <td style="border-right-style: solid;">text</td> <td style="border-right-style: solid;">text</td> <td>text</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BlobField</b></td> <td style="border-right-style: solid;">blob</td> <td style="border-right-style: solid;">bytea</td> <td>blob</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BitField</b></td> <td style="border-right-style: solid;">integer</td> <td style="border-right-style: solid;">bigint</td> <td>bigint</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BigBitField</b></td> <td style="border-right-style: solid;">blob</td> <td style="border-right-style: solid;">bytea</td> <td>blob</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>UUIDField</b></td> <td style="border-right-style: solid;">text</td> <td style="border-right-style: solid;">uuid</td> <td>varchar(40)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BinaryUUIDField</b></td> <td style="border-right-style: solid;">blob</td> <td style="border-right-style: solid;">bytea</td> <td>varbinary(16)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DateTimeField</b></td> <td style="border-right-style: solid;">datetime</td> <td style="border-right-style: solid;">timestamp</td> <td>datetime</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DateField</b></td> <td style="border-right-style: solid;">date</td> <td style="border-right-style: solid;">date</td> <td>date</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TimeField</b></td> <td style="border-right-style: solid;">time</td> <td style="border-right-style: solid;">time</td> <td>time</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TimestampField</b></td> <td style="border-right-style: solid;">integer</td> <td style="border-right-style: solid;">integer</td> <td>integer</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>IPField</b></td> <td style="border-right-style: solid;">integer</td> <td style="border-right-style: solid;">bigint</td> <td>bigint</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BooleanField</b></td> <td style="border-right-style: solid;">integer</td> <td style="border-right-style: solid;">boolean</td> <td>bool</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>BareField</b></td> <td style="border-right-style: solid;">untyped</td> <td style="border-right-style: solid;">not supported</td> <td>not supported</td> </tr> <tr> <td style="border-right-style: solid;"><b>ForeignKeyField</b></td> <td style="border-right-style: solid;">integer</td> <td style="border-right-style: solid;">integer</td> <td>integer</td> </tr>
</table>
<p><b>Note:</b></p> <p>Don't see the field you're looking for in the above table? It's easy to create custom field types and use them with your models.</p>
<ul> <li>Creating a custom field</li> <li><b>Database</b>, particularly the <b>fields</b> parameter.</li>
</ul>
<h3>Field initialization arguments</h3>
<p>Parameters accepted by all field types and their default values:</p> <ul> <li><b>null = False</b> -- allow null values</li> <li><b>index = False</b> -- create an index on this column</li> <li><b>unique = False</b> -- create a unique index on this column. See also adding composite indexes.</li> <li><b>column_name = None</b> -- explicitly specify the column name in the database.</li> <li><b>default = None</b> -- any value or callable to use as a default for uninitialized models</li> <li><b>primary_key = False</b> -- primary key for the table</li> <li><b>constraints = None</b> - one or more constraints, e.g. <b>[Check('price &gt; 0')]</b></li> <li><b>sequence = None</b> -- sequence name (if backend supports it)</li> <li><b>collation = None</b> -- collation to use for ordering the field / index</li> <li><b>unindexed = False</b> -- indicate field on virtual table should be unindexed (<b>SQLite-only</b>)</li> <li><b>choices = None</b> -- optional iterable containing 2-tuples of <b>value</b>, <b>display</b></li> <li><b>help_text = None</b> -- string representing any helpful text for this field</li> <li><b>verbose_name = None</b> -- string representing the &quot;user-friendly&quot; name of this field</li> <li><b>index_type = None</b> -- specify a custom index-type, e.g. for Postgres you might specify a <b>'BRIN'</b> or <b>'GIN'</b> index.</li>
</ul><h3>Some fields take special parameters...</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field type</td> <td>Special Parameters</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>CharField</b></td> <td><b>max_length</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FixedCharField</b></td> <td><b>max_length</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DateTimeField</b></td> <td><b>formats</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DateField</b></td> <td><b>formats</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TimeField</b></td> <td><b>formats</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>TimestampField</b></td> <td><b>resolution</b>, <b>utc</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DecimalField</b></td> <td><b>max_digits</b>, <b>decimal_places</b>, <b>auto_round</b>, <b>rounding</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ForeignKeyField</b></td> <td><b>model</b>, <b>field</b>, <b>backref</b>, <b>on_delete</b>, <b>on_update</b>, <b>deferrable</b> <b>lazy_load</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>BareField</b></td> <td><b>adapt</b></td> </tr>
</table>
<p><b>Note:</b></p> <p>Both <b>default</b> and <b>choices</b> could be implemented at the database level as <i>DEFAULT</i> and <i>CHECK CONSTRAINT</i> respectively, but any application change would require a schema change. Because of this, <b>default</b> is implemented purely in python and <b>choices</b> are not validated but exist for metadata purposes only.</p><p>To add database (server-side) constraints, use the <b>constraints</b> parameter.</p>
<h3>Default field values</h3>
<p>Peewee can provide default values for fields when objects are created. For example to have an <b>IntegerField</b> default to zero rather than <b>NULL</b>, you could declare the field with a default value:</p> 
<pre>class Message(Model):
    context = TextField()
    read_count = IntegerField(default=0)
</pre>
<p>In some instances it may make sense for the default value to be dynamic. A common scenario is using the current date and time. Peewee allows you to specify a function in these cases, whose return value will be used when the object is created. Note we only provide the function, we do not actually <i>call</i> it:</p> 
<pre>class Message(Model):
    context = TextField()
    timestamp = DateTimeField(default=datetime.datetime.now)
</pre>
<p><b>Note:</b></p> <p>If you are using a field that accepts a mutable type (<i>list</i>, <i>dict</i>, etc), and would like to provide a default, it is a good idea to wrap your default value in a simple function so that multiple model instances are not sharing a reference to the same underlying object:</p> 
<pre>def house_defaults():
    return {'beds': 0, 'baths': 0}
class House(Model):
    number = TextField()
    street = TextField()
    attributes = JSONField(default=house_defaults)
</pre>
<p>The database can also provide the default value for a field. While peewee does not explicitly provide an API for setting a server-side default value, you can use the <b>constraints</b> parameter to specify the server default:</p> 
<pre>class Message(Model):
    context = TextField()
    timestamp = DateTimeField(constraints=[SQL('DEFAULT CURRENT_TIMESTAMP')])
</pre>
<p><b>Note:</b></p> <p><b>Remember:</b> when using the <b>default</b> parameter, the values are set by Peewee rather than being a part of the actual table and column definition.</p><h3>ForeignKeyField</h3>
<p><b>ForeignKeyField</b> is a special field type that allows one model to reference another. Typically a foreign key will contain the primary key of the model it relates to (but you can specify a particular column by specifying a <b>field</b>).</p>
<p>Foreign keys allow data to be normalized &lt;http://en.wikipedia.org/wiki/Database_normalization&gt;. In our example models, there is a foreign key from <b>Tweet</b> to <b>User</b>. This means that all the users are stored in their own table, as are the tweets, and the foreign key from tweet to user allows each tweet to <i>point</i> to a particular user object.</p>
<p><b>Note:</b></p> <p>Refer to the Relationships and Joins document for an in-depth discussion of foreign keys, joins and relationships between models.</p><p>In peewee, accessing the value of a <b>ForeignKeyField</b> will return the entire related object, e.g.:</p> 
<pre>tweets = (Tweet
          .select(Tweet, User)
          .join(User)
          .order_by(Tweet.created_date.desc()))
for tweet in tweets:
    print(tweet.user.username, tweet.message)
</pre>
<p><b>Note:</b></p> <p>In the example above the <b>User</b> data was selected as part of the query. For more examples of this technique, see the Avoiding N+1 document.</p><p>If we did not select the <b>User</b>, though, then an <b>additional query</b> would be issued to fetch the associated <b>User</b> data:</p> 
<pre>tweets = Tweet.select().order_by(Tweet.created_date.desc())
for tweet in tweets:
    # WARNING: an additional query will be issued for EACH tweet
    # to fetch the associated User data.
    print(tweet.user.username, tweet.message)
</pre>
<p>Sometimes you only need the associated primary key value from the foreign key column. In this case, Peewee follows the convention established by Django, of allowing you to access the raw foreign key value by appending <b>&quot;_id&quot;</b> to the foreign key field's name:</p> 
<pre>tweets = Tweet.select()
for tweet in tweets:
    # Instead of &quot;tweet.user&quot;, we will just get the raw ID value stored
    # in the column.
    print(tweet.user_id, tweet.message)
</pre>
<p>To prevent accidentally resolving a foreign-key and triggering an additional query, <b>ForeignKeyField</b> supports an initialization parameter <b>lazy_load</b> which, when disabled, behaves like the <b>&quot;_id&quot;</b> attribute. For example:</p> 
<pre>class Tweet(Model):
    # ... same fields, except we declare the user FK to have
    # lazy-load disabled:
    user = ForeignKeyField(User, backref='tweets', lazy_load=False)
for tweet in Tweet.select():
    print(tweet.user, tweet.message)
# With lazy-load disabled, accessing tweet.user will not perform an extra
# query and the user ID value is returned instead.
# e.g.:
# 1  tweet from user1
# 1  another from user1
# 2  tweet from user2
# However, if we eagerly load the related user object, then the user
# foreign key will behave like usual:
for tweet in Tweet.select(Tweet, User).join(User):
    print(tweet.user.username, tweet.message)
# user1  tweet from user1
# user1  another from user1
# user2  tweet from user1
</pre>
<h3>ForeignKeyField Back-references</h3>
<p><b>ForeignKeyField</b> allows for a backreferencing property to be bound to the target model. Implicitly, this property will be named <b>classname_set</b>, where <b>classname</b> is the lowercase name of the class, but can be overridden using the parameter <b>backref</b>:</p> 
<pre>class Message(Model):
    from_user = ForeignKeyField(User, backref='outbox')
    to_user = ForeignKeyField(User, backref='inbox')
    text = TextField()
for message in some_user.outbox:
    # We are iterating over all Messages whose from_user is some_user.
    print(message)
for message in some_user.inbox:
    # We are iterating over all Messages whose to_user is some_user
    print(message)
</pre>
<h3>DateTimeField, DateField and TimeField</h3>
<p>The three fields devoted to working with dates and times have special properties which allow access to things like the year, month, hour, etc.</p>
<p><b>DateField</b> has properties for:</p> <ul> <li><b>year</b></li> <li><b>month</b></li> <li><b>day</b></li>
</ul><p><b>TimeField</b> has properties for:</p> <ul> <li><b>hour</b></li> <li><b>minute</b></li> <li><b>second</b></li>
</ul><p><b>DateTimeField</b> has all of the above.</p>
<p>These properties can be used just like any other expression. Let's say we have an events calendar and want to highlight all the days in the current month that have an event attached:</p> 
<pre># Get the current time.
now = datetime.datetime.now()
# Get days that have events for the current month.
Event.select(Event.event_date.day.alias('day')).where(
    (Event.event_date.year == now.year) &amp;
    (Event.event_date.month == now.month))
</pre>
<p><b>Note:</b></p> <p>SQLite does not have a native date type, so dates are stored in formatted text columns. To ensure that comparisons work correctly, the dates need to be formatted so they are sorted lexicographically. That is why they are stored, by default, as <b>YYYY-MM-DD HH:MM:SS</b>.</p><h3>BitField and BigBitField</h3>
<p>The <b>BitField</b> and <b>BigBitField</b> are new as of 3.0.0. The former provides a subclass of <b>IntegerField</b> that is suitable for storing feature toggles as an integer bitmask. The latter is suitable for storing a bitmap for a large data-set, e.g. expressing membership or bitmap-type data.</p>
<p>As an example of using <b>BitField</b>, let's say we have a <i>Post</i> model and we wish to store certain True/False flags about how the post. We could store all these feature toggles in their own <b>BooleanField</b> objects, or we could use <b>BitField</b> instead:</p> 
<pre>class Post(Model):
    content = TextField()
    flags = BitField()
    is_favorite = flags.flag(1)
    is_sticky = flags.flag(2)
    is_minimized = flags.flag(4)
    is_deleted = flags.flag(8)
</pre>
<p>Using these flags is quite simple:</p> 
<pre>&gt;&gt;&gt; p = Post()
&gt;&gt;&gt; p.is_sticky = True
&gt;&gt;&gt; p.is_minimized = True
&gt;&gt;&gt; print(p.flags)  # Prints 4 | 2 --&gt; &quot;6&quot;
6
&gt;&gt;&gt; p.is_favorite
False
&gt;&gt;&gt; p.is_sticky
True
</pre>
<p>We can also use the flags on the Post class to build expressions in queries:</p> 
<pre># Generates a WHERE clause that looks like:
# WHERE (post.flags &amp; 1 != 0)
favorites = Post.select().where(Post.is_favorite)
# Query for sticky + favorite posts:
sticky_faves = Post.select().where(Post.is_sticky &amp; Post.is_favorite)
</pre>
<p>Since the <b>BitField</b> is stored in an integer, there is a maximum of 64 flags you can represent (64-bits is common size of integer column). For storing arbitrarily large bitmaps, you can instead use <b>BigBitField</b>, which uses an automatically managed buffer of bytes, stored in a <b>BlobField</b>.</p>
<p>When bulk-updating one or more bits in a <b>BitField</b>, you can use bitwise operators to set or clear one or more bits:</p> 
<pre># Set the 4th bit on all Post objects.
Post.update(flags=Post.flags | 8).execute()
# Clear the 1st and 3rd bits on all Post objects.
Post.update(flags=Post.flags &amp; ~(1 | 4)).execute()
</pre>
<p>For simple operations, the flags provide handy <b>set()</b> and <b>clear()</b> methods for setting or clearing an individual bit:</p> 
<pre># Set the &quot;is_deleted&quot; bit on all posts.
Post.update(flags=Post.is_deleted.set()).execute()
# Clear the &quot;is_deleted&quot; bit on all posts.
Post.update(flags=Post.is_deleted.clear()).execute()
</pre>
<p>Example usage:</p> 
<pre>class Bitmap(Model):
    data = BigBitField()
bitmap = Bitmap()
# Sets the ith bit, e.g. the 1st bit, the 11th bit, the 63rd, etc.
bits_to_set = (1, 11, 63, 31, 55, 48, 100, 99)
for bit_idx in bits_to_set:
    bitmap.data.set_bit(bit_idx)
# We can test whether a bit is set using &quot;is_set&quot;:
assert bitmap.data.is_set(11)
assert not bitmap.data.is_set(12)
# We can clear a bit:
bitmap.data.clear_bit(11)
assert not bitmap.data.is_set(11)
# We can also &quot;toggle&quot; a bit. Recall that the 63rd bit was set earlier.
assert bitmap.data.toggle_bit(63) is False
assert bitmap.data.toggle_bit(63) is True
assert bitmap.data.is_set(63)
# BigBitField supports item accessor by bit-number, e.g.:
assert bitmap.data[63]
bitmap.data[0] = 1
del bitmap.data[0]
# We can also combine bitmaps using bitwise operators, e.g.
b = Bitmap(data=b'\x01')
b.data |= b'\x02'
assert list(b.data) == [1, 1, 0, 0, 0, 0, 0, 0]
assert len(b.data) == 1
</pre>
<h3>BareField</h3>
<p>The <b>BareField</b> class is intended to be used only with SQLite. Since SQLite uses dynamic typing and data-types are not enforced, it can be perfectly fine to declare fields without <i>any</i> data-type. In those cases you can use <b>BareField</b>. It is also common for SQLite virtual tables to use meta-columns or untyped columns, so for those cases as well you may wish to use an untyped field (although for full-text search, you should use <b>SearchField</b> instead!).</p>
<p><b>BareField</b> accepts a special parameter <b>adapt</b>. This parameter is a function that takes a value coming from the database and converts it into the appropriate Python type. For instance, if you have a virtual table with an un-typed column but you know that it will return <b>int</b> objects, you can specify <b>adapt=int</b>.</p>
<p>Example:</p> 
<pre>db = SqliteDatabase(':memory:')
class Junk(Model):
    anything = BareField()
    class Meta:
        database = db
# Store multiple data-types in the Junk.anything column:
Junk.create(anything='a string')
Junk.create(anything=12345)
Junk.create(anything=3.14159)
</pre>
<h3>Creating a custom field</h3>
<p>It is easy to add support for custom field types in peewee. In this example we will create a UUID field for postgresql (which has a native UUID column type).</p>
<p>To add a custom field type you need to first identify what type of column the field data will be stored in. If you just want to add python behavior atop, say, a decimal field (for instance to make a currency field) you would just subclass <b>DecimalField</b>. On the other hand, if the database offers a custom column type you will need to let peewee know. This is controlled by the <b>Field.field_type</b> attribute.</p>
<p><b>Note:</b></p> <p>Peewee ships with a <b>UUIDField</b>, the following code is intended only as an example.</p><p>Let's start by defining our UUID field:</p> 
<pre>class UUIDField(Field):
    field_type = 'uuid'
</pre>
<p>We will store the UUIDs in a native UUID column. Since psycopg2 treats the data as a string by default, we will add two methods to the field to handle:</p> <ul> <li>The data coming out of the database to be used in our application</li> <li>The data from our python app going into the database</li>
</ul>
<pre>import uuid
class UUIDField(Field):
    field_type = 'uuid'
    def db_value(self, value):
        return value.hex  # convert UUID to hex string.
    def python_value(self, value):
        return uuid.UUID(value) # convert hex string to UUID
</pre>
<p><b>This step is optional.</b> By default, the <b>field_type</b> value will be used for the columns data-type in the database schema. If you need to support multiple databases which use different data-types for your field-data, we need to let the database know how to map this <i>uuid</i> label to an actual <i>uuid</i> column type in the database. Specify the overrides in the <b>Database</b> constructor:</p> 
<pre># Postgres, we use UUID data-type.
db = PostgresqlDatabase('my_db', field_types={'uuid': 'uuid'})
# Sqlite doesn't have a UUID type, so we use text type.
db = SqliteDatabase('my_db', field_types={'uuid': 'text'})
</pre>
<p>That is it! Some fields may support exotic operations, like the postgresql HStore field acts like a key/value store and has custom operators for things like <i>contains</i> and <i>update</i>. You can specify custom operations as well. For example code, check out the source code for the <b>HStoreField</b>, in <b>playhouse.postgres_ext</b>.</p> <h3>Field-naming conflicts</h3>
<p><b>Model</b> classes implement a number of class- and instance-methods, for example <b>Model.save()</b> or <b>Model.create()</b>. If you declare a field whose name coincides with a model method, it could cause problems. Consider:</p> 
<pre>class LogEntry(Model):
    event = TextField()
    create = TimestampField()  # Uh-oh.
    update = TimestampField()  # Uh-oh.
</pre>
<p>To avoid this problem while still using the desired column name in the database schema, explicitly specify the <b>column_name</b> while providing an alternative name for the field attribute:</p> 
<pre>class LogEntry(Model):
    event = TextField()
    create_ = TimestampField(column_name='create')
    update_ = TimestampField(column_name='update')
</pre>
<h3>Creating model tables</h3>
<p>In order to start using our models, its necessary to open a connection to the database and create the tables first. Peewee will run the necessary <i>CREATE</i> <i>TABLE</i> queries, additionally creating any constraints and indexes.</p> 
<pre># Connect to our database.
db.connect()
# Create the tables.
db.create_tables([User, Tweet])
</pre>
<p><b>Note:</b></p> <p>Strictly speaking, it is not necessary to call <b>connect()</b> but it is good practice to be explicit. That way if something goes wrong, the error occurs at the connect step, rather than some arbitrary time later.</p><p><b>Note:</b></p> <p>By default, Peewee includes an <b>IF NOT EXISTS</b> clause when creating tables. If you want to disable this, specify <b>safe=False</b>.</p><p>After you have created your tables, if you choose to modify your database schema (by adding, removing or otherwise changing the columns) you will need to either:</p> <ul> <li>Drop the table and re-create it.</li> <li>Run one or more <i>ALTER TABLE</i> queries. Peewee comes with a schema migration tool which can greatly simplify this. Check the schema migrations docs for details.</li>
</ul><h3>Model options and table metadata</h3>
<p>In order not to pollute the model namespace, model-specific configuration is placed in a special class called <i>Meta</i> (a convention borrowed from the django framework):</p> 
<pre>from peewee import *
contacts_db = SqliteDatabase('contacts.db')
class Person(Model):
    name = CharField()
    class Meta:
        database = contacts_db
</pre>
<p>This instructs peewee that whenever a query is executed on <i>Person</i> to use the contacts database.</p>
<p><b>Note:</b></p> <p>Take a look at the sample models - you will notice that we created a <b>BaseModel</b> that defined the database, and then extended. This is the preferred way to define a database and create models.</p><p>Once the class is defined, you should not access <b>ModelClass.Meta</b>, but instead use <b>ModelClass._meta</b>:</p> 
<pre>&gt;&gt;&gt; Person.Meta
Traceback (most recent call last):
  File &quot;&lt;stdin&gt;&quot;, line 1, in &lt;module&gt;
AttributeError: type object 'Person' has no attribute 'Meta'
&gt;&gt;&gt; Person._meta
&lt;peewee.ModelOptions object at 0x7f51a2f03790&gt;
</pre>
<p>The <b>ModelOptions</b> class implements several methods which may be of use for retrieving model metadata (such as lists of fields, foreign key relationships, and more).</p> 
<pre>&gt;&gt;&gt; Person._meta.fields
{'id': &lt;peewee.AutoField object at 0x7f51a2e92750&gt;,
 'name': &lt;peewee.CharField object at 0x7f51a2f0a510&gt;}
&gt;&gt;&gt; Person._meta.primary_key
&lt;peewee.AutoField object at 0x7f51a2e92750&gt;
&gt;&gt;&gt; Person._meta.database
&lt;peewee.SqliteDatabase object at 0x7f519bff6dd0&gt;
</pre>
<p>There are several options you can specify as <b>Meta</b> attributes. While most options are inheritable, some are table-specific and will not be inherited by subclasses.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td style="border-right-style: solid;">Meaning</td> <td>Inheritable?</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>database</b></td> <td style="border-right-style: solid;">database for model</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>table_name</b></td> <td style="border-right-style: solid;">name of the table to store data</td> <td>no</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>table_function</b></td> <td style="border-right-style: solid;">function to generate table name dynamically</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>indexes</b></td> <td style="border-right-style: solid;">a list of fields to index</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>primary_key</b></td> <td style="border-right-style: solid;">a <b>CompositeKey</b> instance</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>constraints</b></td> <td style="border-right-style: solid;">a list of table constraints</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>schema</b></td> <td style="border-right-style: solid;">the database schema for the model</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>only_save_dirty</b></td> <td style="border-right-style: solid;">when calling model.save(), only save dirty fields</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>options</b></td> <td style="border-right-style: solid;">dictionary of options for create table extensions</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>table_settings</b></td> <td style="border-right-style: solid;">list of setting strings to go after close parentheses</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>temporary</b></td> <td style="border-right-style: solid;">indicate temporary table</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>legacy_table_names</b></td> <td style="border-right-style: solid;">use legacy table name generation (enabled by default)</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>depends_on</b></td> <td style="border-right-style: solid;">indicate this table depends on another for creation</td> <td>no</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>without_rowid</b></td> <td style="border-right-style: solid;">indicate table should not have rowid (SQLite only)</td> <td>no</td> </tr> <tr> <td style="border-right-style: solid;"><b>strict_tables</b></td> <td style="border-right-style: solid;">indicate strict data-types (SQLite only, 3.37+)</td> <td>yes</td> </tr>
</table>
<p>Here is an example showing inheritable versus non-inheritable attributes:</p> 
<pre>&gt;&gt;&gt; db = SqliteDatabase(':memory:')
&gt;&gt;&gt; class ModelOne(Model):
...     class Meta:
...         database = db
...         table_name = 'model_one_tbl'
...
&gt;&gt;&gt; class ModelTwo(ModelOne):
...     pass
...
&gt;&gt;&gt; ModelOne._meta.database is ModelTwo._meta.database
True
&gt;&gt;&gt; ModelOne._meta.table_name == ModelTwo._meta.table_name
False
</pre>
<h3>Meta.primary_key</h3>
<p>The <b>Meta.primary_key</b> attribute is used to specify either a <b>CompositeKey</b> or to indicate that the model has <i>no</i> primary key. Composite primary keys are discussed in more detail here: Composite primary keys.</p>
<p>To indicate that a model should not have a primary key, then set <b>primary_key = False</b>.</p>
<p>Examples:</p> 
<pre>class BlogToTag(Model):
    &quot;&quot;&quot;A simple &quot;through&quot; table for many-to-many relationship.&quot;&quot;&quot;
    blog = ForeignKeyField(Blog)
    tag = ForeignKeyField(Tag)
    class Meta:
        primary_key = CompositeKey('blog', 'tag')
class NoPrimaryKey(Model):
    data = IntegerField()
    class Meta:
        primary_key = False
</pre>
<h3>Table Names</h3>
<p>By default Peewee will automatically generate a table name based on the name of your model class. The way the table-name is generated depends on the value of <b>Meta.legacy_table_names</b>. By default, <b>legacy_table_names=True</b> so as to avoid breaking backwards-compatibility. However, if you wish to use the new and improved table-name generation, you can specify <b>legacy_table_names=False</b>.</p>
<p>This table shows the differences in how a model name is converted to a SQL table name, depending on the value of <b>legacy_table_names</b>:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Model name</td> <td style="border-right-style: solid;">legacy_table_names=True</td> <td>legacy_table_names=False (new)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">User</td> <td style="border-right-style: solid;">user</td> <td>user</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">UserProfile</td> <td style="border-right-style: solid;">userprofile</td> <td>user_profile</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">APIResponse</td> <td style="border-right-style: solid;">apiresponse</td> <td>api_response</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">WebHTTPRequest</td> <td style="border-right-style: solid;">webhttprequest</td> <td>web_http_request</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">mixedCamelCase</td> <td style="border-right-style: solid;">mixedcamelcase</td> <td>mixed_camel_case</td> </tr> <tr> <td style="border-right-style: solid;">Name2Numbers3XYZ</td> <td style="border-right-style: solid;">name2numbers3xyz</td> <td>name2_numbers3_xyz</td> </tr>
</table>
<p><b>Attention:</b></p> <p>To preserve backwards-compatibility, the current release (Peewee 3.x) specifies <b>legacy_table_names=True</b> by default.</p><p>In the next major release (Peewee 4.0), <b>legacy_table_names</b> will have a default value of <b>False</b>.</p>
<p>To explicitly specify the table name for a model class, use the <b>table_name</b> Meta option. This feature can be useful for dealing with pre-existing database schemas that may have used awkward naming conventions:</p> 
<pre>class UserProfile(Model):
    class Meta:
        table_name = 'user_profile_tbl'
</pre>
<p>If you wish to implement your own naming convention, you can specify the <b>table_function</b> Meta option. This function will be called with your model class and should return the desired table name as a string. Suppose our company specifies that table names should be lower-cased and end with &quot;_tbl&quot;, we can implement this as a table function:</p> 
<pre>def make_table_name(model_class):
    model_name = model_class.__name__
    return model_name.lower() + '_tbl'
class BaseModel(Model):
    class Meta:
        table_function = make_table_name
class User(BaseModel):
    # table_name will be &quot;user_tbl&quot;.
class UserProfile(BaseModel):
    # table_name will be &quot;userprofile_tbl&quot;.
</pre>
<h3>Indexes and Constraints</h3>
<p>Peewee can create indexes on single or multiple columns, optionally including a <i>UNIQUE</i> constraint. Peewee also supports user-defined constraints on both models and fields.</p> <h3>Single-column indexes and constraints</h3>
<p>Single column indexes are defined using field initialization parameters. The following example adds a unique index on the <i>username</i> field, and a normal index on the <i>email</i> field:</p> 
<pre>class User(Model):
    username = CharField(unique=True)
    email = CharField(index=True)
</pre>
<p>To add a user-defined constraint on a column, you can pass it in using the <b>constraints</b> parameter. You may wish to specify a default value as part of the schema, or add a <b>CHECK</b> constraint, for example:</p> 
<pre>class Product(Model):
    name = CharField(unique=True)
    price = DecimalField(constraints=[Check('price &lt; 10000')])
    created = DateTimeField(
        constraints=[SQL(&quot;DEFAULT (datetime('now'))&quot;)])
</pre>
<h3>Multi-column indexes</h3>
<p>Multi-column indexes may be defined as <i>Meta</i> attributes using a nested tuple. Each database index is a 2-tuple, the first part of which is a tuple of the names of the fields, the second part a boolean indicating whether the index should be unique.</p> 
<pre>class Transaction(Model):
    from_acct = CharField()
    to_acct = CharField()
    amount = DecimalField()
    date = DateTimeField()
    class Meta:
        indexes = (
            # create a unique on from/to/date
            (('from_acct', 'to_acct', 'date'), True),
            # create a non-unique on from/to
            (('from_acct', 'to_acct'), False),
        )
</pre>
<p><b>Note:</b></p> <p>Remember to add a <b>trailing comma</b> if your tuple of indexes contains only one item:</p> 
<pre>class Meta:
    indexes = (
        (('first_name', 'last_name'), True),  # Note the trailing comma!
    )
</pre>
<h3>Advanced Index Creation</h3>
<p>Peewee supports a more structured API for declaring indexes on a model using the <b>Model.add_index()</b> method or by directly using the <b>ModelIndex</b> helper class.</p>
<p>Examples:</p> 
<pre>class Article(Model):
    name = TextField()
    timestamp = TimestampField()
    status = IntegerField()
    flags = IntegerField()
# Add an index on &quot;name&quot; and &quot;timestamp&quot; columns.
Article.add_index(Article.name, Article.timestamp)
# Add a partial index on name and timestamp where status = 1.
Article.add_index(Article.name, Article.timestamp,
                  where=(Article.status == 1))
# Create a unique index on timestamp desc, status &amp; 4.
idx = Article.index(
    Article.timestamp.desc(),
    Article.flags.bin_and(4),
    unique=True)
Article.add_index(idx)
</pre>
<p><b>Warning:</b></p> <p>SQLite does not support parameterized <b>CREATE INDEX</b> queries. This means that when using SQLite to create an index that involves an expression or scalar value, you will need to declare the index using the <b>SQL</b> helper:</p> 
<pre># SQLite does not support parameterized CREATE INDEX queries, so
# we declare it manually.
Article.add_index(SQL('CREATE INDEX ...'))
</pre>
<p>See <b>add_index()</b> for details.</p>
<p>For more information, see:</p> <ul> <li><b>Model.add_index()</b></li> <li><b>Model.index()</b></li> <li><b>ModelIndex</b></li> <li><b>Index</b></li>
</ul><h3>Table constraints</h3>
<p>Peewee allows you to add arbitrary constraints to your <b>Model</b>, that will be part of the table definition when the schema is created.</p>
<p>For instance, suppose you have a <i>people</i> table with a composite primary key of two columns, the person's first and last name. You wish to have another table relate to the <i>people</i> table, and to do this, you will need to define a foreign key constraint:</p> 
<pre>class Person(Model):
    first = CharField()
    last = CharField()
    class Meta:
        primary_key = CompositeKey('first', 'last')
class Pet(Model):
    owner_first = CharField()
    owner_last = CharField()
    pet_name = CharField()
    class Meta:
        constraints = [SQL('FOREIGN KEY(owner_first, owner_last) '
                           'REFERENCES person(first, last)')]
</pre>
<p>You can also implement <b>CHECK</b> constraints at the table level:</p> 
<pre>class Product(Model):
    name = CharField(unique=True)
    price = DecimalField()
    class Meta:
        constraints = [Check('price &lt; 10000')]
</pre>
<h3>Primary Keys, Composite Keys and other Tricks</h3>
<p>The <b>AutoField</b> is used to identify an auto-incrementing integer primary key. If you do not specify a primary key, Peewee will automatically create an auto-incrementing primary key named &quot;id&quot;.</p>
<p>To specify an auto-incrementing ID using a different field name, you can write:</p> 
<pre>class Event(Model):
    event_id = AutoField()  # Event.event_id will be auto-incrementing PK.
    name = CharField()
    timestamp = DateTimeField(default=datetime.datetime.now)
    metadata = BlobField()
</pre>
<p>You can identify a different field as the primary key, in which case an &quot;id&quot; column will not be created. In this example we will use a person's email address as the primary key:</p> 
<pre>class Person(Model):
    email = CharField(primary_key=True)
    name = TextField()
    dob = DateField()
</pre>
<p><b>Warning:</b></p> <p>I frequently see people write the following, expecting an auto-incrementing integer primary key:</p> 
<pre>class MyModel(Model):
    id = IntegerField(primary_key=True)
</pre>
<p>Peewee understands the above model declaration as a model with an integer primary key, but the value of that ID is determined by the application. To create an auto-incrementing integer primary key, you would instead write:</p> 
<pre>class MyModel(Model):
    id = AutoField()  # primary_key=True is implied.
</pre>
<p>Composite primary keys can be declared using <b>CompositeKey</b>. Note that doing this may cause issues with <b>ForeignKeyField</b>, as Peewee does not support the concept of a &quot;composite foreign-key&quot;. As such, I've found it only advisable to use composite primary keys in a handful of situations, such as trivial many-to-many junction tables:</p> 
<pre>class Image(Model):
    filename = TextField()
    mimetype = CharField()
class Tag(Model):
    label = CharField()
class ImageTag(Model):  # Many-to-many relationship.
    image = ForeignKeyField(Image)
    tag = ForeignKeyField(Tag)
    class Meta:
        primary_key = CompositeKey('image', 'tag')
</pre>
<p>In the extremely rare case you wish to declare a model with <i>no</i> primary key, you can specify <b>primary_key = False</b> in the model <b>Meta</b> options.</p> <h3>Non-integer primary keys</h3>
<p>If you would like use a non-integer primary key (which I generally don't recommend), you can specify <b>primary_key=True</b> when creating a field. When you wish to create a new instance for a model using a non-autoincrementing primary key, you need to be sure you <b>save()</b> specifying <b>force_insert=True</b>.</p> 
<pre>from peewee import *
class UUIDModel(Model):
    id = UUIDField(primary_key=True)
</pre>
<p>Auto-incrementing IDs are, as their name says, automatically generated for you when you insert a new row into the database. When you call <b>save()</b>, peewee determines whether to do an <i>INSERT</i> versus an <i>UPDATE</i> based on the presence of a primary key value. Since, with our uuid example, the database driver won't generate a new ID, we need to specify it manually. When we call save() for the first time, pass in <b>force_insert = True</b>:</p> 
<pre># This works because .create() will specify `force_insert=True`.
obj1 = UUIDModel.create(id=uuid.uuid4())
# This will not work, however. Peewee will attempt to do an update:
obj2 = UUIDModel(id=uuid.uuid4())
obj2.save() # WRONG
obj2.save(force_insert=True) # CORRECT
# Once the object has been created, you can call save() normally.
obj2.save()
</pre>
<p><b>Note:</b></p> <p>Any foreign keys to a model with a non-integer primary key will have a <b>ForeignKeyField</b> use the same underlying storage type as the primary key they are related to.</p><h3>Composite primary keys</h3>
<p>Peewee has very basic support for composite keys. In order to use a composite key, you must set the <b>primary_key</b> attribute of the model options to a <b>CompositeKey</b> instance:</p> 
<pre>class BlogToTag(Model):
    &quot;&quot;&quot;A simple &quot;through&quot; table for many-to-many relationship.&quot;&quot;&quot;
    blog = ForeignKeyField(Blog)
    tag = ForeignKeyField(Tag)
    class Meta:
        primary_key = CompositeKey('blog', 'tag')
</pre>
<p><b>Warning:</b></p> <p>Peewee does not support foreign-keys to models that define a <b>CompositeKey</b> primary key. If you wish to add a foreign-key to a model that has a composite primary key, replicate the columns on the related model and add a custom accessor (e.g. a property).</p><h3>Manually specifying primary keys</h3>
<p>Sometimes you do not want the database to automatically generate a value for the primary key, for instance when bulk loading relational data. To handle this on a <i>one-off</i> basis, you can simply tell peewee to turn off <b>auto_increment</b> during the import:</p> 
<pre>data = load_user_csv() # load up a bunch of data
User._meta.auto_increment = False # turn off auto incrementing IDs
with db.atomic():
    for row in data:
        u = User(id=row[0], username=row[1])
        u.save(force_insert=True) # &lt;-- force peewee to insert row
User._meta.auto_increment = True
</pre>
<p>Although a better way to accomplish the above, without resorting to hacks, is to use the <b>Model.insert_many()</b> API:</p> 
<pre>data = load_user_csv()
fields = [User.id, User.username]
with db.atomic():
    User.insert_many(data, fields=fields).execute()
</pre>
<p>If you <i>always</i> want to have control over the primary key, simply do not use the <b>AutoField</b> field type, but use a normal <b>IntegerField</b> (or other column type):</p> 
<pre>class User(BaseModel):
    id = IntegerField(primary_key=True)
    username = CharField()
&gt;&gt;&gt; u = User.create(id=999, username='somebody')
&gt;&gt;&gt; u.id
999
&gt;&gt;&gt; User.get(User.username == 'somebody').id
999
</pre>
<h3>Models without a Primary Key</h3>
<p>If you wish to create a model with no primary key, you can specify <b>primary_key = False</b> in the inner <b>Meta</b> class:</p> 
<pre>class MyData(BaseModel):
    timestamp = DateTimeField()
    value = IntegerField()
    class Meta:
        primary_key = False
</pre>
<p>This will yield the following DDL:</p> 
<pre>CREATE TABLE &quot;mydata&quot; (
  &quot;timestamp&quot; DATETIME NOT NULL,
  &quot;value&quot; INTEGER NOT NULL
)
</pre>
<p><b>Warning:</b></p> <p>Some model APIs may not work correctly for models without a primary key, for instance <b>save()</b> and <b>delete_instance()</b> (you can instead use <b>insert()</b>, <b>update()</b> and <b>delete()</b>).</p><h3>Self-referential foreign keys</h3>
<p>When creating a hierarchical structure it is necessary to create a self-referential foreign key which links a child object to its parent. Because the model class is not defined at the time you instantiate the self-referential foreign key, use the special string <b>'self'</b> to indicate a self-referential foreign key:</p> 
<pre>class Category(Model):
    name = CharField()
    parent = ForeignKeyField('self', null=True, backref='children')
</pre>
<p>As you can see, the foreign key points <i>upward</i> to the parent object and the back-reference is named <i>children</i>.</p>
<p><b>Attention:</b></p> <p>Self-referential foreign-keys should always be <b>null=True</b>.</p><p>When querying against a model that contains a self-referential foreign key you may sometimes need to perform a self-join. In those cases you can use <b>Model.alias()</b> to create a table reference. Here is how you might query the category and parent model using a self-join:</p> 
<pre>Parent = Category.alias()
GrandParent = Category.alias()
query = (Category
         .select(Category, Parent)
         .join(Parent, on=(Category.parent == Parent.id))
         .join(GrandParent, on=(Parent.parent == GrandParent.id))
         .where(GrandParent.name == 'some category')
         .order_by(Category.name))
</pre>
<h3>Circular foreign key dependencies</h3>
<p>Sometimes it happens that you will create a circular dependency between two tables.</p>
<p><b>Note:</b></p> <p>My personal opinion is that circular foreign keys are a code smell and should be refactored (by adding an intermediary table, for instance).</p><p>Adding circular foreign keys with peewee is a bit tricky because at the time you are defining either foreign key, the model it points to will not have been defined yet, causing a <b>NameError</b>.</p> 
<pre>class User(Model):
    username = CharField()
    favorite_tweet = ForeignKeyField(Tweet, null=True)  # NameError!!
class Tweet(Model):
    message = TextField()
    user = ForeignKeyField(User, backref='tweets')
</pre>
<p>One option is to simply use an <b>IntegerField</b> to store the raw ID:</p> 
<pre>class User(Model):
    username = CharField()
    favorite_tweet_id = IntegerField(null=True)
</pre>
<p>By using <b>DeferredForeignKey</b> we can get around the problem and still use a foreign key field:</p> 
<pre>class User(Model):
    username = CharField()
    # Tweet has not been defined yet so use the deferred reference.
    favorite_tweet = DeferredForeignKey('Tweet', null=True)
class Tweet(Model):
    message = TextField()
    user = ForeignKeyField(User, backref='tweets')
# Now that Tweet is defined, &quot;favorite_tweet&quot; has been converted into
# a ForeignKeyField.
print(User.favorite_tweet)
# &lt;ForeignKeyField: &quot;user&quot;.&quot;favorite_tweet&quot;&gt;
</pre>
<p>There is one more quirk to watch out for, though. When you call <b>create_table</b> we will again encounter the same issue. For this reason peewee will not automatically create a foreign key constraint for any <i>deferred</i> foreign keys.</p>
<p>To create the tables <i>and</i> the foreign-key constraint, you can use the <b>SchemaManager.create_foreign_key()</b> method to create the constraint after creating the tables:</p> 
<pre># Will create the User and Tweet tables, but does *not* create a
# foreign-key constraint on User.favorite_tweet.
db.create_tables([User, Tweet])
# Create the foreign-key constraint:
User._schema.create_foreign_key(User.favorite_tweet)
</pre>
<p><b>Note:</b></p> <p>Because SQLite has limited support for altering tables, foreign-key constraints cannot be added to a table after it has been created.</p><h3>Querying</h3>
<p>This section will cover the basic CRUD operations commonly performed on a relational database:</p> <ul> <li><b>Model.create()</b>, for executing <i>INSERT</i> queries.</li> <li><b>Model.save()</b> and <b>Model.update()</b>, for executing <i>UPDATE</i> queries.</li> <li><b>Model.delete_instance()</b> and <b>Model.delete()</b>, for executing <i>DELETE</i> queries.</li> <li><b>Model.select()</b>, for executing <i>SELECT</i> queries.</li>
</ul><p><b>Note:</b></p> <p>There is also a large collection of example queries taken from the Postgresql Exercises &lt;https://pgexercises.com/&gt; website. Examples are listed on the query examples document.</p><h3>Creating a new record</h3>
<p>You can use <b>Model.create()</b> to create a new model instance. This method accepts keyword arguments, where the keys correspond to the names of the model's fields. A new instance is returned and a row is added to the table.</p> 
<pre>&gt;&gt;&gt; User.create(username='Charlie')
&lt;__main__.User object at 0x2529350&gt;
</pre>
<p>This will <i>INSERT</i> a new row into the database. The primary key will automatically be retrieved and stored on the model instance.</p>
<p>Alternatively, you can build up a model instance programmatically and then call <b>save()</b>:</p> 
<pre>&gt;&gt;&gt; user = User(username='Charlie')
&gt;&gt;&gt; user.save()  # save() returns the number of rows modified.
1
&gt;&gt;&gt; user.id
1
&gt;&gt;&gt; huey = User()
&gt;&gt;&gt; huey.username = 'Huey'
&gt;&gt;&gt; huey.save()
1
&gt;&gt;&gt; huey.id
2
</pre>
<p>When a model has a foreign key, you can directly assign a model instance to the foreign key field when creating a new record.</p> 
<pre>&gt;&gt;&gt; tweet = Tweet.create(user=huey, message='Hello!')
</pre>
<p>You can also use the value of the related object's primary key:</p> 
<pre>&gt;&gt;&gt; tweet = Tweet.create(user=2, message='Hello again!')
</pre>
<p>If you simply wish to insert data and do not need to create a model instance, you can use <b>Model.insert()</b>:</p> 
<pre>&gt;&gt;&gt; User.insert(username='Mickey').execute()
3
</pre>
<p>After executing the insert query, the primary key of the new row is returned.</p>
<p><b>Note:</b></p> <p>There are several ways you can speed up bulk insert operations. Check out the Bulk inserts recipe section for more information.</p><h3>Bulk inserts</h3>
<p>There are a couple of ways you can load lots of data quickly. The naive approach is to simply call <b>Model.create()</b> in a loop:</p> 
<pre>data_source = [
    {'field1': 'val1-1', 'field2': 'val1-2'},
    {'field1': 'val2-1', 'field2': 'val2-2'},
    # ...
]
for data_dict in data_source:
    MyModel.create(**data_dict)
</pre>
<p>The above approach is slow for a couple of reasons:</p> <dl> 
<dt>1.</dt> 
<dd>If you are not wrapping the loop in a transaction then each call to <b>create()</b> happens in its own transaction. That is going to be really slow!</dd> 
<dt>2.</dt> 
<dd>There is a decent amount of Python logic getting in your way, and each <b>InsertQuery</b> must be generated and parsed into SQL.</dd> 
<dt>3.</dt> 
<dd>That's a lot of data (in terms of raw bytes of SQL) you are sending to your database to parse.</dd> 
<dt>4.</dt> 
<dd>We are retrieving the <i>last insert id</i>, which causes an additional query to be executed in some cases.</dd>
</dl><p>You can get a significant speedup by simply wrapping this in a transaction with <b>atomic()</b>.</p> 
<pre># This is much faster.
with db.atomic():
    for data_dict in data_source:
        MyModel.create(**data_dict)
</pre>
<p>The above code still suffers from points 2, 3 and 4. We can get another big boost by using <b>insert_many()</b>. This method accepts a list of tuples or dictionaries, and inserts multiple rows in a single query:</p> 
<pre>data_source = [
    {'field1': 'val1-1', 'field2': 'val1-2'},
    {'field1': 'val2-1', 'field2': 'val2-2'},
    # ...
]
# Fastest way to INSERT multiple rows.
MyModel.insert_many(data_source).execute()
</pre>
<p>The <b>insert_many()</b> method also accepts a list of row-tuples, provided you also specify the corresponding fields:</p> 
<pre># We can INSERT tuples as well...
data = [('val1-1', 'val1-2'),
        ('val2-1', 'val2-2'),
        ('val3-1', 'val3-2')]
# But we need to indicate which fields the values correspond to.
MyModel.insert_many(data, fields=[MyModel.field1, MyModel.field2]).execute()
</pre>
<p>It is also a good practice to wrap the bulk insert in a transaction:</p> 
<pre># You can, of course, wrap this in a transaction as well:
with db.atomic():
    MyModel.insert_many(data, fields=fields).execute()
</pre>
<p><b>Note:</b></p> <p>SQLite users should be aware of some caveats when using bulk inserts. Specifically, your SQLite3 version must be 3.7.11.0 or newer to take advantage of the bulk insert API. Additionally, by default SQLite limits the number of bound variables in a SQL query to <b>999</b> for SQLite versions prior to 3.32.0 (2020-05-22) and 32766 for SQLite versions after 3.32.0.</p><h3>Inserting rows in batches</h3>
<p>Depending on the number of rows in your data source, you may need to break it up into chunks. SQLite in particular typically has a limit of 999 or 32766 &lt;https://www.sqlite.org/limits.html#max_variable_number&gt; variables-per-query (batch size would then be 999 // row length or 32766 // row length).</p>
<p>You can write a loop to batch your data into chunks (in which case it is <b>strongly recommended</b> you use a transaction):</p> 
<pre># Insert rows 100 at a time.
with db.atomic():
    for idx in range(0, len(data_source), 100):
        MyModel.insert_many(data_source[idx:idx+100]).execute()
</pre>
<p>Peewee comes with a <b>chunked()</b> helper function which you can use for <i>efficiently</i> chunking a generic iterable into a series of <i>batch</i>-sized iterables:</p> 
<pre>from peewee import chunked
# Insert rows 100 at a time.
with db.atomic():
    for batch in chunked(data_source, 100):
        MyModel.insert_many(batch).execute()
</pre>
<h3>Alternatives</h3>
<p>The <b>Model.bulk_create()</b> method behaves much like <b>Model.insert_many()</b>, but instead it accepts a list of unsaved model instances to insert, and it optionally accepts a batch-size parameter. To use the <b>bulk_create()</b> API:</p> 
<pre># Read list of usernames from a file, for example.
with open('user_list.txt') as fh:
    # Create a list of unsaved User instances.
    users = [User(username=line.strip()) for line in fh.readlines()]
# Wrap the operation in a transaction and batch INSERT the users
# 100 at a time.
with db.atomic():
    User.bulk_create(users, batch_size=100)
</pre>
<p><b>Note:</b></p> <p>If you are using Postgresql (which supports the <b>RETURNING</b> clause), then the previously-unsaved model instances will have their new primary key values automatically populated.</p><p>In addition, Peewee also offers <b>Model.bulk_update()</b>, which can efficiently update one or more columns on a list of models. For example:</p> 
<pre># First, create 3 users with usernames u1, u2, u3.
u1, u2, u3 = [User.create(username='u%s' % i) for i in (1, 2, 3)]
# Now we'll modify the user instances.
u1.username = 'u1-x'
u2.username = 'u2-y'
u3.username = 'u3-z'
# Update all three users with a single UPDATE query.
User.bulk_update([u1, u2, u3], fields=[User.username])
</pre>
<p>This will result in executing the following SQL:</p> 
<pre>UPDATE &quot;users&quot; SET &quot;username&quot; = CASE &quot;users&quot;.&quot;id&quot;
    WHEN 1 THEN &quot;u1-x&quot;
    WHEN 2 THEN &quot;u2-y&quot;
    WHEN 3 THEN &quot;u3-z&quot; END
WHERE &quot;users&quot;.&quot;id&quot; IN (1, 2, 3);
</pre>
<p><b>Note:</b></p> <p>For large lists of objects, you should specify a reasonable batch_size and wrap the call to <b>bulk_update()</b> with <b>Database.atomic()</b>:</p> 
<pre>with database.atomic():
    User.bulk_update(list_of_users, fields=['username'], batch_size=50)
</pre>
<p><b>Warning:</b></p> <p><b>Model.bulk_update()</b> may not be the most efficient method for updating large numbers of records. This functionality is implemented such that we create a &quot;mapping&quot; of primary key to corresponding field values for all rows being updated using a SQL <b>CASE</b> statement.</p><p>Alternatively, you can use the <b>Database.batch_commit()</b> helper to process chunks of rows inside <i>batch</i>-sized transactions. This method also provides a workaround for databases besides Postgresql, when the primary-key of the newly-created rows must be obtained.</p> 
<pre># List of row data to insert.
row_data = [{'username': 'u1'}, {'username': 'u2'}, ...]
# Assume there are 789 items in row_data. The following code will result in
# 8 total transactions (7x100 rows + 1x89 rows).
for row in db.batch_commit(row_data, 100):
    User.create(**row)
</pre>
<h3>Bulk-loading from another table</h3>
<p>If the data you would like to bulk load is stored in another table, you can also create <i>INSERT</i> queries whose source is a <i>SELECT</i> query. Use the <b>Model.insert_from()</b> method:</p> 
<pre>res = (TweetArchive
       .insert_from(
           Tweet.select(Tweet.user, Tweet.message),
           fields=[TweetArchive.user, TweetArchive.message])
       .execute())
</pre>
<p>The above query is equivalent to the following SQL:</p> 
<pre>INSERT INTO &quot;tweet_archive&quot; (&quot;user_id&quot;, &quot;message&quot;)
SELECT &quot;user_id&quot;, &quot;message&quot; FROM &quot;tweet&quot;;
</pre>
<h3>Updating existing records</h3>
<p>Once a model instance has a primary key, any subsequent call to <b>save()</b> will result in an <i>UPDATE</i> rather than another <i>INSERT</i>. The model's primary key will not change:</p> 
<pre>&gt;&gt;&gt; user.save()  # save() returns the number of rows modified.
1
&gt;&gt;&gt; user.id
1
&gt;&gt;&gt; user.save()
&gt;&gt;&gt; user.id
1
&gt;&gt;&gt; huey.save()
1
&gt;&gt;&gt; huey.id
2
</pre>
<p>If you want to update multiple records, issue an <i>UPDATE</i> query. The following example will update all <b>Tweet</b> objects, marking them as <i>published</i>, if they were created before today. <b>Model.update()</b> accepts keyword arguments where the keys correspond to the model's field names:</p> 
<pre>&gt;&gt;&gt; today = datetime.today()
&gt;&gt;&gt; query = Tweet.update(is_published=True).where(Tweet.creation_date &lt; today)
&gt;&gt;&gt; query.execute()  # Returns the number of rows that were updated.
4
</pre>
<p>For more information, see the documentation on <b>Model.update()</b>, <b>Update</b> and <b>Model.bulk_update()</b>.</p>
<p><b>Note:</b></p> <p>If you would like more information on performing atomic updates (such as incrementing the value of a column), check out the atomic update recipes.</p><h3>Atomic updates</h3>
<p>Peewee allows you to perform atomic updates. Let's suppose we need to update some counters. The naive approach would be to write something like this:</p> 
<pre>&gt;&gt;&gt; for stat in Stat.select().where(Stat.url == request.url):
...     stat.counter += 1
...     stat.save()
</pre>
<p><b>Do not do this!</b> Not only is this slow, but it is also vulnerable to race conditions if multiple processes are updating the counter at the same time.</p>
<p>Instead, you can update the counters atomically using <b>update()</b>:</p> 
<pre>&gt;&gt;&gt; query = Stat.update(counter=Stat.counter + 1).where(Stat.url == request.url)
&gt;&gt;&gt; query.execute()
</pre>
<p>You can make these update statements as complex as you like. Let's give all our employees a bonus equal to their previous bonus plus 10% of their salary:</p> 
<pre>&gt;&gt;&gt; query = Employee.update(bonus=(Employee.bonus + (Employee.salary * .1)))
&gt;&gt;&gt; query.execute()  # Give everyone a bonus!
</pre>
<p>We can even use a subquery to update the value of a column. Suppose we had a denormalized column on the <b>User</b> model that stored the number of tweets a user had made, and we updated this value periodically. Here is how you might write such a query:</p> 
<pre>&gt;&gt;&gt; subquery = Tweet.select(fn.COUNT(Tweet.id)).where(Tweet.user == User.id)
&gt;&gt;&gt; update = User.update(num_tweets=subquery)
&gt;&gt;&gt; update.execute()
</pre>
<h3>Upsert</h3>
<p>Peewee provides support for varying types of upsert functionality. With SQLite prior to 3.24.0 and MySQL, Peewee offers the <b>replace()</b>, which allows you to insert a record or, in the event of a constraint violation, replace the existing record. For Sqlite 3.24+ and Postgres, peewee provides full support for <b>ON CONFLICT</b> queries.</p>
<p>Example of using <b>replace()</b> and <b>on_conflict_replace()</b>:</p> 
<pre>class User(Model):
    username = TextField(unique=True)
    last_login = DateTimeField(null=True)
# Insert or update the user. The &quot;last_login&quot; value will be updated
# regardless of whether the user existed previously.
user_id = (User
           .replace(username='the-user', last_login=datetime.now())
           .execute())
# This query is equivalent:
user_id = (User
           .insert(username='the-user', last_login=datetime.now())
           .on_conflict_replace()
           .execute())
</pre>
<p><b>Note:</b></p> <p>In addition to <i>replace</i>, SQLite, MySQL and Postgresql provide an <i>ignore</i> action (see: <b>on_conflict_ignore()</b>) if you simply wish to insert and ignore any potential constraint violation.</p><p><b>MySQL</b> supports upsert via the <i>ON DUPLICATE KEY UPDATE</i> clause. For example:</p> 
<pre>class User(Model):
    username = TextField(unique=True)
    last_login = DateTimeField(null=True)
    login_count = IntegerField()
# Insert a new user.
User.create(username='huey', login_count=0)
# Simulate the user logging in. The login count and timestamp will be
# either created or updated correctly.
now = datetime.now()
rowid = (User
         .insert(username='huey', last_login=now, login_count=1)
         .on_conflict(
             preserve=[User.last_login],  # Use the value we would have inserted.
             update={User.login_count: User.login_count + 1})
         .execute())
</pre>
<p>In the above example, we could safely invoke the upsert query as many times as we wanted. The login count will be incremented atomically, the last login column will be updated, and no duplicate rows will be created.</p>
<p><b>Postgresql and SQLite</b> (3.24.0 and newer) provide a different syntax that allows for more granular control over which constraint violation should trigger the conflict resolution, and what values should be updated or preserved.</p>
<p>Example of using <b>on_conflict()</b> to perform a Postgresql-style upsert (or SQLite 3.24+):</p> 
<pre>class User(Model):
    username = TextField(unique=True)
    last_login = DateTimeField(null=True)
    login_count = IntegerField()
# Insert a new user.
User.create(username='huey', login_count=0)
# Simulate the user logging in. The login count and timestamp will be
# either created or updated correctly.
now = datetime.now()
rowid = (User
         .insert(username='huey', last_login=now, login_count=1)
         .on_conflict(
             conflict_target=[User.username],  # Which constraint?
             preserve=[User.last_login],  # Use the value we would have inserted.
             update={User.login_count: User.login_count + 1})
         .execute())
</pre>
<p>In the above example, we could safely invoke the upsert query as many times as we wanted. The login count will be incremented atomically, the last login column will be updated, and no duplicate rows will be created.</p>
<p><b>Note:</b></p> <p>The main difference between MySQL and Postgresql/SQLite is that Postgresql and SQLite require that you specify a <b>conflict_target</b>.</p><p>Here is a more advanced (if contrived) example using the <b>EXCLUDED</b> namespace. The <b>EXCLUDED</b> helper allows us to reference values in the conflicting data. For our example, we'll assume a simple table mapping a unique key (string) to a value (integer):</p> 
<pre>class KV(Model):
    key = CharField(unique=True)
    value = IntegerField()
# Create one row.
KV.create(key='k1', value=1)
# Demonstrate usage of EXCLUDED.
# Here we will attempt to insert a new value for a given key. If that
# key already exists, then we will update its value with the *sum* of its
# original value and the value we attempted to insert -- provided that
# the new value is larger than the original value.
query = (KV.insert(key='k1', value=10)
         .on_conflict(conflict_target=[KV.key],
                      update={KV.value: KV.value + EXCLUDED.value},
                      where=(EXCLUDED.value &gt; KV.value)))
# Executing the above query will result in the following data being
# present in the &quot;kv&quot; table:
# (key='k1', value=11)
query.execute()
# If we attempted to execute the query *again*, then nothing would be
# updated, as the new value (10) is now less than the value in the
# original row (11).
</pre>
<p>There are several important concepts to understand when using <b>ON CONFLICT</b>:</p> <ul> <li><b>conflict_target=</b>: which column(s) have the UNIQUE constraint. For a user table, this might be the user's email.</li> <li><b>preserve=</b>: if a conflict occurs, this parameter is used to indicate which values from the <b>new</b> data we wish to update.</li> <li><b>update=</b>: if a conflict occurs, this is a mapping of data to apply to the pre-existing row.</li> <li><b>EXCLUDED</b>: this &quot;magic&quot; namespace allows you to reference the new data that would have been inserted if the constraint hadn't failed.</li>
</ul><p>Full example:</p> 
<pre>class User(Model):
    email = CharField(unique=True)  # Unique identifier for user.
    last_login = DateTimeField()
    login_count = IntegerField(default=0)
    ip_log = TextField(default='')
# Demonstrates the above 4 concepts.
def login(email, ip):
    rowid = (User
             .insert({User.email: email,
                      User.last_login: datetime.now(),
                      User.login_count: 1,
                      User.ip_log: ip})
             .on_conflict(
                 # If the INSERT fails due to a constraint violation on the
                 # user email, then perform an UPDATE instead.
                 conflict_target=[User.email],
                 # Set the &quot;last_login&quot; to the value we would have inserted
                 # (our call to datetime.now()).
                 preserve=[User.last_login],
                 # Increment the user's login count and prepend the new IP
                 # to the user's ip history.
                 update={User.login_count: User.login_count + 1,
                         User.ip_log: fn.CONCAT(EXCLUDED.ip_log, ',', User.ip_log)})
             .execute())
    return rowid
# This will insert the initial row, returning the new row id (1).
print(login('test@example.com', '127.1'))
# Because test@example.com exists, this will trigger the UPSERT. The row id
# from above is returned again (1).
print(login('test@example.com', '127.2'))
u = User.get()
print(u.login_count, u.ip_log)
# Prints &quot;2 127.2,127.1&quot;
</pre>
<p>For more information, see <b>Insert.on_conflict()</b> and <b>OnConflict</b>.</p> <h3>Deleting records</h3>
<p>To delete a single model instance, you can use the <b>Model.delete_instance()</b> shortcut. <b>delete_instance()</b> will delete the given model instance and can optionally delete any dependent objects recursively (by specifying <i>recursive=True</i>).</p> 
<pre>&gt;&gt;&gt; user = User.get(User.id == 1)
&gt;&gt;&gt; user.delete_instance()  # Returns the number of rows deleted.
1
&gt;&gt;&gt; User.get(User.id == 1)
UserDoesNotExist: instance matching query does not exist:
SQL: SELECT t1.&quot;id&quot;, t1.&quot;username&quot; FROM &quot;user&quot; AS t1 WHERE t1.&quot;id&quot; = ?
PARAMS: [1]
</pre>
<p>To delete an arbitrary set of rows, you can issue a <i>DELETE</i> query. The following will delete all <b>Tweet</b> objects that are over one year old:</p> 
<pre>&gt;&gt;&gt; query = Tweet.delete().where(Tweet.creation_date &lt; one_year_ago)
&gt;&gt;&gt; query.execute()  # Returns the number of rows deleted.
7
</pre>
<p>For more information, see the documentation on:</p> <ul> <li><b>Model.delete_instance()</b></li> <li><b>Model.delete()</b></li> <li><b>DeleteQuery</b></li>
</ul><h3>Selecting a single record</h3>
<p>You can use the <b>Model.get()</b> method to retrieve a single instance matching the given query. For primary-key lookups, you can also use the shortcut method <b>Model.get_by_id()</b>.</p>
<p>This method is a shortcut that calls <b>Model.select()</b> with the given query, but limits the result set to a single row. Additionally, if no model matches the given query, a <b>DoesNotExist</b> exception will be raised.</p> 
<pre>&gt;&gt;&gt; User.get(User.id == 1)
&lt;__main__.User object at 0x25294d0&gt;
&gt;&gt;&gt; User.get_by_id(1)  # Same as above.
&lt;__main__.User object at 0x252df10&gt;
&gt;&gt;&gt; User[1]  # Also same as above.
&lt;__main__.User object at 0x252dd10&gt;
&gt;&gt;&gt; User.get(User.id == 1).username
u'Charlie'
&gt;&gt;&gt; User.get(User.username == 'Charlie')
&lt;__main__.User object at 0x2529410&gt;
&gt;&gt;&gt; User.get(User.username == 'nobody')
UserDoesNotExist: instance matching query does not exist:
SQL: SELECT t1.&quot;id&quot;, t1.&quot;username&quot; FROM &quot;user&quot; AS t1 WHERE t1.&quot;username&quot; = ?
PARAMS: ['nobody']
</pre>
<p>For more advanced operations, you can use <b>SelectBase.get()</b>. The following query retrieves the latest tweet from the user named <i>charlie</i>:</p> 
<pre>&gt;&gt;&gt; (Tweet
...  .select()
...  .join(User)
...  .where(User.username == 'charlie')
...  .order_by(Tweet.created_date.desc())
...  .get())
&lt;__main__.Tweet object at 0x2623410&gt;
</pre>
<p>For more information, see the documentation on:</p> <ul> <li><b>Model.get()</b></li> <li><b>Model.get_by_id()</b></li> <li><b>Model.get_or_none()</b> - if no matching row is found, return <b>None</b>.</li> <li><b>Model.select()</b></li> <li><b>SelectBase.get()</b></li> <li><b>SelectBase.first()</b> - return first record of result-set or <b>None</b>.</li>
</ul><h3>Create or get</h3>
<p>Peewee has one helper method for performing &quot;get/create&quot; type operations: <b>Model.get_or_create()</b>, which first attempts to retrieve the matching row. Failing that, a new row will be created.</p>
<p>For &quot;create or get&quot; type logic, typically one would rely on a <i>unique</i> constraint or primary key to prevent the creation of duplicate objects. As an example, let's say we wish to implement registering a new user account using the example User model. The <i>User</i> model has a <i>unique</i> constraint on the username field, so we will rely on the database's integrity guarantees to ensure we don't end up with duplicate usernames:</p> 
<pre>try:
    with db.atomic():
        return User.create(username=username)
except peewee.IntegrityError:
    # `username` is a unique column, so this username already exists,
    # making it safe to call .get().
    return User.get(User.username == username)
</pre>
<p>You can easily encapsulate this type of logic as a <b>classmethod</b> on your own <b>Model</b> classes.</p>
<p>The above example first attempts at creation, then falls back to retrieval, relying on the database to enforce a unique constraint. If you prefer to attempt to retrieve the record first, you can use <b>get_or_create()</b>. This method is implemented along the same lines as the Django function of the same name. You can use the Django-style keyword argument filters to specify your <b>WHERE</b> conditions. The function returns a 2-tuple containing the instance and a boolean value indicating if the object was created.</p>
<p>Here is how you might implement user account creation using <b>get_or_create()</b>:</p> 
<pre>user, created = User.get_or_create(username=username)
</pre>
<p>Suppose we have a different model <b>Person</b> and would like to get or create a person object. The only conditions we care about when retrieving the <b>Person</b> are their first and last names, <b>but</b> if we end up needing to create a new record, we will also specify their date-of-birth and favorite color:</p> 
<pre>person, created = Person.get_or_create(
    first_name=first_name,
    last_name=last_name,
    defaults={'dob': dob, 'favorite_color': 'green'})
</pre>
<p>Any keyword argument passed to <b>get_or_create()</b> will be used in the <b>get()</b> portion of the logic, except for the <b>defaults</b> dictionary, which will be used to populate values on newly-created instances.</p>
<p>For more details read the documentation for <b>Model.get_or_create()</b>.</p> <h3>Selecting multiple records</h3>
<p>We can use <b>Model.select()</b> to retrieve rows from the table. When you construct a <i>SELECT</i> query, the database will return any rows that correspond to your query. Peewee allows you to iterate over these rows, as well as use indexing and slicing operations:</p> 
<pre>&gt;&gt;&gt; query = User.select()
&gt;&gt;&gt; [user.username for user in query]
['Charlie', 'Huey', 'Peewee']
&gt;&gt;&gt; query[1]
&lt;__main__.User at 0x7f83e80f5550&gt;
&gt;&gt;&gt; query[1].username
'Huey'
&gt;&gt;&gt; query[:2]
[&lt;__main__.User at 0x7f83e80f53a8&gt;, &lt;__main__.User at 0x7f83e80f5550&gt;]
</pre>
<p><b>Select</b> queries are smart, in that you can iterate, index and slice the query multiple times but the query is only executed once.</p>
<p>In the following example, we will simply call <b>select()</b> and iterate over the return value, which is an instance of <b>Select</b>. This will return all the rows in the <i>User</i> table:</p> 
<pre>&gt;&gt;&gt; for user in User.select():
...     print(user.username)
...
Charlie
Huey
Peewee
</pre>
<p><b>Note:</b></p> <p>Subsequent iterations of the same query will not hit the database as the results are cached. To disable this behavior (to reduce memory usage), call <b>Select.iterator()</b> when iterating.</p><p>When iterating over a model that contains a foreign key, be careful with the way you access values on related models. Accidentally resolving a foreign key or iterating over a back-reference can cause N+1 query behavior.</p>
<p>When you create a foreign key, such as <b>Tweet.user</b>, you can use the <i>backref</i> to create a back-reference (<b>User.tweets</b>). Back-references are exposed as <b>Select</b> instances:</p> 
<pre>&gt;&gt;&gt; tweet = Tweet.get()
&gt;&gt;&gt; tweet.user  # Accessing a foreign key returns the related model.
&lt;tw.User at 0x7f3ceb017f50&gt;
&gt;&gt;&gt; user = User.get()
&gt;&gt;&gt; user.tweets  # Accessing a back-reference returns a query.
&lt;peewee.ModelSelect at 0x7f73db3bafd0&gt;
</pre>
<p>You can iterate over the <b>user.tweets</b> back-reference just like any other <b>Select</b>:</p> 
<pre>&gt;&gt;&gt; for tweet in user.tweets:
...     print(tweet.message)
...
hello world
this is fun
look at this picture of my food
</pre>
<p>In addition to returning model instances, <b>Select</b> queries can return dictionaries, tuples and namedtuples. Depending on your use-case, you may find it easier to work with rows as dictionaries, for example:</p> 
<pre>&gt;&gt;&gt; query = User.select().dicts()
&gt;&gt;&gt; for row in query:
...     print(row)
{'id': 1, 'username': 'Charlie'}
{'id': 2, 'username': 'Huey'}
{'id': 3, 'username': 'Peewee'}
</pre>
<p>See <b>namedtuples()</b>, <b>tuples()</b>, <b>dicts()</b> for more information.</p> <h3>Iterating over large result-sets</h3>
<p>By default peewee will cache the rows returned when iterating over a <b>Select</b> query. This is an optimization to allow multiple iterations as well as indexing and slicing without causing additional queries. This caching can be problematic, however, when you plan to iterate over a large number of rows.</p>
<p>To reduce the amount of memory used by peewee when iterating over a query, use the <b>iterator()</b> method. This method allows you to iterate without caching each model returned, using much less memory when iterating over large result sets.</p> 
<pre># Let's assume we've got 10 million stat objects to dump to a csv file.
stats = Stat.select()
# Our imaginary serializer class
serializer = CSVSerializer()
# Loop over all the stats and serialize.
for stat in stats.iterator():
    serializer.serialize_object(stat)
</pre>
<p>For simple queries you can see further speed improvements by returning rows as dictionaries, namedtuples or tuples. The following methods can be used on any <b>Select</b> query to change the result row type:</p> <ul> <li><b>dicts()</b></li> <li><b>namedtuples()</b></li> <li><b>tuples()</b></li>
</ul><p>Don't forget to append the <b>iterator()</b> method call to also reduce memory consumption. For example, the above code might look like:</p> 
<pre># Let's assume we've got 10 million stat objects to dump to a csv file.
stats = Stat.select()
# Our imaginary serializer class
serializer = CSVSerializer()
# Loop over all the stats (rendered as tuples, without caching) and serialize.
for stat_tuple in stats.tuples().iterator():
    serializer.serialize_tuple(stat_tuple)
</pre>
<p>When iterating over a large number of rows that contain columns from multiple tables, peewee will reconstruct the model graph for each row returned. This operation can be slow for complex graphs. For example, if we were selecting a list of tweets along with the username and avatar of the tweet's author, Peewee would have to create two objects for each row (a tweet and a user). In addition to the above row-types, there is a fourth method <b>objects()</b> which will return the rows as model instances, but will not attempt to resolve the model graph.</p>
<p>For example:</p> 
<pre>query = (Tweet
         .select(Tweet, User)  # Select tweet and user data.
         .join(User))
# Note that the user columns are stored in a separate User instance
# accessible at tweet.user:
for tweet in query:
    print(tweet.user.username, tweet.content)
# Using &quot;.objects()&quot; will not create the tweet.user object and assigns all
# user attributes to the tweet instance:
for tweet in query.objects():
    print(tweet.username, tweet.content)
</pre>
<p>For maximum performance, you can execute queries and then iterate over the results using the underlying database cursor. <b>Database.execute()</b> accepts a query object, executes the query, and returns a DB-API 2.0 <b>Cursor</b> object. The cursor will return the raw row-tuples:</p> 
<pre>query = Tweet.select(Tweet.content, User.username).join(User)
cursor = database.execute(query)
for (content, username) in cursor:
    print(username, '-&gt;', content)
</pre>
<h3>Filtering records</h3>
<p>You can filter for particular records using normal python operators. Peewee supports a wide variety of query operators.</p> 
<pre>&gt;&gt;&gt; user = User.get(User.username == 'Charlie')
&gt;&gt;&gt; for tweet in Tweet.select().where(Tweet.user == user, Tweet.is_published == True):
...     print(tweet.user.username, '-&gt;', tweet.message)
...
Charlie -&gt; hello world
Charlie -&gt; this is fun
&gt;&gt;&gt; for tweet in Tweet.select().where(Tweet.created_date &lt; datetime.datetime(2011, 1, 1)):
...     print(tweet.message, tweet.created_date)
...
Really old tweet 2010-01-01 00:00:00
</pre>
<p>You can also filter across joins:</p> 
<pre>&gt;&gt;&gt; for tweet in Tweet.select().join(User).where(User.username == 'Charlie'):
...     print(tweet.message)
hello world
this is fun
look at this picture of my food
</pre>
<p>If you want to express a complex query, use parentheses and python's bitwise <i>or</i> and <i>and</i> operators:</p> 
<pre>&gt;&gt;&gt; Tweet.select().join(User).where(
...     (User.username == 'Charlie') |
...     (User.username == 'Peewee Herman'))
</pre>
<p><b>Note:</b></p> <p>Note that Peewee uses <b>bitwise</b> operators (<b>&amp;</b> and <b>|</b>) rather than logical operators (<b>and</b> and <b>or</b>). The reason for this is that Python coerces the return value of logical operations to a boolean value. This is also the reason why &quot;IN&quot; queries must be expressed using <b>.in_()</b> rather than the <b>in</b> operator.</p><p>Check out the table of query operations to see what types of queries are possible.</p>
<p><b>Note:</b></p> <p>A lot of fun things can go in the where clause of a query, such as:</p>
<ul> <li>A field expression, e.g. <b>User.username == 'Charlie'</b></li> <li>A function expression, e.g. <b>fn.Lower(fn.Substr(User.username, 1, 1)) == 'a'</b></li> <li>A comparison of one column to another, e.g. <b>Employee.salary &lt; (Employee.tenure * 1000) + 40000</b></li>
</ul>
<p>You can also nest queries, for example tweets by users whose username starts with &quot;a&quot;:</p> 
<pre># get users whose username starts with &quot;a&quot;
a_users = User.select().where(fn.Lower(fn.Substr(User.username, 1, 1)) == 'a')
# the &quot;.in_()&quot; method signifies an &quot;IN&quot; query
a_user_tweets = Tweet.select().where(Tweet.user.in_(a_users))
</pre>
<h3>More query examples</h3>
<p><b>Note:</b></p> <p>For a wide range of example queries, see the Query Examples document, which shows how to implements queries from the PostgreSQL Exercises &lt;https://pgexercises.com/&gt; website.</p><p>Get active users:</p> 
<pre>User.select().where(User.active == True)
</pre>
<p>Get users who are either staff or superusers:</p> 
<pre>User.select().where(
    (User.is_staff == True) | (User.is_superuser == True))
</pre>
<p>Get tweets by user named &quot;charlie&quot;:</p> 
<pre>Tweet.select().join(User).where(User.username == 'charlie')
</pre>
<p>Get tweets by staff or superusers (assumes FK relationship):</p> 
<pre>Tweet.select().join(User).where(
    (User.is_staff == True) | (User.is_superuser == True))
</pre>
<p>Get tweets by staff or superusers using a subquery:</p> 
<pre>staff_super = User.select(User.id).where(
    (User.is_staff == True) | (User.is_superuser == True))
Tweet.select().where(Tweet.user.in_(staff_super))
</pre>
<h3>Sorting records</h3>
<p>To return rows in order, use the <b>order_by()</b> method:</p> 
<pre>&gt;&gt;&gt; for t in Tweet.select().order_by(Tweet.created_date):
...     print(t.pub_date)
...
2010-01-01 00:00:00
2011-06-07 14:08:48
2011-06-07 14:12:57
&gt;&gt;&gt; for t in Tweet.select().order_by(Tweet.created_date.desc()):
...     print(t.pub_date)
...
2011-06-07 14:12:57
2011-06-07 14:08:48
2010-01-01 00:00:00
</pre>
<p>You can also use <b>+</b> and <b>-</b> prefix operators to indicate ordering:</p> 
<pre># The following queries are equivalent:
Tweet.select().order_by(Tweet.created_date.desc())
Tweet.select().order_by(-Tweet.created_date)  # Note the &quot;-&quot; prefix.
# Similarly you can use &quot;+&quot; to indicate ascending order, though ascending
# is the default when no ordering is otherwise specified.
User.select().order_by(+User.username)
</pre>
<p>You can also order across joins. Assuming you want to order tweets by the username of the author, then by created_date:</p> 
<pre>query = (Tweet
         .select()
         .join(User)
         .order_by(User.username, Tweet.created_date.desc()))
</pre>

<pre>SELECT t1.&quot;id&quot;, t1.&quot;user_id&quot;, t1.&quot;message&quot;, t1.&quot;is_published&quot;, t1.&quot;created_date&quot;
FROM &quot;tweet&quot; AS t1
INNER JOIN &quot;user&quot; AS t2
  ON t1.&quot;user_id&quot; = t2.&quot;id&quot;
ORDER BY t2.&quot;username&quot;, t1.&quot;created_date&quot; DESC
</pre>
<p>When sorting on a calculated value, you can either include the necessary SQL expressions, or reference the alias assigned to the value. Here are two examples illustrating these methods:</p> 
<pre># Let's start with our base query. We want to get all usernames and the number of
# tweets they've made. We wish to sort this list from users with most tweets to
# users with fewest tweets.
query = (User
         .select(User.username, fn.COUNT(Tweet.id).alias('num_tweets'))
         .join(Tweet, JOIN.LEFT_OUTER)
         .group_by(User.username))
</pre>
<p>You can order using the same COUNT expression used in the <b>select</b> clause. In the example below we are ordering by the <b>COUNT()</b> of tweet ids descending:</p> 
<pre>query = (User
         .select(User.username, fn.COUNT(Tweet.id).alias('num_tweets'))
         .join(Tweet, JOIN.LEFT_OUTER)
         .group_by(User.username)
         .order_by(fn.COUNT(Tweet.id).desc()))
</pre>
<p>Alternatively, you can reference the alias assigned to the calculated value in the <b>select</b> clause. This method has the benefit of being a bit easier to read. Note that we are not referring to the named alias directly, but are wrapping it using the <b>SQL</b> helper:</p> 
<pre>query = (User
         .select(User.username, fn.COUNT(Tweet.id).alias('num_tweets'))
         .join(Tweet, JOIN.LEFT_OUTER)
         .group_by(User.username)
         .order_by(SQL('num_tweets').desc()))
</pre>
<p>Or, to do things the &quot;peewee&quot; way:</p> 
<pre>ntweets = fn.COUNT(Tweet.id)
query = (User
         .select(User.username, ntweets.alias('num_tweets'))
         .join(Tweet, JOIN.LEFT_OUTER)
         .group_by(User.username)
         .order_by(ntweets.desc())
</pre>
<h3>Getting random records</h3>
<p>Occasionally you may want to pull a random record from the database. You can accomplish this by ordering by the <i>random</i> or <i>rand</i> function (depending on your database):</p>
<p>Postgresql and Sqlite use the <i>Random</i> function:</p> 
<pre># Pick 5 lucky winners:
LotteryNumber.select().order_by(fn.Random()).limit(5)
</pre>
<p>MySQL uses <i>Rand</i>:</p> 
<pre># Pick 5 lucky winners:
LotteryNumber.select().order_by(fn.Rand()).limit(5)
</pre>
<h3>Paginating records</h3>
<p>The <b>paginate()</b> method makes it easy to grab a <i>page</i> or records. <b>paginate()</b> takes two parameters, <b>page_number</b>, and <b>items_per_page</b>.</p>
<p><b>Attention:</b></p> <p>Page numbers are 1-based, so the first page of results will be page 1.</p>
<pre>&gt;&gt;&gt; for tweet in Tweet.select().order_by(Tweet.id).paginate(2, 10):
...     print(tweet.message)
...
tweet 10
tweet 11
tweet 12
tweet 13
tweet 14
tweet 15
tweet 16
tweet 17
tweet 18
tweet 19
</pre>
<p>If you would like more granular control, you can always use <b>limit()</b> and <b>offset()</b>.</p> <h3>Counting records</h3>
<p>You can count the number of rows in any select query:</p> 
<pre>&gt;&gt;&gt; Tweet.select().count()
100
&gt;&gt;&gt; Tweet.select().where(Tweet.id &gt; 50).count()
50
</pre>
<p>Peewee will wrap your query in an outer query that performs a count, which results in SQL like:</p> 
<pre>SELECT COUNT(1) FROM ( ... your query ... );
</pre>
<h3>Aggregating records</h3>
<p>Suppose you have some users and want to get a list of them along with the count of tweets in each.</p> 
<pre>query = (User
         .select(User, fn.Count(Tweet.id).alias('count'))
         .join(Tweet, JOIN.LEFT_OUTER)
         .group_by(User))
</pre>
<p>The resulting query will return <i>User</i> objects with all their normal attributes plus an additional attribute <i>count</i> which will contain the count of tweets for each user. We use a left outer join to include users who have no tweets.</p>
<p>Let's assume you have a tagging application and want to find tags that have a certain number of related objects. For this example we'll use some different models in a many-to-many configuration:</p> 
<pre>class Photo(Model):
    image = CharField()
class Tag(Model):
    name = CharField()
class PhotoTag(Model):
    photo = ForeignKeyField(Photo)
    tag = ForeignKeyField(Tag)
</pre>
<p>Now say we want to find tags that have at least 5 photos associated with them:</p> 
<pre>query = (Tag
         .select()
         .join(PhotoTag)
         .join(Photo)
         .group_by(Tag)
         .having(fn.Count(Photo.id) &gt; 5))
</pre>
<p>This query is equivalent to the following SQL:</p> 
<pre>SELECT t1.&quot;id&quot;, t1.&quot;name&quot;
FROM &quot;tag&quot; AS t1
INNER JOIN &quot;phototag&quot; AS t2 ON t1.&quot;id&quot; = t2.&quot;tag_id&quot;
INNER JOIN &quot;photo&quot; AS t3 ON t2.&quot;photo_id&quot; = t3.&quot;id&quot;
GROUP BY t1.&quot;id&quot;, t1.&quot;name&quot;
HAVING Count(t3.&quot;id&quot;) &gt; 5
</pre>
<p>Suppose we want to grab the associated count and store it on the tag:</p> 
<pre>query = (Tag
         .select(Tag, fn.Count(Photo.id).alias('count'))
         .join(PhotoTag)
         .join(Photo)
         .group_by(Tag)
         .having(fn.Count(Photo.id) &gt; 5))
</pre>
<h3>Retrieving Scalar Values</h3>
<p>You can retrieve scalar values by calling <b>Query.scalar()</b>. For instance:</p> 
<pre>&gt;&gt;&gt; PageView.select(fn.Count(fn.Distinct(PageView.url))).scalar()
100
</pre>
<p>You can retrieve multiple scalar values by passing <b>as_tuple=True</b>:</p> 
<pre>&gt;&gt;&gt; Employee.select(
...     fn.Min(Employee.salary), fn.Max(Employee.salary)
... ).scalar(as_tuple=True)
(30000, 50000)
</pre>
<h3>Window functions</h3>
<p>A <b>Window</b> function refers to an aggregate function that operates on a sliding window of data that is being processed as part of a <b>SELECT</b> query. Window functions make it possible to do things like:</p> <dl> 
<dt>1.</dt> 
<dd>Perform aggregations against subsets of a result-set.</dd> 
<dt>2.</dt> 
<dd>Calculate a running total.</dd> 
<dt>3.</dt> 
<dd>Rank results.</dd> 
<dt>4.</dt> 
<dd>Compare a row value to a value in the preceding (or succeeding!) row(s).</dd>
</dl><p>peewee comes with support for SQL window functions, which can be created by calling <b>Function.over()</b> and passing in your partitioning or ordering parameters.</p>
<p>For the following examples, we'll use the following model and sample data:</p> 
<pre>class Sample(Model):
    counter = IntegerField()
    value = FloatField()
data = [(1, 10),
        (1, 20),
        (2, 1),
        (2, 3),
        (3, 100)]
Sample.insert_many(data, fields=[Sample.counter, Sample.value]).execute()
</pre>
<p>Our sample table now contains:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">id</td> <td style="border-right-style: solid;">counter</td> <td>value</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">1</td> <td>10.0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td style="border-right-style: solid;">1</td> <td>20.0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td style="border-right-style: solid;">2</td> <td>1.0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td style="border-right-style: solid;">2</td> <td>3.0</td> </tr> <tr> <td style="border-right-style: solid;">5</td> <td style="border-right-style: solid;">3</td> <td>100.0</td> </tr>
</table> <h3>Ordered Windows</h3>
<p>Let's calculate a running sum of the <b>value</b> field. In order for it to be a &quot;running&quot; sum, we need it to be ordered, so we'll order with respect to the Sample's <b>id</b> field:</p> 
<pre>query = Sample.select(
    Sample.counter,
    Sample.value,
    fn.SUM(Sample.value).over(order_by=[Sample.id]).alias('total'))
for sample in query:
    print(sample.counter, sample.value, sample.total)
# 1    10.    10.
# 1    20.    30.
# 2     1.    31.
# 2     3.    34.
# 3   100    134.
</pre>
<p>For another example, we'll calculate the difference between the current value and the previous value, when ordered by the <b>id</b>:</p> 
<pre>difference = Sample.value - fn.LAG(Sample.value, 1).over(order_by=[Sample.id])
query = Sample.select(
    Sample.counter,
    Sample.value,
    difference.alias('diff'))
for sample in query:
    print(sample.counter, sample.value, sample.diff)
# 1    10.   NULL
# 1    20.    10.  -- (20 - 10)
# 2     1.   -19.  -- (1 - 20)
# 2     3.     2.  -- (3 - 1)
# 3   100     97.  -- (100 - 3)
</pre>
<h3>Partitioned Windows</h3>
<p>Let's calculate the average <b>value</b> for each distinct &quot;counter&quot; value. Notice that there are three possible values for the <b>counter</b> field (1, 2, and 3). We can do this by calculating the <b>AVG()</b> of the <b>value</b> column over a window that is partitioned depending on the <b>counter</b> field:</p> 
<pre>query = Sample.select(
    Sample.counter,
    Sample.value,
    fn.AVG(Sample.value).over(partition_by=[Sample.counter]).alias('cavg'))
for sample in query:
    print(sample.counter, sample.value, sample.cavg)
# 1    10.    15.
# 1    20.    15.
# 2     1.     2.
# 2     3.     2.
# 3   100    100.
</pre>
<p>We can use ordering within partitions by specifying both the <b>order_by</b> and <b>partition_by</b> parameters. For an example, let's rank the samples by value within each distinct <b>counter</b> group.</p> 
<pre>query = Sample.select(
    Sample.counter,
    Sample.value,
    fn.RANK().over(
        order_by=[Sample.value],
        partition_by=[Sample.counter]).alias('rank'))
for sample in query:
    print(sample.counter, sample.value, sample.rank)
# 1    10.    1
# 1    20.    2
# 2     1.    1
# 2     3.    2
# 3   100     1
</pre>
<h3>Bounded windows</h3>
<p>By default, window functions are evaluated using an <i>unbounded preceding</i> start for the window, and the <i>current row</i> as the end. We can change the bounds of the window our aggregate functions operate on by specifying a <b>start</b> and/or <b>end</b> in the call to <b>Function.over()</b>. Additionally, Peewee comes with helper-methods on the <b>Window</b> object for generating the appropriate boundary references:</p> <ul> <li><b>Window.CURRENT_ROW</b> - attribute that references the current row.</li> <li><b>Window.preceding()</b> - specify number of row(s) preceding, or omit number to indicate <b>all</b> preceding rows.</li> <li><b>Window.following()</b> - specify number of row(s) following, or omit number to indicate <b>all</b> following rows.</li>
</ul><p>To examine how boundaries work, we'll calculate a running total of the <b>value</b> column, ordered with respect to <b>id</b>, <b>but</b> we'll only look the running total of the current row and it's two preceding rows:</p> 
<pre>query = Sample.select(
    Sample.counter,
    Sample.value,
    fn.SUM(Sample.value).over(
        order_by=[Sample.id],
        start=Window.preceding(2),
        end=Window.CURRENT_ROW).alias('rsum'))
for sample in query:
    print(sample.counter, sample.value, sample.rsum)
# 1    10.    10.
# 1    20.    30.  -- (20 + 10)
# 2     1.    31.  -- (1 + 20 + 10)
# 2     3.    24.  -- (3 + 1 + 20)
# 3   100    104.  -- (100 + 3 + 1)
</pre>
<p><b>Note:</b></p> <p>Technically we did not need to specify the <b>end=Window.CURRENT</b> because that is the default. It was shown in the example for demonstration.</p><p>Let's look at another example. In this example we will calculate the &quot;opposite&quot; of a running total, in which the total sum of all values is decreased by the value of the samples, ordered by <b>id</b>. To accomplish this, we'll calculate the sum from the current row to the last row.</p> 
<pre>query = Sample.select(
    Sample.counter,
    Sample.value,
    fn.SUM(Sample.value).over(
        order_by=[Sample.id],
        start=Window.CURRENT_ROW,
        end=Window.following()).alias('rsum'))
# 1    10.   134.  -- (10 + 20 + 1 + 3 + 100)
# 1    20.   124.  -- (20 + 1 + 3 + 100)
# 2     1.   104.  -- (1 + 3 + 100)
# 2     3.   103.  -- (3 + 100)
# 3   100    100.  -- (100)
</pre>
<h3>Filtered Aggregates</h3>
<p>Aggregate functions may also support filter functions (Postgres and Sqlite 3.25+), which get translated into a <b>FILTER (WHERE...)</b> clause. Filter expressions are added to an aggregate function with the <b>Function.filter()</b> method.</p>
<p>For an example, we will calculate the running sum of the <b>value</b> field with respect to the <b>id</b>, but we will filter-out any samples whose <b>counter=2</b>.</p> 
<pre>query = Sample.select(
    Sample.counter,
    Sample.value,
    fn.SUM(Sample.value).filter(Sample.counter != 2).over(
        order_by=[Sample.id]).alias('csum'))
for sample in query:
    print(sample.counter, sample.value, sample.csum)
# 1    10.    10.
# 1    20.    30.
# 2     1.    30.
# 2     3.    30.
# 3   100    130.
</pre>
<p><b>Note:</b></p> <p>The call to <b>filter()</b> must precede the call to <b>over()</b>.</p><h3>Reusing Window Definitions</h3>
<p>If you intend to use the same window definition for multiple aggregates, you can create a <b>Window</b> object. The <b>Window</b> object takes the same parameters as <b>Function.over()</b>, and can be passed to the <b>over()</b> method in-place of the individual parameters.</p>
<p>Here we'll declare a single window, ordered with respect to the sample <b>id</b>, and call several window functions using that window definition:</p> 
<pre>win = Window(order_by=[Sample.id])
query = Sample.select(
    Sample.counter,
    Sample.value,
    fn.LEAD(Sample.value).over(win),
    fn.LAG(Sample.value).over(win),
    fn.SUM(Sample.value).over(win)
).window(win)  # Include our window definition in query.
for row in query.tuples():
    print(row)
# counter  value  lead()  lag()  sum()
# 1          10.     20.   NULL    10.
# 1          20.      1.    10.    30.
# 2           1.      3.    20.    31.
# 2           3.    100.     1.    34.
# 3         100.    NULL     3.   134.
</pre>
<h3>Multiple window definitions</h3>
<p>In the previous example, we saw how to declare a <b>Window</b> definition and re-use it for multiple different aggregations. You can include as many window definitions as you need in your queries, but it is necessary to ensure each window has a unique alias:</p> 
<pre>w1 = Window(order_by=[Sample.id]).alias('w1')
w2 = Window(partition_by=[Sample.counter]).alias('w2')
query = Sample.select(
    Sample.counter,
    Sample.value,
    fn.SUM(Sample.value).over(w1).alias('rsum'),  # Running total.
    fn.AVG(Sample.value).over(w2).alias('cavg')   # Avg per category.
).window(w1, w2)  # Include our window definitions.
for sample in query:
    print(sample.counter, sample.value, sample.rsum, sample.cavg)
# counter  value   rsum     cavg
# 1          10.     10.     15.
# 1          20.     30.     15.
# 2           1.     31.      2.
# 2           3.     34.      2.
# 3         100     134.    100.
</pre>
<p>Similarly, if you have multiple window definitions that share similar definitions, it is possible to extend a previously-defined window definition. For example, here we will be partitioning the data-set by the counter value, so we'll be doing our aggregations with respect to the counter. Then we'll define a second window that extends this partitioning, and adds an ordering clause:</p> 
<pre>w1 = Window(partition_by=[Sample.counter]).alias('w1')
# By extending w1, this window definition will also be partitioned
# by &quot;counter&quot;.
w2 = Window(extends=w1, order_by=[Sample.value.desc()]).alias('w2')
query = (Sample
         .select(Sample.counter, Sample.value,
                 fn.SUM(Sample.value).over(w1).alias('group_sum'),
                 fn.RANK().over(w2).alias('revrank'))
         .window(w1, w2)
         .order_by(Sample.id))
for sample in query:
    print(sample.counter, sample.value, sample.group_sum, sample.revrank)
# counter  value   group_sum   revrank
# 1        10.     30.         2
# 1        20.     30.         1
# 2        1.      4.          2
# 2        3.      4.          1
# 3        100.    100.        1
</pre>
<h3>Frame types: RANGE vs ROWS vs GROUPS</h3>
<p>Depending on the frame type, the database will process ordered groups differently. Let's create two additional <b>Sample</b> rows to visualize the difference:</p> 
<pre>&gt;&gt;&gt; Sample.create(counter=1, value=20.)
&lt;Sample 6&gt;
&gt;&gt;&gt; Sample.create(counter=2, value=1.)
&lt;Sample 7&gt;
</pre>
<p>Our table now contains:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">id</td> <td style="border-right-style: solid;">counter</td> <td>value</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">1</td> <td>10.0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td style="border-right-style: solid;">1</td> <td>20.0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td style="border-right-style: solid;">2</td> <td>1.0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td style="border-right-style: solid;">2</td> <td>3.0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5</td> <td style="border-right-style: solid;">3</td> <td>100.0</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">6</td> <td style="border-right-style: solid;">1</td> <td>20.0</td> </tr> <tr> <td style="border-right-style: solid;">7</td> <td style="border-right-style: solid;">2</td> <td>1.0</td> </tr>
</table>
<p>Let's examine the difference by calculating a &quot;running sum&quot; of the samples, ordered with respect to the <b>counter</b> and <b>value</b> fields. To specify the frame type, we can use either:</p> <ul> <li><b>Window.RANGE</b></li> <li><b>Window.ROWS</b></li> <li><b>Window.GROUPS</b></li>
</ul><p>The behavior of <b>RANGE</b>, when there are logical duplicates, may lead to unexpected results:</p> 
<pre>query = Sample.select(
    Sample.counter,
    Sample.value,
    fn.SUM(Sample.value).over(
        order_by=[Sample.counter, Sample.value],
        frame_type=Window.RANGE).alias('rsum'))
for sample in query.order_by(Sample.counter, Sample.value):
    print(sample.counter, sample.value, sample.rsum)
# counter  value   rsum
# 1          10.     10.
# 1          20.     50.
# 1          20.     50.
# 2           1.     52.
# 2           1.     52.
# 2           3.     55.
# 3         100     155.
</pre>
<p>With the inclusion of the new rows we now have some rows that have duplicate <b>category</b> and <b>value</b> values. The <b>RANGE</b> frame type causes these duplicates to be evaluated together rather than separately.</p>
<p>The more expected result can be achieved by using <b>ROWS</b> as the frame-type:</p> 
<pre>query = Sample.select(
    Sample.counter,
    Sample.value,
    fn.SUM(Sample.value).over(
        order_by=[Sample.counter, Sample.value],
        frame_type=Window.ROWS).alias('rsum'))
for sample in query.order_by(Sample.counter, Sample.value):
    print(sample.counter, sample.value, sample.rsum)
# counter  value   rsum
# 1          10.     10.
# 1          20.     30.
# 1          20.     50.
# 2           1.     51.
# 2           1.     52.
# 2           3.     55.
# 3         100     155.
</pre>
<p>Peewee uses these rules for determining what frame-type to use:</p> <ul> <li>If the user specifies a <b>frame_type</b>, that frame type will be used.</li> <li>If <b>start</b> and/or <b>end</b> boundaries are specified Peewee will default to using <b>ROWS</b>.</li> <li>If the user did not specify frame type or start/end boundaries, Peewee will use the database default, which is <b>RANGE</b>.</li>
</ul><p>The <b>Window.GROUPS</b> frame type looks at the window range specification in terms of groups of rows, based on the ordering term(s). Using <b>GROUPS</b>, we can define the frame so it covers distinct groupings of rows. Let's look at an example:</p> 
<pre>query = (Sample
         .select(Sample.counter, Sample.value,
                 fn.SUM(Sample.value).over(
                    order_by=[Sample.counter, Sample.value],
                    frame_type=Window.GROUPS,
                    start=Window.preceding(1)).alias('gsum'))
         .order_by(Sample.counter, Sample.value))
for sample in query:
    print(sample.counter, sample.value, sample.gsum)
#  counter   value    gsum
#  1         10       10
#  1         20       50
#  1         20       50   (10) + (20+0)
#  2         1        42
#  2         1        42   (20+20) + (1+1)
#  2         3        5    (1+1) + 3
#  3         100      103  (3) + 100
</pre>
<p>As you can hopefully infer, the window is grouped by its ordering term, which is <b>(counter, value)</b>. We are looking at a window that extends between one previous group and the current group.</p>
<p><b>Note:</b></p> <p>For information about the window function APIs, see:</p>
<ul> <li><b>Function.over()</b></li> <li><b>Function.filter()</b></li> <li><b>Window</b></li>
</ul>
<p>For general information on window functions, read the postgres window functions tutorial &lt;https://www.postgresql.org/docs/current/tutorial-window.html&gt;</p>
<p>Additionally, the postgres docs &lt;https://www.postgresql.org/docs/current/sql-select.html#SQL-WINDOW&gt; and the sqlite docs &lt;https://www.sqlite.org/windowfunctions.html&gt; contain a lot of good information.</p>
<h3>Retrieving row tuples / dictionaries / namedtuples</h3>
<p>Sometimes you do not need the overhead of creating model instances and simply want to iterate over the row data without needing all the APIs provided <b>Model</b>. To do this, use:</p> <ul> <li><b>dicts()</b></li> <li><b>namedtuples()</b></li> <li><b>tuples()</b></li> <li><b>objects()</b> -- accepts an arbitrary constructor function which is called with the row tuple.</li>
</ul>
<pre>stats = (Stat
         .select(Stat.url, fn.Count(Stat.url))
         .group_by(Stat.url)
         .tuples())
# iterate over a list of 2-tuples containing the url and count
for stat_url, stat_count in stats:
    print(stat_url, stat_count)
</pre>
<p>Similarly, you can return the rows from the cursor as dictionaries using <b>dicts()</b>:</p> 
<pre>stats = (Stat
         .select(Stat.url, fn.Count(Stat.url).alias('ct'))
         .group_by(Stat.url)
         .dicts())
# iterate over a list of 2-tuples containing the url and count
for stat in stats:
    print(stat['url'], stat['ct'])
</pre>
<h3>Returning Clause</h3>
<p><b>PostgresqlDatabase</b> supports a <b>RETURNING</b> clause on <b>UPDATE</b>, <b>INSERT</b> and <b>DELETE</b> queries. Specifying a <b>RETURNING</b> clause allows you to iterate over the rows accessed by the query.</p>
<p>By default, the return values upon execution of the different queries are:</p> <ul> <li><b>INSERT</b> - auto-incrementing primary key value of the newly-inserted row. When not using an auto-incrementing primary key, Postgres will return the new row's primary key, but SQLite and MySQL will not.</li> <li><b>UPDATE</b> - number of rows modified</li> <li><b>DELETE</b> - number of rows deleted</li>
</ul><p>When a returning clause is used the return value upon executing a query will be an iterable cursor object.</p>
<p>Postgresql allows, via the <b>RETURNING</b> clause, to return data from the rows inserted or modified by a query.</p>
<p>For example, let's say you have an <b>Update</b> that deactivates all user accounts whose registration has expired. After deactivating them, you want to send each user an email letting them know their account was deactivated. Rather than writing two queries, a <b>SELECT</b> and an <b>UPDATE</b>, you can do this in a single <b>UPDATE</b> query with a <b>RETURNING</b> clause:</p> 
<pre>query = (User
         .update(is_active=False)
         .where(User.registration_expired == True)
         .returning(User))
# Send an email to every user that was deactivated.
for deactivate_user in query.execute():
    send_deactivation_email(deactivated_user.email)
</pre>
<p>The <b>RETURNING</b> clause is also available on <b>Insert</b> and <b>Delete</b>. When used with <b>INSERT</b>, the newly-created rows will be returned. When used with <b>DELETE</b>, the deleted rows will be returned.</p>
<p>The only limitation of the <b>RETURNING</b> clause is that it can only consist of columns from tables listed in the query's <b>FROM</b> clause. To select all columns from a particular table, you can simply pass in the <b>Model</b> class.</p>
<p>As another example, let's add a user and set their creation-date to the server-generated current timestamp. We'll create and retrieve the new user's ID, Email and the creation timestamp in a single query:</p> 
<pre>query = (User
         .insert(email='foo@bar.com', created=fn.now())
         .returning(User))  # Shorthand for all columns on User.
# When using RETURNING, execute() returns a cursor.
cursor = query.execute()
# Get the user object we just inserted and log the data:
user = cursor[0]
logger.info('Created user %s (id=%s) at %s', user.email, user.id, user.created)
</pre>
<p>By default the cursor will return <b>Model</b> instances, but you can specify a different row type:</p> 
<pre>data = [{'name': 'charlie'}, {'name': 'huey'}, {'name': 'mickey'}]
query = (User
         .insert_many(data)
         .returning(User.id, User.username)
         .dicts())
for new_user in query.execute():
    print('Added user &quot;%s&quot;, id=%s' % (new_user['username'], new_user['id']))
</pre>
<p>Just as with <b>Select</b> queries, you can specify various result row types.</p> <h3>Common Table Expressions</h3>
<p>Peewee supports the inclusion of common table expressions (CTEs) in all types of queries. CTEs may be useful for:</p> <ul> <li>Factoring out a common subquery.</li> <li>Grouping or filtering by a column derived in the CTE's result set.</li> <li>Writing recursive queries.</li>
</ul><p>To declare a <b>Select</b> query for use as a CTE, use <b>cte()</b> method, which wraps the query in a <b>CTE</b> object. To indicate that a <b>CTE</b> should be included as part of a query, use the <b>Query.with_cte()</b> method, passing a list of CTE objects.</p> <h3>Simple Example</h3>
<p>For an example, let's say we have some data points that consist of a key and a floating-point value. Let's define our model and populate some test data:</p> 
<pre>class Sample(Model):
    key = TextField()
    value = FloatField()
data = (
    ('a', (1.25, 1.5, 1.75)),
    ('b', (2.1, 2.3, 2.5, 2.7, 2.9)),
    ('c', (3.5, 3.5)))
# Populate data.
for key, values in data:
    Sample.insert_many([(key, value) for value in values],
                       fields=[Sample.key, Sample.value]).execute()
</pre>
<p>Let's use a CTE to calculate, for each distinct key, which values were above-average for that key.</p> 
<pre># First we'll declare the query that will be used as a CTE. This query
# simply determines the average value for each key.
cte = (Sample
       .select(Sample.key, fn.AVG(Sample.value).alias('avg_value'))
       .group_by(Sample.key)
       .cte('key_avgs', columns=('key', 'avg_value')))
# Now we'll query the sample table, using our CTE to find rows whose value
# exceeds the average for the given key. We'll calculate how far above the
# average the given sample's value is, as well.
query = (Sample
         .select(Sample.key, Sample.value)
         .join(cte, on=(Sample.key == cte.c.key))
         .where(Sample.value &gt; cte.c.avg_value)
         .order_by(Sample.value)
         .with_cte(cte))
</pre>
<p>We can iterate over the samples returned by the query to see which samples had above-average values for their given group:</p> 
<pre>&gt;&gt;&gt; for sample in query:
...     print(sample.key, sample.value)
# 'a', 1.75
# 'b', 2.7
# 'b', 2.9
</pre>
<h3>Complex Example</h3>
<p>For a more complete example, let's consider the following query which uses multiple CTEs to find per-product sales totals in only the top sales regions. Our model looks like this:</p> 
<pre>class Order(Model):
    region = TextField()
    amount = FloatField()
    product = TextField()
    quantity = IntegerField()
</pre>
<p>Here is how the query might be written in SQL. This example can be found in the postgresql documentation &lt;https://www.postgresql.org/docs/current/static/queries-with.html&gt;.</p> 
<pre>WITH regional_sales AS (
    SELECT region, SUM(amount) AS total_sales
    FROM orders
    GROUP BY region
  ), top_regions AS (
    SELECT region
    FROM regional_sales
    WHERE total_sales &gt; (SELECT SUM(total_sales) / 10 FROM regional_sales)
  )
SELECT region,
       product,
       SUM(quantity) AS product_units,
       SUM(amount) AS product_sales
FROM orders
WHERE region IN (SELECT region FROM top_regions)
GROUP BY region, product;
</pre>
<p>With Peewee, we would write:</p> 
<pre>reg_sales = (Order
             .select(Order.region,
                     fn.SUM(Order.amount).alias('total_sales'))
             .group_by(Order.region)
             .cte('regional_sales'))
top_regions = (reg_sales
               .select(reg_sales.c.region)
               .where(reg_sales.c.total_sales &gt; (
                   reg_sales.select(fn.SUM(reg_sales.c.total_sales) / 10)))
               .cte('top_regions'))
query = (Order
         .select(Order.region,
                 Order.product,
                 fn.SUM(Order.quantity).alias('product_units'),
                 fn.SUM(Order.amount).alias('product_sales'))
         .where(Order.region.in_(top_regions.select(top_regions.c.region)))
         .group_by(Order.region, Order.product)
         .with_cte(reg_sales, top_regions))
</pre>
<h3>Recursive CTEs</h3>
<p>Peewee supports recursive CTEs. Recursive CTEs can be useful when, for example, you have a tree data-structure represented by a parent-link foreign key. Suppose, for example, that we have a hierarchy of categories for an online bookstore. We wish to generate a table showing all categories and their absolute depths, along with the path from the root to the category.</p>
<p>We'll assume the following model definition, in which each category has a foreign-key to its immediate parent category:</p> 
<pre>class Category(Model):
    name = TextField()
    parent = ForeignKeyField('self', backref='children', null=True)
</pre>
<p>To list all categories along with their depth and parents, we can use a recursive CTE:</p> 
<pre># Define the base case of our recursive CTE. This will be categories that
# have a null parent foreign-key.
Base = Category.alias()
level = Value(1).alias('level')
path = Base.name.alias('path')
base_case = (Base
             .select(Base.id, Base.name, Base.parent, level, path)
             .where(Base.parent.is_null())
             .cte('base', recursive=True))
# Define the recursive terms.
RTerm = Category.alias()
rlevel = (base_case.c.level + 1).alias('level')
rpath = base_case.c.path.concat('-&gt;').concat(RTerm.name).alias('path')
recursive = (RTerm
             .select(RTerm.id, RTerm.name, RTerm.parent, rlevel, rpath)
             .join(base_case, on=(RTerm.parent == base_case.c.id)))
# The recursive CTE is created by taking the base case and UNION ALL with
# the recursive term.
cte = base_case.union_all(recursive)
# We will now query from the CTE to get the categories, their levels,  and
# their paths.
query = (cte
         .select_from(cte.c.name, cte.c.level, cte.c.path)
         .order_by(cte.c.path))
# We can now iterate over a list of all categories and print their names,
# absolute levels, and path from root -&gt; category.
for category in query:
    print(category.name, category.level, category.path)
# Example output:
# root, 1, root
# p1, 2, root-&gt;p1
# c1-1, 3, root-&gt;p1-&gt;c1-1
# c1-2, 3, root-&gt;p1-&gt;c1-2
# p2, 2, root-&gt;p2
# c2-1, 3, root-&gt;p2-&gt;c2-1
</pre>
<h3>Data-Modifying CTE</h3>
<p>Peewee supports data-modifying CTE's.</p>
<p>Example of using a data-modifying CTE to move data from one table to an archive table, using a single query:</p> 
<pre>class Event(Model):
    name = CharField()
    timestamp = DateTimeField()
class Archive(Model):
    name = CharField()
    timestamp = DateTimeField()
# Move rows older than 24 hours from the Event table to the Archive.
cte = (Event
       .delete()
       .where(Event.timestamp &lt; (datetime.now() - timedelta(days=1)))
       .returning(Event)
       .cte('moved_rows'))
# Create a simple SELECT to get the resulting rows from the CTE.
src = Select((cte,), (cte.c.id, cte.c.name, cte.c.timestamp))
# Insert into the archive table whatever data was returned by the DELETE.
res = (Archive
       .insert_from(src, (Archive.id, Archive.name, Archive.timestamp))
       .with_cte(cte)
       .execute())
</pre>
<p>The above corresponds to, roughly, the following SQL:</p> 
<pre>WITH &quot;moved_rows&quot; AS (
    DELETE FROM &quot;event&quot; WHERE (&quot;timestamp&quot; &lt; XXXX-XX-XXTXX:XX:XX)
    RETURNING &quot;id&quot;, &quot;name&quot;, &quot;timestamp&quot;)
INSERT INTO &quot;archive&quot; (&quot;id&quot;, &quot;name&quot;, &quot;timestamp&quot;)
SELECT &quot;moved_rows&quot;.&quot;id&quot;, &quot;moved_rows&quot;.&quot;name&quot;, &quot;moved_rows&quot;.&quot;timestamp&quot;
FROM &quot;moved_rows&quot;;
</pre>
<p>For additional examples, refer to the tests in <b>models.py</b> and <b>sql.py</b>:</p> <ul> <li>&lt;https://github.com/coleifer/peewee/blob/master/tests/models.py&gt;</li> <li>&lt;https://github.com/coleifer/peewee/blob/master/tests/sql.py&gt;</li>
</ul><h3>Foreign Keys and Joins</h3>
<p>This section has been moved into its own document: Relationships and Joins.</p> <h3>Query operators</h3>
<p>The following types of comparisons are supported by peewee:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Comparison</td> <td>Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>==</b></td> <td>x equals y</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;</b></td> <td>x is less than y</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;=</b></td> <td>x is less than or equal to y</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&gt;</b></td> <td>x is greater than y</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&gt;=</b></td> <td>x is greater than or equal to y</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>!=</b></td> <td>x is not equal to y</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&lt;&lt;</b></td> <td>x IN y, where y is a list or query</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&gt;&gt;</b></td> <td>x IS y, where y is None/NULL</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>%</b></td> <td>x LIKE y where y may contain wildcards</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>**</b></td> <td>x ILIKE y where y may contain wildcards</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>^</b></td> <td>x XOR y</td> </tr> <tr> <td style="border-right-style: solid;"><b>~</b></td> <td>Unary negation (e.g., NOT x)</td> </tr>
</table>
<p>Because I ran out of operators to override, there are some additional query operations available as methods:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Method</td> <td>Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.in_(value)</b></td> <td>IN lookup (identical to <b>&lt;&lt;</b>).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.not_in(value)</b></td> <td>NOT IN lookup.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.is_null(is_null)</b></td> <td>IS NULL or IS NOT NULL. Accepts boolean param.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.contains(substr)</b></td> <td>Wild-card search for substring.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.startswith(prefix)</b></td> <td>Search for values beginning with <b>prefix</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.endswith(suffix)</b></td> <td>Search for values ending with <b>suffix</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.between(low, high)</b></td> <td>Search where <b>low &lt;= value &lt;= high</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.regexp(exp)</b></td> <td>Regular expression match (case-sensitive).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.iregexp(exp)</b></td> <td>Regular expression match (case-insensitive).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.bin_and(value)</b></td> <td>Binary AND.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.bin_or(value)</b></td> <td>Binary OR.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.concat(other)</b></td> <td>Concatenate two strings or objects using <b>||</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.distinct()</b></td> <td>Mark column for DISTINCT selection.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>.collate(collation)</b></td> <td>Specify column with the given collation.</td> </tr> <tr> <td style="border-right-style: solid;"><b>.cast(type)</b></td> <td>Cast the value of the column to the given type.</td> </tr>
</table>
<p>To combine clauses using logical operators, use:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Operator</td> <td style="border-right-style: solid;">Meaning</td> <td>Example</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>&amp;</b></td> <td style="border-right-style: solid;">AND</td> <td><b>(User.is_active == True) &amp; (User.is_admin == True)</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>|</b> (pipe)</td> <td style="border-right-style: solid;">OR</td> <td><b>(User.is_admin) | (User.is_superuser)</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>~</b></td> <td style="border-right-style: solid;">NOT (unary negation)</td> <td><b>~(User.username.contains('admin'))</b></td> </tr>
</table>
<p>Here is how you might use some of these query operators:</p> 
<pre># Find the user whose username is &quot;charlie&quot;.
User.select().where(User.username == 'charlie')
# Find the users whose username is in [charlie, huey, mickey]
User.select().where(User.username.in_(['charlie', 'huey', 'mickey']))
# Find users whose salary is between 50k and 60k (inclusive).
Employee.select().where(Employee.salary.between(50000, 60000))
Employee.select().where(Employee.name.startswith('C'))
Blog.select().where(Blog.title.contains(search_string))
</pre>
<p>Here is how you might combine expressions. Comparisons can be arbitrarily complex.</p>
<p><b>Note:</b></p> <p>Note that the actual comparisons are wrapped in parentheses. Python's operator precedence necessitates that comparisons be wrapped in parentheses.</p>
<pre># Find any users who are active administrations.
User.select().where(
  (User.is_admin == True) &amp;
  (User.is_active == True))
# Find any users who are either administrators or super-users.
User.select().where(
  (User.is_admin == True) |
  (User.is_superuser == True))
# Alternatively, use the boolean values directly. Here we query users who
# are admins and NOT superusers.
User.select().where(User.is_admin &amp; ~User.is_superuser)
# Find any Tweets by users who are not admins (NOT IN).
admins = User.select().where(User.is_admin == True)
non_admin_tweets = Tweet.select().where(Tweet.user.not_in(admins))
# Find any users who are not my friends (strangers).
friends = User.select().where(User.username.in_(['charlie', 'huey', 'mickey']))
strangers = User.select().where(User.id.not_in(friends))
</pre>
<p><b>Warning:</b></p> <p>Although you may be tempted to use python's <b>in</b>, <b>and</b>, <b>or</b>, <b>is</b>, and <b>not</b> operators in your query expressions, these <b>will not work.</b> The return value of an <b>in</b> expression is always coerced to a boolean value. Similarly, <b>and</b>, <b>or</b> and <b>not</b> all treat their arguments as boolean values and cannot be overloaded.</p><p>So just remember:</p> <ul> <li>Use <b>.in_()</b> and <b>.not_in()</b> instead of <b>in</b> and <b>not in</b></li> <li>Use <b>&amp;</b> instead of <b>and</b></li> <li>Use <b>|</b> instead of <b>or</b></li> <li>Use <b>~</b> instead of <b>not</b></li> <li>Use <b>.is_null()</b> instead of <b>is None</b> or <b>== None</b>.</li> <li>Use <b>==</b> and <b>!=</b> for comparing against <b>True</b> and <b>False</b>, or you may use the implicit value of the expression.</li> <li><b>Don't forget to wrap your comparisons in parentheses when using logical operators.</b></li>
</ul>
<p>For more examples, see the Expressions section.</p>
<p><b>Note:</b></p> <p><b>LIKE and ILIKE with SQLite</b></p><p>Because SQLite's <b>LIKE</b> operation is case-insensitive by default, peewee will use the SQLite <b>GLOB</b> operation for case-sensitive searches. The glob operation uses asterisks for wildcards as opposed to the usual percent-sign. If you are using SQLite and want case-sensitive partial string matching, remember to use asterisks for the wildcard.</p>
<h3>Three valued logic</h3>
<p>Because of the way SQL handles <b>NULL</b>, there are some special operations available for expressing:</p> <ul> <li><b>IS NULL</b></li> <li><b>IS NOT NULL</b></li> <li><b>IN</b></li> <li><b>NOT IN</b></li>
</ul><p>While it would be possible to use the <b>IS NULL</b> and <b>IN</b> operators with the negation operator (<b>~</b>), sometimes to get the correct semantics you will need to explicitly use <b>IS NOT NULL</b> and <b>NOT IN</b>.</p>
<p>The simplest way to use <b>IS NULL</b> and <b>IN</b> is to use the operator overloads:</p> 
<pre># Get all User objects whose last login is NULL.
User.select().where(User.last_login &gt;&gt; None)
# Get users whose username is in the given list.
usernames = ['charlie', 'huey', 'mickey']
User.select().where(User.username &lt;&lt; usernames)
</pre>
<p>If you don't like operator overloads, you can call the Field methods instead:</p> 
<pre># Get all User objects whose last login is NULL.
User.select().where(User.last_login.is_null(True))
# Get users whose username is in the given list.
usernames = ['charlie', 'huey', 'mickey']
User.select().where(User.username.in_(usernames))
</pre>
<p>To negate the above queries, you can use unary negation, but for the correct semantics you may need to use the special <b>IS NOT</b> and <b>NOT IN</b> operators:</p> 
<pre># Get all User objects whose last login is *NOT* NULL.
User.select().where(User.last_login.is_null(False))
# Using unary negation instead.
User.select().where(~(User.last_login &gt;&gt; None))
# Get users whose username is *NOT* in the given list.
usernames = ['charlie', 'huey', 'mickey']
User.select().where(User.username.not_in(usernames))
# Using unary negation instead.
usernames = ['charlie', 'huey', 'mickey']
User.select().where(~(User.username &lt;&lt; usernames))
</pre>
<h3>Adding user-defined operators</h3>
<p>Because I ran out of python operators to overload, there are some missing operators in peewee, for instance <b>modulo</b>. If you find that you need to support an operator that is not in the table above, it is very easy to add your own.</p>
<p>Here is how you might add support for <b>modulo</b> in SQLite:</p> 
<pre>from peewee import *
from peewee import Expression  # The building block for expressions.
def mod(lhs, rhs):
    # Note: this works with Sqlite, but some drivers may use string-
    # formatting before sending the query to the database, so you may
    # need to use '%%' instead here.
    return Expression(lhs, '%', rhs)
</pre>
<p>Now you can use these custom operators to build richer queries:</p> 
<pre># Users with even ids.
User.select().where(mod(User.id, 2) == 0)
</pre>
<p>For more examples check out the source to the <b>playhouse.postgresql_ext</b> module, as it contains numerous operators specific to postgresql's hstore.</p> <h3>Expressions</h3>
<p>Peewee is designed to provide a simple, expressive, and pythonic way of constructing SQL queries. This section will provide a quick overview of some common types of expressions.</p>
<p>There are two primary types of objects that can be composed to create expressions:</p> <ul> <li><b>Field</b> instances</li> <li>SQL aggregations and functions using <b>fn</b></li>
</ul><p>We will assume a simple &quot;User&quot; model with fields for username and other things. It looks like this:</p> 
<pre>class User(Model):
    username = CharField()
    is_admin = BooleanField()
    is_active = BooleanField()
    last_login = DateTimeField()
    login_count = IntegerField()
    failed_logins = IntegerField()
</pre>
<p>Comparisons use the Query operators:</p> 
<pre># username is equal to 'charlie'
User.username == 'charlie'
# user has logged in less than 5 times
User.login_count &lt; 5
</pre>
<p>Comparisons can be combined using <b>bitwise</b> <i>and</i> and <i>or</i>. Operator precedence is controlled by python and comparisons can be nested to an arbitrary depth:</p> 
<pre># User is both and admin and has logged in today
(User.is_admin == True) &amp; (User.last_login &gt;= today)
# User's username is either charlie or charles
(User.username == 'charlie') | (User.username == 'charles')
# User is active and not a superuser.
(User.is_active &amp; ~User.is_superuser)
</pre>
<p>Comparisons can be used with functions as well:</p> 
<pre># user's username starts with a 'g' or a 'G':
fn.Lower(fn.Substr(User.username, 1, 1)) == 'g'
</pre>
<p>We can do some fairly interesting things, as expressions can be compared against other expressions. Expressions also support arithmetic operations:</p> 
<pre># users who entered the incorrect more than half the time and have logged
# in at least 10 times
(User.failed_logins &gt; (User.login_count * .5)) &amp; (User.login_count &gt; 10)
</pre>
<p>Expressions allow us to do <i>atomic updates</i>:</p> 
<pre># when a user logs in we want to increment their login count:
User.update(login_count=User.login_count + 1).where(User.id == user_id)
</pre>
<p>Expressions can be used in all parts of a query, so experiment!</p> <h3>Row values</h3>
<p>Many databases support row values &lt;https://www.sqlite.org/rowvalue.html&gt;, which are similar to Python <i>tuple</i> objects. In Peewee, it is possible to use row-values in expressions via <b>Tuple</b>. For example,</p> 
<pre># If for some reason your schema stores dates in separate columns (&quot;year&quot;,
# &quot;month&quot; and &quot;day&quot;), you can use row-values to find all rows that happened
# in a given month:
Tuple(Event.year, Event.month) == (2019, 1)
</pre>
<p>The more common use for row-values is to compare against multiple columns from a subquery in a single expression. There are other ways to express these types of queries, but row-values may offer a concise and readable approach.</p>
<p>For example, assume we have a table &quot;EventLog&quot; which contains an event type, an event source, and some metadata. We also have an &quot;IncidentLog&quot;, which has incident type, incident source, and metadata columns. We can use row-values to correlate incidents with certain events:</p> 
<pre>class EventLog(Model):
    event_type = TextField()
    source = TextField()
    data = TextField()
    timestamp = TimestampField()
class IncidentLog(Model):
    incident_type = TextField()
    source = TextField()
    traceback = TextField()
    timestamp = TimestampField()
# Get a list of all the incident types and sources that have occurred today.
incidents = (IncidentLog
             .select(IncidentLog.incident_type, IncidentLog.source)
             .where(IncidentLog.timestamp &gt;= datetime.date.today()))
# Find all events that correlate with the type and source of the
# incidents that occurred today.
events = (EventLog
          .select()
          .where(Tuple(EventLog.event_type, EventLog.source).in_(incidents))
          .order_by(EventLog.timestamp))
</pre>
<p>Other ways to express this type of query would be to use a join or to join on a subquery. The above example is there just to give you and idea how <b>Tuple</b> might be used.</p>
<p>You can also use row-values to update multiple columns in a table, when the new data is derived from a subquery. For an example, see here &lt;https://www.sqlite.org/rowvalue.html#update_multiple_columns_of_a_table_based_on_a_query&gt;.</p> <h3>SQL Functions</h3>
<p>SQL functions, like <b>COUNT()</b> or <b>SUM()</b>, can be expressed using the <b>fn()</b> helper:</p> 
<pre># Get all users and the number of tweets they've authored. Sort the
# results from most tweets -&gt; fewest tweets.
query = (User
         .select(User, fn.COUNT(Tweet.id).alias('tweet_count'))
         .join(Tweet, JOIN.LEFT_OUTER)
         .group_by(User)
         .order_by(fn.COUNT(Tweet.id).desc()))
for user in query:
    print('%s -- %s tweets' % (user.username, user.tweet_count))
</pre>
<p>The <b>fn</b> helper exposes any SQL function as if it were a method. The parameters can be fields, values, subqueries, or even nested functions.</p> <h3>Nesting function calls</h3>
<p>Suppose you need to want to get a list of all users whose username begins with <i>a</i>. There are a couple ways to do this, but one method might be to use some SQL functions like <i>LOWER</i> and <i>SUBSTR</i>. To use arbitrary SQL functions, use the special <b>fn()</b> object to construct queries:</p> 
<pre># Select the user's id, username and the first letter of their username, lower-cased
first_letter = fn.LOWER(fn.SUBSTR(User.username, 1, 1))
query = User.select(User, first_letter.alias('first_letter'))
# Alternatively we could select only users whose username begins with 'a'
a_users = User.select().where(first_letter == 'a')
&gt;&gt;&gt; for user in a_users:
...    print(user.username)
</pre>
<h3>SQL Helper</h3>
<p>There are times when you may want to simply pass in some arbitrary sql. You can do this using the special <b>SQL</b> class. One use-case is when referencing an alias:</p> 
<pre># We'll query the user table and annotate it with a count of tweets for
# the given user
query = (User
         .select(User, fn.Count(Tweet.id).alias('ct'))
         .join(Tweet)
         .group_by(User))
# Now we will order by the count, which was aliased to &quot;ct&quot;
query = query.order_by(SQL('ct'))
# You could, of course, also write this as:
query = query.order_by(fn.COUNT(Tweet.id))
</pre>
<p>There are two ways to execute hand-crafted SQL statements with peewee:</p> <dl> 
<dt>1.</dt> 
<dd><b>Database.execute_sql()</b> for executing any type of query</dd> 
<dt>2.</dt> 
<dd><b>RawQuery</b> for executing <b>SELECT</b> queries and returning model instances.</dd>
</dl><h3>Security and SQL Injection</h3>
<p>By default peewee will parameterize queries, so any parameters passed in by the user will be escaped. The only exception to this rule is if you are writing a raw SQL query or are passing in a <b>SQL</b> object which may contain untrusted data. To mitigate this, ensure that any user-defined data is passed in as a query parameter and not part of the actual SQL query:</p> 
<pre># Bad! DO NOT DO THIS!
query = MyModel.raw('SELECT * FROM my_table WHERE data = %s' % (user_data,))
# Good. `user_data` will be treated as a parameter to the query.
query = MyModel.raw('SELECT * FROM my_table WHERE data = %s', user_data)
# Bad! DO NOT DO THIS!
query = MyModel.select().where(SQL('Some SQL expression %s' % user_data))
# Good. `user_data` will be treated as a parameter.
query = MyModel.select().where(SQL('Some SQL expression %s', user_data))
</pre>
<p><b>Note:</b></p> <p>MySQL and Postgresql use <b>'%s'</b> to denote parameters. SQLite, on the other hand, uses <b>'?'</b>. Be sure to use the character appropriate to your database. You can also find this parameter by checking <b>Database.param</b>.</p><h3>Relationships and Joins</h3>
<p>In this document we'll cover how Peewee handles relationships between models.</p> <h3>Model definitions</h3>
<p>We'll use the following model definitions for our examples:</p> 
<pre>import datetime
from peewee import *
db = SqliteDatabase(':memory:')
class BaseModel(Model):
    class Meta:
        database = db
class User(BaseModel):
    username = TextField()
class Tweet(BaseModel):
    content = TextField()
    timestamp = DateTimeField(default=datetime.datetime.now)
    user = ForeignKeyField(User, backref='tweets')
class Favorite(BaseModel):
    user = ForeignKeyField(User, backref='favorites')
    tweet = ForeignKeyField(Tweet, backref='favorites')
</pre>
<p>Peewee uses <b>ForeignKeyField</b> to define foreign-key relationships between models. Every foreign-key field has an implied back-reference, which is exposed as a pre-filtered <b>Select</b> query using the provided <b>backref</b> attribute.</p> <h3>Creating test data</h3>
<p>To follow along with the examples, let's populate this database with some test data:</p> 
<pre>def populate_test_data():
    db.create_tables([User, Tweet, Favorite])
    data = (
        ('huey', ('meow', 'hiss', 'purr')),
        ('mickey', ('woof', 'whine')),
        ('zaizee', ()))
    for username, tweets in data:
        user = User.create(username=username)
        for tweet in tweets:
            Tweet.create(user=user, content=tweet)
    # Populate a few favorites for our users, such that:
    favorite_data = (
        ('huey', ['whine']),
        ('mickey', ['purr']),
        ('zaizee', ['meow', 'purr']))
    for username, favorites in favorite_data:
        user = User.get(User.username == username)
        for content in favorites:
            tweet = Tweet.get(Tweet.content == content)
            Favorite.create(user=user, tweet=tweet)
</pre>
<p>This gives us the following:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">User</td> <td style="border-right-style: solid;">Tweet</td> <td>Favorited by</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">huey</td> <td style="border-right-style: solid;">meow</td> <td>zaizee</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">huey</td> <td style="border-right-style: solid;">hiss</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">huey</td> <td style="border-right-style: solid;">purr</td> <td>mickey, zaizee</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">mickey</td> <td style="border-right-style: solid;">woof</td> <td></td> </tr> <tr> <td style="border-right-style: solid;">mickey</td> <td style="border-right-style: solid;">whine</td> <td>huey</td> </tr>
</table>
<p><b>Attention:</b></p> <p>In the following examples we will be executing a number of queries. If you are unsure how many queries are being executed, you can add the following code, which will log all queries to the console:</p> 
<pre>import logging
logger = logging.getLogger('peewee')
logger.addHandler(logging.StreamHandler())
logger.setLevel(logging.DEBUG)
</pre>
<p><b>Note:</b></p> <p>In SQLite, foreign keys are not enabled by default. Most things, including the Peewee foreign-key API, will work fine, but ON DELETE behaviour will be ignored, even if you explicitly specify <b>on_delete</b> in your <b>ForeignKeyField</b>. In conjunction with the default <b>AutoField</b> behaviour (where deleted record IDs can be reused), this can lead to subtle bugs. To avoid problems, I recommend that you enable foreign-key constraints when using SQLite, by setting <b>pragmas={'foreign_keys': 1}</b> when you instantiate <b>SqliteDatabase</b>.</p> 
<pre># Ensure foreign-key constraints are enforced.
db = SqliteDatabase('my_app.db', pragmas={'foreign_keys': 1})
</pre>
<h3>Performing simple joins</h3>
<p>As an exercise in learning how to perform joins with Peewee, let's write a query to print out all the tweets by &quot;huey&quot;. To do this we'll select from the <b>Tweet</b> model and join on the <b>User</b> model, so we can then filter on the <b>User.username</b> field:</p> 
<pre>&gt;&gt;&gt; query = Tweet.select().join(User).where(User.username == 'huey')
&gt;&gt;&gt; for tweet in query:
...     print(tweet.content)
...
meow
hiss
purr
</pre>
<p><b>Note:</b></p> <p>We did not have to explicitly specify the join predicate (the &quot;ON&quot; clause), because Peewee inferred from the models that when we joined from Tweet to User, we were joining on the <b>Tweet.user</b> foreign-key.</p><p>The following code is equivalent, but more explicit:</p> 
<pre>query = (Tweet
         .select()
         .join(User, on=(Tweet.user == User.id))
         .where(User.username == 'huey'))
</pre>
<p>If we already had a reference to the <b>User</b> object for &quot;huey&quot;, we could use the <b>User.tweets</b> back-reference to list all of huey's tweets:</p> 
<pre>&gt;&gt;&gt; huey = User.get(User.username == 'huey')
&gt;&gt;&gt; for tweet in huey.tweets:
...     print(tweet.content)
...
meow
hiss
purr
</pre>
<p>Taking a closer look at <b>huey.tweets</b>, we can see that it is just a simple pre-filtered <b>SELECT</b> query:</p> 
<pre>&gt;&gt;&gt; huey.tweets
&lt;peewee.ModelSelect at 0x7f0483931fd0&gt;
&gt;&gt;&gt; huey.tweets.sql()
('SELECT &quot;t1&quot;.&quot;id&quot;, &quot;t1&quot;.&quot;content&quot;, &quot;t1&quot;.&quot;timestamp&quot;, &quot;t1&quot;.&quot;user_id&quot;
  FROM &quot;tweet&quot; AS &quot;t1&quot; WHERE (&quot;t1&quot;.&quot;user_id&quot; = ?)', [1])
</pre>
<h3>Joining multiple tables</h3>
<p>Let's take another look at joins by querying the list of users and getting the count of how many tweet's they've authored that were favorited. This will require us to join twice: from user to tweet, and from tweet to favorite. We'll add the additional requirement that users should be included who have not created any tweets, as well as users whose tweets have not been favorited. The query, expressed in SQL, would be:</p> 
<pre>SELECT user.username, COUNT(favorite.id)
FROM user
LEFT OUTER JOIN tweet ON tweet.user_id = user.id
LEFT OUTER JOIN favorite ON favorite.tweet_id = tweet.id
GROUP BY user.username
</pre>
<p><b>Note:</b></p> <p>In the above query both joins are LEFT OUTER, since a user may not have any tweets or, if they have tweets, none of them may have been favorited.</p><p>Peewee has a concept of a <i>join context</i>, meaning that whenever we call the <b>join()</b> method, we are implicitly joining on the previously-joined model (or if this is the first call, the model we are selecting from). Since we are joining straight through, from user to tweet, then from tweet to favorite, we can simply write:</p> 
<pre>query = (User
         .select(User.username, fn.COUNT(Favorite.id).alias('count'))
         .join(Tweet, JOIN.LEFT_OUTER)  # Joins user -&gt; tweet.
         .join(Favorite, JOIN.LEFT_OUTER)  # Joins tweet -&gt; favorite.
         .group_by(User.username))
</pre>
<p>Iterating over the results:</p> 
<pre>&gt;&gt;&gt; for user in query:
...     print(user.username, user.count)
...
huey 3
mickey 1
zaizee 0
</pre>
<p>For a more complicated example involving multiple joins and switching join contexts, let's find all the tweets by Huey and the number of times they've been favorited. To do this we'll need to perform two joins and we'll also use an aggregate function to calculate the favorite count.</p>
<p>Here is how we would write this query in SQL:</p> 
<pre>SELECT tweet.content, COUNT(favorite.id)
FROM tweet
INNER JOIN user ON tweet.user_id = user.id
LEFT OUTER JOIN favorite ON favorite.tweet_id = tweet.id
WHERE user.username = 'huey'
GROUP BY tweet.content;
</pre>
<p><b>Note:</b></p> <p>We use a LEFT OUTER join from tweet to favorite since a tweet may not have any favorites, yet we still wish to display it's content (along with a count of zero) in the result set.</p><p>With Peewee, the resulting Python code looks very similar to what we would write in SQL:</p> 
<pre>query = (Tweet
         .select(Tweet.content, fn.COUNT(Favorite.id).alias('count'))
         .join(User)  # Join from tweet -&gt; user.
         .switch(Tweet)  # Move &quot;join context&quot; back to tweet.
         .join(Favorite, JOIN.LEFT_OUTER)  # Join from tweet -&gt; favorite.
         .where(User.username == 'huey')
         .group_by(Tweet.content))
</pre>
<p>Note the call to <b>switch()</b> - that instructs Peewee to set the <i>join context</i> back to <b>Tweet</b>. If we had omitted the explicit call to switch, Peewee would have used <b>User</b> (the last model we joined) as the join context and constructed the join from User to Favorite using the <b>Favorite.user</b> foreign-key, which would have given us incorrect results.</p>
<p>If we wanted to omit the join-context switching we could instead use the <b>join_from()</b> method. The following query is equivalent to the previous one:</p> 
<pre>query = (Tweet
         .select(Tweet.content, fn.COUNT(Favorite.id).alias('count'))
         .join_from(Tweet, User)  # Join tweet -&gt; user.
         .join_from(Tweet, Favorite, JOIN.LEFT_OUTER)  # Join tweet -&gt; favorite.
         .where(User.username == 'huey')
         .group_by(Tweet.content))
</pre>
<p>We can iterate over the results of the above query to print the tweet's content and the favorite count:</p> 
<pre>&gt;&gt;&gt; for tweet in query:
...     print('%s favorited %d times' % (tweet.content, tweet.count))
...
meow favorited 1 times
hiss favorited 0 times
purr favorited 2 times
</pre>
<h3>Selecting from multiple sources</h3>
<p>If we wished to list all the tweets in the database, along with the username of their author, you might try writing this:</p> 
<pre>&gt;&gt;&gt; for tweet in Tweet.select():
...     print(tweet.user.username, '-&gt;', tweet.content)
...
huey -&gt; meow
huey -&gt; hiss
huey -&gt; purr
mickey -&gt; woof
mickey -&gt; whine
</pre>
<p>There is a big problem with the above loop: it executes an additional query for every tweet to look up the <b>tweet.user</b> foreign-key. For our small table the performance penalty isn't obvious, but we would find the delays grew as the number of rows increased.</p>
<p>If you're familiar with SQL, you might remember that it's possible to SELECT from multiple tables, allowing us to get the tweet content <i>and</i> the username in a single query:</p> 
<pre>SELECT tweet.content, user.username
FROM tweet
INNER JOIN user ON tweet.user_id = user.id;
</pre>
<p>Peewee makes this quite easy. In fact, we only need to modify our query a little bit. We tell Peewee we wish to select <b>Tweet.content</b> as well as the <b>User.username</b> field, then we include a join from tweet to user. To make it a bit more obvious that it's doing the correct thing, we can ask Peewee to return the rows as dictionaries.</p> 
<pre>&gt;&gt;&gt; for row in Tweet.select(Tweet.content, User.username).join(User).dicts():
...     print(row)
...
{'content': 'meow', 'username': 'huey'}
{'content': 'hiss', 'username': 'huey'}
{'content': 'purr', 'username': 'huey'}
{'content': 'woof', 'username': 'mickey'}
{'content': 'whine', 'username': 'mickey'}
</pre>
<p>Now we'll leave off the call to &quot;.dicts()&quot; and return the rows as <b>Tweet</b> objects. Notice that Peewee assigns the <b>username</b> value to <b>tweet.user.username</b> -- NOT <b>tweet.username</b>! Because there is a foreign-key from tweet to user, and we have selected fields from both models, Peewee will reconstruct the model-graph for us:</p> 
<pre>&gt;&gt;&gt; for tweet in Tweet.select(Tweet.content, User.username).join(User):
...     print(tweet.user.username, '-&gt;', tweet.content)
...
huey -&gt; meow
huey -&gt; hiss
huey -&gt; purr
mickey -&gt; woof
mickey -&gt; whine
</pre>
<p>If we wish to, we can control where Peewee puts the joined <b>User</b> instance in the above query, by specifying an <b>attr</b> in the <b>join()</b> method:</p> 
<pre>&gt;&gt;&gt; query = Tweet.select(Tweet.content, User.username).join(User, attr='author')
&gt;&gt;&gt; for tweet in query:
...     print(tweet.author.username, '-&gt;', tweet.content)
...
huey -&gt; meow
huey -&gt; hiss
huey -&gt; purr
mickey -&gt; woof
mickey -&gt; whine
</pre>
<p>Conversely, if we simply wish <i>all</i> attributes we select to be attributes of the <b>Tweet</b> instance, we can add a call to <b>objects()</b> at the end of our query (similar to how we called <b>dicts()</b>):</p> 
<pre>&gt;&gt;&gt; for tweet in query.objects():
...     print(tweet.username, '-&gt;', tweet.content)
...
huey -&gt; meow
(etc)
</pre>
<h3>More complex example</h3>
<p>As a more complex example, in this query, we will write a single query that selects all the favorites, along with the user who created the favorite, the tweet that was favorited, and that tweet's author.</p>
<p>In SQL we would write:</p> 
<pre>SELECT owner.username, tweet.content, author.username AS author
FROM favorite
INNER JOIN user AS owner ON (favorite.user_id = owner.id)
INNER JOIN tweet ON (favorite.tweet_id = tweet.id)
INNER JOIN user AS author ON (tweet.user_id = author.id);
</pre>
<p>Note that we are selecting from the user table twice - once in the context of the user who created the favorite, and again as the author of the tweet.</p>
<p>With Peewee, we use <b>Model.alias()</b> to alias a model class so it can be referenced twice in a single query:</p> 
<pre>Owner = User.alias()
query = (Favorite
         .select(Favorite, Tweet.content, User.username, Owner.username)
         .join(Owner)  # Join favorite -&gt; user (owner of favorite).
         .switch(Favorite)
         .join(Tweet)  # Join favorite -&gt; tweet
         .join(User))   # Join tweet -&gt; user
</pre>
<p>We can iterate over the results and access the joined values in the following way. Note how Peewee has resolved the fields from the various models we selected and reconstructed the model graph:</p> 
<pre>&gt;&gt;&gt; for fav in query:
...     print(fav.user.username, 'liked', fav.tweet.content, 'by', fav.tweet.user.username)
...
huey liked whine by mickey
mickey liked purr by huey
zaizee liked meow by huey
zaizee liked purr by huey
</pre>
<h3>Subqueries</h3>
<p>Peewee allows you to join on any table-like object, including subqueries or common table expressions (CTEs). To demonstrate joining on a subquery, let's query for all users and their latest tweet.</p>
<p>Here is the SQL:</p> 
<pre>SELECT tweet.*, user.*
FROM tweet
INNER JOIN (
    SELECT latest.user_id, MAX(latest.timestamp) AS max_ts
    FROM tweet AS latest
    GROUP BY latest.user_id) AS latest_query
ON ((tweet.user_id = latest_query.user_id) AND (tweet.timestamp = latest_query.max_ts))
INNER JOIN user ON (tweet.user_id = user.id)
</pre>
<p>We'll do this by creating a subquery which selects each user and the timestamp of their latest tweet. Then we can query the tweets table in the outer query and join on the user and timestamp combination from the subquery.</p> 
<pre># Define our subquery first. We'll use an alias of the Tweet model, since
# we will be querying from the Tweet model directly in the outer query.
Latest = Tweet.alias()
latest_query = (Latest
                .select(Latest.user, fn.MAX(Latest.timestamp).alias('max_ts'))
                .group_by(Latest.user)
                .alias('latest_query'))
# Our join predicate will ensure that we match tweets based on their
# timestamp *and* user_id.
predicate = ((Tweet.user == latest_query.c.user_id) &amp;
             (Tweet.timestamp == latest_query.c.max_ts))
# We put it all together, querying from tweet and joining on the subquery
# using the above predicate.
query = (Tweet
         .select(Tweet, User)  # Select all columns from tweet and user.
         .join(latest_query, on=predicate)  # Join tweet -&gt; subquery.
         .join_from(Tweet, User))  # Join from tweet -&gt; user.
</pre>
<p>Iterating over the query, we can see each user and their latest tweet.</p> 
<pre>&gt;&gt;&gt; for tweet in query:
...     print(tweet.user.username, '-&gt;', tweet.content)
...
huey -&gt; purr
mickey -&gt; whine
</pre>
<p>There are a couple things you may not have seen before in the code we used to create the query in this section:</p> <ul> <li>We used <b>join_from()</b> to explicitly specify the join context. We wrote <b>.join_from(Tweet, User)</b>, which is equivalent to <b>.switch(Tweet).join(User)</b>.</li> <li>We referenced columns in the subquery using the magic <b>.c</b> attribute, for example <b>latest_query.c.max_ts</b>. The <b>.c</b> attribute is used to dynamically create column references.</li> <li>Instead of passing individual fields to <b>Tweet.select()</b>, we passed the <b>Tweet</b> and <b>User</b> models. This is shorthand for selecting all fields on the given model.</li>
</ul><h3>Common-table Expressions</h3>
<p>In the previous section we joined on a subquery, but we could just as easily have used a common-table expression (CTE). We will repeat the same query as before, listing users and their latest tweets, but this time we will do it using a CTE.</p>
<p>Here is the SQL:</p> 
<pre>WITH latest AS (
    SELECT user_id, MAX(timestamp) AS max_ts
    FROM tweet
    GROUP BY user_id)
SELECT tweet.*, user.*
FROM tweet
INNER JOIN latest
    ON ((latest.user_id = tweet.user_id) AND (latest.max_ts = tweet.timestamp))
INNER JOIN user
    ON (tweet.user_id = user.id)
</pre>
<p>This example looks very similar to the previous example with the subquery:</p> 
<pre># Define our CTE first. We'll use an alias of the Tweet model, since
# we will be querying from the Tweet model directly in the main query.
Latest = Tweet.alias()
cte = (Latest
       .select(Latest.user, fn.MAX(Latest.timestamp).alias('max_ts'))
       .group_by(Latest.user)
       .cte('latest'))
# Our join predicate will ensure that we match tweets based on their
# timestamp *and* user_id.
predicate = ((Tweet.user == cte.c.user_id) &amp;
             (Tweet.timestamp == cte.c.max_ts))
# We put it all together, querying from tweet and joining on the CTE
# using the above predicate.
query = (Tweet
         .select(Tweet, User)  # Select all columns from tweet and user.
         .join(cte, on=predicate)  # Join tweet -&gt; CTE.
         .join_from(Tweet, User)  # Join from tweet -&gt; user.
         .with_cte(cte))
</pre>
<p>We can iterate over the result-set, which consists of the latest tweets for each user:</p> 
<pre>&gt;&gt;&gt; for tweet in query:
...     print(tweet.user.username, '-&gt;', tweet.content)
...
huey -&gt; purr
mickey -&gt; whine
</pre>
<p><b>Note:</b></p> <p>For more information about using CTEs, including information on writing recursive CTEs, see the Common Table Expressions section of the &quot;Querying&quot; document.</p><h3>Multiple foreign-keys to the same Model</h3>
<p>When there are multiple foreign keys to the same model, it is good practice to explicitly specify which field you are joining on.</p>
<p>Referring back to the example app's models, consider the <i>Relationship</i> model, which is used to denote when one user follows another. Here is the model definition:</p> 
<pre>class Relationship(BaseModel):
    from_user = ForeignKeyField(User, backref='relationships')
    to_user = ForeignKeyField(User, backref='related_to')
    class Meta:
        indexes = (
            # Specify a unique multi-column index on from/to-user.
            (('from_user', 'to_user'), True),
        )
</pre>
<p>Since there are two foreign keys to <i>User</i>, we should always specify which field we are using in a join.</p>
<p>For example, to determine which users I am following, I would write:</p> 
<pre>(User
 .select()
 .join(Relationship, on=Relationship.to_user)
 .where(Relationship.from_user == charlie))
</pre>
<p>On the other hand, if I wanted to determine which users are following me, I would instead join on the <i>from_user</i> column and filter on the relationship's <i>to_user</i>:</p> 
<pre>(User
 .select()
 .join(Relationship, on=Relationship.from_user)
 .where(Relationship.to_user == charlie))
</pre>
<h3>Joining on arbitrary fields</h3>
<p>If a foreign key does not exist between two tables you can still perform a join, but you must manually specify the join predicate.</p>
<p>In the following example, there is no explicit foreign-key between <i>User</i> and <i>ActivityLog</i>, but there is an implied relationship between the <i>ActivityLog.object_id</i> field and <i>User.id</i>. Rather than joining on a specific <b>Field</b>, we will join using an <b>Expression</b>.</p> 
<pre>user_log = (User
            .select(User, ActivityLog)
            .join(ActivityLog, on=(User.id == ActivityLog.object_id), attr='log')
            .where(
                (ActivityLog.activity_type == 'user_activity') &amp;
                (User.username == 'charlie')))
for user in user_log:
    print(user.username, user.log.description)
#### Print something like ####
charlie logged in
charlie posted a tweet
charlie retweeted
charlie posted a tweet
charlie logged out
</pre>
<p><b>Note:</b></p> <p>Recall that we can control the attribute Peewee will assign the joined instance to by specifying the <b>attr</b> parameter in the <b>join()</b> method. In the previous example, we used the following <i>join</i>:</p> 
<pre>join(ActivityLog, on=(User.id == ActivityLog.object_id), attr='log')
</pre>
<p>Then when iterating over the query, we were able to directly access the joined <i>ActivityLog</i> without incurring an additional query:</p> 
<pre>for user in user_log:
    print(user.username, user.log.description)
</pre>
<h3>Self-joins</h3>
<p>Peewee supports constructing queries containing a self-join.</p> <h3>Using model aliases</h3>
<p>To join on the same model (table) twice, it is necessary to create a model alias to represent the second instance of the table in a query. Consider the following model:</p> 
<pre>class Category(Model):
    name = CharField()
    parent = ForeignKeyField('self', backref='children')
</pre>
<p>What if we wanted to query all categories whose parent category is <i>Electronics</i>. One way would be to perform a self-join:</p> 
<pre>Parent = Category.alias()
query = (Category
         .select()
         .join(Parent, on=(Category.parent == Parent.id))
         .where(Parent.name == 'Electronics'))
</pre>
<p>When performing a join that uses a <b>ModelAlias</b>, it is necessary to specify the join condition using the <b>on</b> keyword argument. In this case we are joining the category with its parent category.</p> <h3>Using subqueries</h3>
<p>Another less common approach involves the use of subqueries. Here is another way we might construct a query to get all the categories whose parent category is <i>Electronics</i> using a subquery:</p> 
<pre>Parent = Category.alias()
join_query = Parent.select().where(Parent.name == 'Electronics')
# Subqueries used as JOINs need to have an alias.
join_query = join_query.alias('jq')
query = (Category
         .select()
         .join(join_query, on=(Category.parent == join_query.c.id)))
</pre>
<p>This will generate the following SQL query:</p> 
<pre>SELECT t1.&quot;id&quot;, t1.&quot;name&quot;, t1.&quot;parent_id&quot;
FROM &quot;category&quot; AS t1
INNER JOIN (
  SELECT t2.&quot;id&quot;
  FROM &quot;category&quot; AS t2
  WHERE (t2.&quot;name&quot; = ?)) AS jq ON (t1.&quot;parent_id&quot; = &quot;jq&quot;.&quot;id&quot;)
</pre>
<p>To access the <b>id</b> value from the subquery, we use the <b>.c</b> magic lookup which will generate the appropriate SQL expression:</p> 
<pre>Category.parent == join_query.c.id
# Becomes: (t1.&quot;parent_id&quot; = &quot;jq&quot;.&quot;id&quot;)
</pre>
<h3>Implementing Many to Many</h3>
<p>Peewee provides a field for representing many-to-many relationships, much like Django does. This feature was added due to many requests from users, but I strongly advocate against using it, since it conflates the idea of a field with a junction table and hidden joins. It's just a nasty hack to provide convenient accessors.</p>
<p>To implement many-to-many <b>correctly</b> with peewee, you will therefore create the intermediary table yourself and query through it:</p> 
<pre>class Student(Model):
    name = CharField()
class Course(Model):
    name = CharField()
class StudentCourse(Model):
    student = ForeignKeyField(Student)
    course = ForeignKeyField(Course)
</pre>
<p>To query, let's say we want to find students who are enrolled in math class:</p> 
<pre>query = (Student
         .select()
         .join(StudentCourse)
         .join(Course)
         .where(Course.name == 'math'))
for student in query:
    print(student.name)
</pre>
<p>To query what classes a given student is enrolled in:</p> 
<pre>courses = (Course
           .select()
           .join(StudentCourse)
           .join(Student)
           .where(Student.name == 'da vinci'))
for course in courses:
    print(course.name)
</pre>
<p>To efficiently iterate over a many-to-many relation, i.e., list all students and their respective courses, we will query the <i>through</i> model <b>StudentCourse</b> and <i>precompute</i> the Student and Course:</p> 
<pre>query = (StudentCourse
         .select(StudentCourse, Student, Course)
         .join(Course)
         .switch(StudentCourse)
         .join(Student)
         .order_by(Student.name))
</pre>
<p>To print a list of students and their courses you might do the following:</p> 
<pre>for student_course in query:
    print(student_course.student.name, '-&gt;', student_course.course.name)
</pre>
<p>Since we selected all fields from <b>Student</b> and <b>Course</b> in the <i>select</i> clause of the query, these foreign key traversals are &quot;free&quot; and we've done the whole iteration with just 1 query.</p> <h3>ManyToManyField</h3>
<p>The <b>ManyToManyField</b> provides a <i>field-like</i> API over many-to-many fields. For all but the simplest many-to-many situations, you're better off using the standard peewee APIs. But, if your models are very simple and your querying needs are not very complex, <b>ManyToManyField</b> may work.</p>
<p>Modeling students and courses using <b>ManyToManyField</b>:</p> 
<pre>from peewee import *
db = SqliteDatabase('school.db')
class BaseModel(Model):
    class Meta:
        database = db
class Student(BaseModel):
    name = CharField()
class Course(BaseModel):
    name = CharField()
    students = ManyToManyField(Student, backref='courses')
StudentCourse = Course.students.get_through_model()
db.create_tables([
    Student,
    Course,
    StudentCourse])
# Get all classes that &quot;huey&quot; is enrolled in:
huey = Student.get(Student.name == 'Huey')
for course in huey.courses.order_by(Course.name):
    print(course.name)
# Get all students in &quot;English 101&quot;:
engl_101 = Course.get(Course.name == 'English 101')
for student in engl_101.students:
    print(student.name)
# When adding objects to a many-to-many relationship, we can pass
# in either a single model instance, a list of models, or even a
# query of models:
huey.courses.add(Course.select().where(Course.name.contains('English')))
engl_101.students.add(Student.get(Student.name == 'Mickey'))
engl_101.students.add([
    Student.get(Student.name == 'Charlie'),
    Student.get(Student.name == 'Zaizee')])
# The same rules apply for removing items from a many-to-many:
huey.courses.remove(Course.select().where(Course.name.startswith('CS')))
engl_101.students.remove(huey)
# Calling .clear() will remove all associated objects:
cs_150.students.clear()
</pre>
<p><b>Attention:</b></p> <p>Before many-to-many relationships can be added, the objects being referenced will need to be saved first. In order to create relationships in the many-to-many through table, Peewee needs to know the primary keys of the models being referenced.</p><p><b>Warning:</b></p> <p>It is <b>strongly recommended</b> that you do not attempt to subclass models containing <b>ManyToManyField</b> instances.</p><p>A <b>ManyToManyField</b>, despite its name, is not a field in the usual sense. Instead of being a column on a table, the many-to-many field covers the fact that behind-the-scenes there's actually a separate table with two foreign-key pointers (the <i>through table</i>).</p>
<p>Therefore, when a subclass is created that inherits a many-to-many field, what actually needs to be inherited is the <i>through table</i>. Because of the potential for subtle bugs, Peewee does not attempt to automatically subclass the through model and modify its foreign-key pointers. As a result, many-to-many fields typically will not work with inheritance.</p>
<p>For more examples, see:</p> <ul> <li><b>ManyToManyField.add()</b></li> <li><b>ManyToManyField.remove()</b></li> <li><b>ManyToManyField.clear()</b></li> <li><b>ManyToManyField.get_through_model()</b></li>
</ul><h3>Avoiding the N+1 problem</h3>
<p>The <i>N+1 problem</i> refers to a situation where an application performs a query, then for each row of the result set, the application performs at least one other query (another way to conceptualize this is as a nested loop). In many cases, these <i>n</i> queries can be avoided through the use of a SQL join or subquery. The database itself may do a nested loop, but it will usually be more performant than doing <i>n</i> queries in your application code, which involves latency communicating with the database and may not take advantage of indices or other optimizations employed by the database when joining or executing a subquery.</p>
<p>Peewee provides several APIs for mitigating <i>N+1</i> query behavior. Recollecting the models used throughout this document, <i>User</i> and <i>Tweet</i>, this section will try to outline some common <i>N+1</i> scenarios, and how peewee can help you avoid them.</p>
<p><b>Attention:</b></p> <p>In some cases, N+1 queries will not result in a significant or measurable performance hit. It all depends on the data you are querying, the database you are using, and the latency involved in executing queries and retrieving results. As always when making optimizations, profile before and after to ensure the changes do what you expect them to.</p><h3>List recent tweets</h3>
<p>The twitter timeline displays a list of tweets from multiple users. In addition to the tweet's content, the username of the tweet's author is also displayed. The N+1 scenario here would be:</p> <dl> 
<dt>1.</dt> 
<dd>Fetch the 10 most recent tweets.</dd> 
<dt>2.</dt> 
<dd>For each tweet, select the author (10 queries).</dd>
</dl><p>By selecting both tables and using a <i>join</i>, peewee makes it possible to accomplish this in a single query:</p> 
<pre>query = (Tweet
         .select(Tweet, User)  # Note that we are selecting both models.
         .join(User)  # Use an INNER join because every tweet has an author.
         .order_by(Tweet.id.desc())  # Get the most recent tweets.
         .limit(10))
for tweet in query:
    print(tweet.user.username, '-', tweet.message)
</pre>
<p>Without the join, accessing <b>tweet.user.username</b> would trigger a query to resolve the foreign key <b>tweet.user</b> and retrieve the associated user. But since we have selected and joined on <b>User</b>, peewee will automatically resolve the foreign-key for us.</p>
<p><b>Note:</b></p> <p>This technique is discussed in more detail in Selecting from multiple sources.</p><h3>List users and all their tweets</h3>
<p>Let's say you want to build a page that shows several users and all of their tweets. The N+1 scenario would be:</p> <dl> 
<dt>1.</dt> 
<dd>Fetch some users.</dd> 
<dt>2.</dt> 
<dd>For each user, fetch their tweets.</dd>
</dl><p>This situation is similar to the previous example, but there is one important difference: when we selected tweets, they only have a single associated user, so we could directly assign the foreign key. The reverse is not true, however, as one user may have any number of tweets (or none at all).</p>
<p>Peewee provides an approach to avoiding <i>O(n)</i> queries in this situation. Fetch users first, then fetch all the tweets associated with those users. Once peewee has the big list of tweets, it will assign them out, matching them with the appropriate user. This method is usually faster but will involve a query for each table being selected.</p> <h3>Using prefetch</h3>
<p>peewee supports pre-fetching related data using sub-queries. This method requires the use of a special API, <b>prefetch()</b>. Prefetch, as its name implies, will eagerly load the appropriate tweets for the given users using subqueries. This means instead of <i>O(n)</i> queries for <i>n</i> rows, we will do <i>O(k)</i> queries for <i>k</i> tables.</p>
<p>Here is an example of how we might fetch several users and any tweets they created within the past week.</p> 
<pre>week_ago = datetime.date.today() - datetime.timedelta(days=7)
users = User.select()
tweets = (Tweet
          .select()
          .where(Tweet.timestamp &gt;= week_ago))
# This will perform two queries.
users_with_tweets = prefetch(users, tweets)
for user in users_with_tweets:
    print(user.username)
    for tweet in user.tweets:
        print('  ', tweet.message)
</pre>
<p><b>Note:</b></p> <p>Note that neither the <b>User</b> query, nor the <b>Tweet</b> query contained a JOIN clause. When using <b>prefetch()</b> you do not need to specify the join.</p><p><b>prefetch()</b> can be used to query an arbitrary number of tables. Check the API documentation for more examples.</p>
<p>Some things to consider when using <b>prefetch()</b>:</p> <ul> <li>Foreign keys must exist between the models being prefetched.</li> <li><i>LIMIT</i> works as you'd expect on the outer-most query, but may be difficult to implement correctly if trying to limit the size of the sub-selects. * The parameter <i>prefetch_type</i> may be used when <i>LIMIT</i> is not supported</li>
</ul> <p>with the default query construction (e.g. with MySQL).</p><h3>API Documentation</h3>
<p>This document specifies Peewee's APIs.</p> <h3>Database</h3> <dl> 
<dt><b>class Database(database[, thread_safe=True[, field_types=None[, operations=None[, autoconnect=True[, **kwargs]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> (<i>str</i>) -- Database name or filename for SQLite (or <b>None</b> to defer initialization, in which case you must call <b>Database.init()</b>, specifying the database name).</li> <li><b>thread_safe</b> (<i>bool</i>) -- Whether to store connection state in a thread-local.</li> <li><b>field_types</b> (<i>dict</i>) -- A mapping of additional field types to support.</li> <li><b>operations</b> (<i>dict</i>) -- A mapping of additional operations to support.</li> <li><b>autoconnect</b> (<i>bool</i>) -- Automatically connect to database if attempting to execute a query on a closed database.</li> <li><b>kwargs</b> -- Arbitrary keyword arguments that will be passed to the database driver when a connection is created, for example <b>password</b>, <b>host</b>, etc.</li>
</ul>
<p>The <b>Database</b> is responsible for:</p> <ul> <li>Executing queries</li> <li>Managing connections</li> <li>Transactions</li> <li>Introspection</li>
</ul>
<p><b>Note:</b></p> <p>The database can be instantiated with <b>None</b> as the database name if the database is not known until run-time. In this way you can create a database instance and then configure it elsewhere when the settings are known. This is called deferred* initialization.</p><p>Examples:</p> 
<pre># Sqlite database using WAL-mode and 32MB page-cache.
db = SqliteDatabase('app.db', pragmas={
    'journal_mode': 'wal',
    'cache_size': -32 * 1000})
# Postgresql database on remote host.
db = PostgresqlDatabase('my_app', user='postgres', host='10.1.0.3',
                        password='secret')
</pre>
<p>Deferred initialization example:</p> 
<pre>db = PostgresqlDatabase(None)
class BaseModel(Model):
    class Meta:
        database = db
# Read database connection info from env, for example:
db_name = os.environ['DATABASE']
db_host = os.environ['PGHOST']
# Initialize database.
db.init(db_name, host=db_host, user='postgres')
</pre>

<dl> 
<dt><b>param = '?'</b></dt> 
<dd>String used as parameter placeholder in SQL queries.</dd>
</dl>

<dl> 
<dt><b>quote = '&quot;'</b></dt> 
<dd>Type of quotation-mark to use to denote entities such as tables or columns.</dd>
</dl>

<dl> 
<dt><b>init(database[, **kwargs])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> (<i>str</i>) -- Database name or filename for SQLite.</li> <li><b>kwargs</b> -- Arbitrary keyword arguments that will be passed to the database driver when a connection is created, for example <b>password</b>, <b>host</b>, etc.</li>
</ul>
<p>Initialize a <i>deferred</i> database. See Run-time database configuration for more info.</p>

<dl> 
<dt><b>__enter__()</b></dt> 
<dd>The <b>Database</b> instance can be used as a context-manager, in which case a connection will be held open for the duration of the wrapped block. <p>Additionally, any SQL executed within the wrapped block will be executed in a transaction.</p> </dd>
</dl>

<dl> 
<dt><b>connection_context()</b></dt> 
<dd>Create a context-manager that will hold open a connection for the duration of the wrapped block. <p>Example:</p> </dd>
</dl> 
<pre>def on_app_startup():
    # When app starts up, create the database tables, being sure
    # the connection is closed upon completion.
    with database.connection_context():
        database.create_tables(APP_MODELS)
</pre>

<dl> 
<dt><b>connect([reuse_if_open=False])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>reuse_if_open</b> (<i>bool</i>) -- Do not raise an exception if a connection is already opened.</dd> 
<dt><b>Returns</b></dt> 
<dd>whether a new connection was opened.</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd> 
<dt><b>Raises</b></dt> 
<dd><b>OperationalError</b> if connection already open and <b>reuse_if_open</b> is not set to <b>True</b>.</dd>
</dl>
<p>Open a connection to the database.</p>

<dl> 
<dt><b>close()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>Whether a connection was closed. If the database was already closed, this returns <b>False</b>.</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<p>Close the connection to the database.</p>

<dl> 
<dt><b>is_closed()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>return <b>True</b> if database is closed, <b>False</b> if open.</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>

<dl> 
<dt><b>connection()</b></dt> 
<dd>Return the open connection. If a connection is not open, one will be opened. The connection will be whatever the underlying database-driver uses to encapsulate a database connection.</dd>
</dl>

<dl> 
<dt><b>cursor([named_cursor=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>named_cursor</b> -- For internal use.</dd>
</dl>
<p>Return a <b>cursor</b> object on the current connection. If a connection is not open, one will be opened. The cursor will be whatever the underlying database-driver uses to encapsulate a database cursor.</p>

<dl> 
<dt><b>execute_sql(sql[, params=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>sql</b> (<i>str</i>) -- SQL string to execute.</li> <li><b>params</b> (<i>tuple</i>) -- Parameters for query.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>cursor object.</dd>
</dl>
<p>Execute a SQL query and return a cursor over the results.</p>

<dl> 
<dt><b>execute(query[, **context_options])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>query</b> -- A <b>Query</b> instance.</li> <li><b>context_options</b> -- Arbitrary options to pass to the SQL generator.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>cursor object.</dd>
</dl>
<p>Execute a SQL query by compiling a <b>Query</b> instance and executing the resulting SQL.</p>

<dl> 
<dt><b>last_insert_id(cursor[, query_type=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>cursor</b> -- cursor object.</dd> 
<dt><b>Returns</b></dt> 
<dd>primary key of last-inserted row.</dd>
</dl>

<dl> 
<dt><b>rows_affected(cursor)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>cursor</b> -- cursor object.</dd> 
<dt><b>Returns</b></dt> 
<dd>number of rows modified by query.</dd>
</dl>

<dl> 
<dt><b>in_transaction()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>whether or not a transaction is currently open.</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>

<dl> 
<dt><b>atomic([...])</b></dt> 
<dd>Create a context-manager which runs any queries in the wrapped block in a transaction (or save-point if blocks are nested). <p>Calls to <b>atomic()</b> can be nested.</p> <p><b>atomic()</b> can also be used as a decorator.</p> <p>Database-specific parameters:</p> <p><b>PostgresqlDatabase</b> and <b>MySQLDatabase</b> accept an <b>isolation_level</b> parameter. <b>SqliteDatabase</b> accepts a <b>lock_type</b> parameter.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>isolation_level</b> (<i>str</i>) -- Isolation strategy: SERIALIZABLE, READ COMMITTED, REPEATABLE READ, READ UNCOMMITTED</li> <li><b>lock_type</b> (<i>str</i>) -- Locking strategy: DEFERRED, IMMEDIATE, EXCLUSIVE.</li>
</ul>
<p>Example code:</p> 
<pre>with db.atomic() as txn:
    perform_operation()
    with db.atomic() as nested_txn:
        perform_another_operation()
</pre>
<p>Transactions and save-points can be explicitly committed or rolled-back within the wrapped block. If this occurs, a new transaction or savepoint is begun after the commit/rollback.</p>
<p>Example:</p> 
<pre>with db.atomic() as txn:
    User.create(username='mickey')
    txn.commit()  # Changes are saved and a new transaction begins.
    User.create(username='huey')
    txn.rollback()  # &quot;huey&quot; will not be saved.
    User.create(username='zaizee')
# Print the usernames of all users.
print([u.username for u in User.select()])
# Prints [&quot;mickey&quot;, &quot;zaizee&quot;]
</pre>

<dl> 
<dt><b>manual_commit()</b></dt> 
<dd>Create a context-manager which disables all transaction management for the duration of the wrapped block. <p>Example:</p> </dd>
</dl> 
<pre>with db.manual_commit():
    db.begin()  # Begin transaction explicitly.
    try:
        user.delete_instance(recursive=True)
    except:
        db.rollback()  # Rollback -- an error occurred.
        raise
    else:
        try:
            db.commit()  # Attempt to commit changes.
        except:
            db.rollback()  # Error committing, rollback.
            raise
</pre>
<p>The above code is equivalent to the following:</p> 
<pre>with db.atomic():
    user.delete_instance(recursive=True)
</pre>

<dl> 
<dt><b>session_start()</b></dt> 
<dd>Begin a new transaction (without using a context-manager or decorator). This method is useful if you intend to execute a sequence of operations inside a transaction, but using a decorator or context-manager would not be appropriate. <p><b>Note:</b></p> </dd>
</dl> <p>It is strongly advised that you use the <b>Database.atomic()</b> method whenever possible for managing transactions/savepoints. The <b>atomic</b> method correctly manages nesting, uses the appropriate construction (e.g., transaction-vs-savepoint), and always cleans up after itself.</p><p>The <b>session_start()</b> method should only be used if the sequence of operations does not easily lend itself to wrapping using either a context-manager or decorator.</p>
<p><b>Warning:</b></p> <p>You must <i>always</i> call either <b>session_commit()</b> or <b>session_rollback()</b> after calling the <b>session_start</b> method.</p>
<dl> 
<dt><b>session_commit()</b></dt> 
<dd>Commit any changes made during a transaction begun with <b>session_start()</b>.</dd>
</dl>

<dl> 
<dt><b>session_rollback()</b></dt> 
<dd>Roll back any changes made during a transaction begun with <b>session_start()</b>.</dd>
</dl>

<dl> 
<dt><b>transaction([...])</b></dt> 
<dd>Create a context-manager that runs all queries in the wrapped block in a transaction. <p>Database-specific parameters:</p> <p><b>PostgresqlDatabase</b> and <b>MySQLDatabase</b> accept an <b>isolation_level</b> parameter. <b>SqliteDatabase</b> accepts a <b>lock_type</b> parameter.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>isolation_level</b> (<i>str</i>) -- Isolation strategy: SERIALIZABLE, READ COMMITTED, REPEATABLE READ, READ UNCOMMITTED</li> <li><b>lock_type</b> (<i>str</i>) -- Locking strategy: DEFERRED, IMMEDIATE, EXCLUSIVE.</li>
</ul>
<p><b>Warning:</b></p> <p>Calls to <b>transaction</b> cannot be nested. Only the top-most call will take effect. Rolling-back or committing a nested transaction context-manager has undefined behavior.</p>
<dl> 
<dt><b>savepoint()</b></dt> 
<dd>Create a context-manager that runs all queries in the wrapped block in a savepoint. Savepoints can be nested arbitrarily. <p><b>Warning:</b></p> </dd>
</dl> <p>Calls to <b>savepoint</b> must occur inside of a transaction.</p>
<dl> 
<dt><b>begin()</b></dt> 
<dd>Begin a transaction when using manual-commit mode. <p><b>Note:</b></p> </dd>
</dl> <p>This method should only be used in conjunction with the <b>manual_commit()</b> context manager.</p>
<dl> 
<dt><b>commit()</b></dt> 
<dd>Manually commit the currently-active transaction. <p><b>Note:</b></p> </dd>
</dl> <p>This method should only be used in conjunction with the <b>manual_commit()</b> context manager.</p>
<dl> 
<dt><b>rollback()</b></dt> 
<dd>Manually roll-back the currently-active transaction. <p><b>Note:</b></p> </dd>
</dl> <p>This method should only be used in conjunction with the <b>manual_commit()</b> context manager.</p>
<dl> 
<dt><b>batch_commit(it, n)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>it</b> (<i>iterable</i>) -- an iterable whose items will be yielded.</li> <li><b>n</b> (<i>int</i>) -- commit every <i>n</i> items.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an equivalent iterable to the one provided, with the addition that groups of <i>n</i> items will be yielded in a transaction.</dd>
</dl>
<p>The purpose of this method is to simplify batching large operations, such as inserts, updates, etc. You pass in an iterable and the number of items-per-batch, and the items will be returned by an equivalent iterator that wraps each batch in a transaction.</p>
<p>Example:</p> 
<pre># Some list or iterable containing data to insert.
row_data = [{'username': 'u1'}, {'username': 'u2'}, ...]
# Insert all data, committing every 100 rows. If, for example,
# there are 789 items in the list, then there will be a total of
# 8 transactions (7x100 and 1x89).
for row in db.batch_commit(row_data, 100):
    User.create(**row)
</pre>
<p>An alternative that may be more efficient is to batch the data into a multi-value <b>INSERT</b> statement (for example, using <b>Model.insert_many()</b>):</p> 
<pre>with db.atomic():
    for idx in range(0, len(row_data), 100):
        # Insert 100 rows at a time.
        rows = row_data[idx:idx + 100]
        User.insert_many(rows).execute()
</pre>

<dl> 
<dt><b>table_exists(table[, schema=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Table name.</li> <li><b>schema</b> (<i>str</i>) -- Schema name (optional).</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>bool</b> indicating whether table exists.</dd>
</dl>

<dl> 
<dt><b>get_tables([schema=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>schema</b> (<i>str</i>) -- Schema name (optional).</dd> 
<dt><b>Returns</b></dt> 
<dd>a list of table names in the database.</dd>
</dl>

<dl> 
<dt><b>get_indexes(table[, schema=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Table name.</li> <li><b>schema</b> (<i>str</i>) -- Schema name (optional).</li>
</ul>
<p>Return a list of <b>IndexMetadata</b> tuples.</p>
<p>Example:</p> 
<pre>print(db.get_indexes('entry'))
[IndexMetadata(
     name='entry_public_list',
     sql='CREATE INDEX &quot;entry_public_list&quot; ...',
     columns=['timestamp'],
     unique=False,
     table='entry'),
 IndexMetadata(
     name='entry_slug',
     sql='CREATE UNIQUE INDEX &quot;entry_slug&quot; ON &quot;entry&quot; (&quot;slug&quot;)',
     columns=['slug'],
     unique=True,
     table='entry')]
</pre>

<dl> 
<dt><b>get_columns(table[, schema=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Table name.</li> <li><b>schema</b> (<i>str</i>) -- Schema name (optional).</li>
</ul>
<p>Return a list of <b>ColumnMetadata</b> tuples.</p>
<p>Example:</p> 
<pre>print(db.get_columns('entry'))
[ColumnMetadata(
     name='id',
     data_type='INTEGER',
     null=False,
     primary_key=True,
     table='entry'),
 ColumnMetadata(
     name='title',
     data_type='TEXT',
     null=False,
     primary_key=False,
     table='entry'),
 ...]
</pre>

<dl> 
<dt><b>get_primary_keys(table[, schema=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Table name.</li> <li><b>schema</b> (<i>str</i>) -- Schema name (optional).</li>
</ul>
<p>Return a list of column names that comprise the primary key.</p>
<p>Example:</p> 
<pre>print(db.get_primary_keys('entry'))
['id']
</pre>

<dl> 
<dt><b>get_foreign_keys(table[, schema=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Table name.</li> <li><b>schema</b> (<i>str</i>) -- Schema name (optional).</li>
</ul>
<p>Return a list of <b>ForeignKeyMetadata</b> tuples for keys present on the table.</p>
<p>Example:</p> 
<pre>print(db.get_foreign_keys('entrytag'))
[ForeignKeyMetadata(
     column='entry_id',
     dest_table='entry',
     dest_column='id',
     table='entrytag'),
 ...]
</pre>

<dl> 
<dt><b>get_views([schema=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>schema</b> (<i>str</i>) -- Schema name (optional).</dd>
</dl>
<p>Return a list of <b>ViewMetadata</b> tuples for VIEWs present in the database.</p>
<p>Example:</p> 
<pre>print(db.get_views())
[ViewMetadata(
     name='entries_public',
     sql='CREATE VIEW entries_public AS SELECT ... '),
 ...]
</pre>

<dl> 
<dt><b>sequence_exists(seq)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>seq</b> (<i>str</i>) -- Name of sequence.</dd> 
<dt><b>Returns</b></dt> 
<dd>Whether sequence exists.</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>

<dl> 
<dt><b>create_tables(models[, **options])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>models</b> (<i>list</i>) -- A list of <b>Model</b> classes.</li> <li><b>options</b> -- Options to specify when calling <b>Model.create_table()</b>.</li>
</ul>
<p>Create tables, indexes and associated metadata for the given list of models.</p>
<p>Dependencies are resolved so that tables are created in the appropriate order.</p>

<dl> 
<dt><b>drop_tables(models[, **options])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>models</b> (<i>list</i>) -- A list of <b>Model</b> classes.</li> <li><b>kwargs</b> -- Options to specify when calling <b>Model.drop_table()</b>.</li>
</ul>
<p>Drop tables, indexes and associated metadata for the given list of models.</p>
<p>Dependencies are resolved so that tables are dropped in the appropriate order.</p>

<dl> 
<dt><b>bind(models[, bind_refs=True[, bind_backrefs=True]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>models</b> (<i>list</i>) -- One or more <b>Model</b> classes to bind.</li> <li><b>bind_refs</b> (<i>bool</i>) -- Bind related models.</li> <li><b>bind_backrefs</b> (<i>bool</i>) -- Bind back-reference related models.</li>
</ul>
<p>Bind the given list of models, and specified relations, to the database.</p>

<dl> 
<dt><b>bind_ctx(models[, bind_refs=True[, bind_backrefs=True]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>models</b> (<i>list</i>) -- List of models to bind to the database.</li> <li><b>bind_refs</b> (<i>bool</i>) -- Bind models that are referenced using foreign-keys.</li> <li><b>bind_backrefs</b> (<i>bool</i>) -- Bind models that reference the given model with a foreign-key.</li>
</ul>
<p>Create a context-manager that binds (associates) the given models with the current database for the duration of the wrapped block.</p>
<p>Example:</p> 
<pre>MODELS = (User, Account, Note)
# Bind the given models to the db for the duration of wrapped block.
def use_test_database(fn):
    @wraps(fn)
    def inner(self):
        with test_db.bind_ctx(MODELS):
            test_db.create_tables(MODELS)
            try:
                fn(self)
            finally:
                test_db.drop_tables(MODELS)
    return inner
class TestSomething(TestCase):
    @use_test_database
    def test_something(self):
        # ... models are bound to test database ...
        pass
</pre>

<dl> 
<dt><b>extract_date(date_part, date_field)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>date_part</b> (<i>str</i>) -- date part to extract, e.g. 'year'.</li> <li><b>date_field</b> (<i>Node</i>) -- a SQL node containing a date/time, for example a <b>DateTimeField</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a SQL node representing a function call that will return the provided date part.</dd>
</dl>
<p>Provides a compatible interface for extracting a portion of a datetime.</p>

<dl> 
<dt><b>truncate_date(date_part, date_field)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>date_part</b> (<i>str</i>) -- date part to truncate to, e.g. 'day'.</li> <li><b>date_field</b> (<i>Node</i>) -- a SQL node containing a date/time, for example a <b>DateTimeField</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a SQL node representing a function call that will return the truncated date part.</dd>
</dl>
<p>Provides a compatible interface for truncating a datetime to the given resolution.</p>

<dl> 
<dt><b>random()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>a SQL node representing a function call that returns a random value.</dd>
</dl>
<p>A compatible interface for calling the appropriate random number generation function provided by the database. For Postgres and Sqlite, this is equivalent to <b>fn.random()</b>, for MySQL <b>fn.rand()</b>.</p>
<dl> 
<dt><b>class SqliteDatabase(database[, pragmas=None[, timeout=5[, returning_clause=None[, **kwargs]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>pragmas</b> -- Either a dictionary or a list of 2-tuples containing pragma key and value to set every time a connection is opened.</li> <li><b>timeout</b> -- Set the busy-timeout on the SQLite driver (in seconds).</li> <li><b>returning_clause</b> (<i>bool</i>) -- Use <i>RETURNING</i> clause automatically for bulk INSERT queries (requires Sqlite 3.35 or newer).</li>
</ul>
<p>Sqlite database implementation. <b>SqliteDatabase</b> that provides some advanced features only offered by Sqlite.</p> <ul> <li>Register custom aggregates, collations and functions</li> <li>Load C extensions</li> <li>Advanced transactions (specify lock type)</li> <li>For even more features, see <b>SqliteExtDatabase</b>.</li>
</ul>
<p>Example of initializing a database and configuring some PRAGMAs:</p> 
<pre>db = SqliteDatabase('my_app.db', pragmas=(
    ('cache_size', -16000),  # 16MB
    ('journal_mode', 'wal'),  # Use write-ahead-log journal mode.
))
# Alternatively, pragmas can be specified using a dictionary.
db = SqliteDatabase('my_app.db', pragmas={'journal_mode': 'wal'})
</pre>

<dl> 
<dt><b>pragma(key[, value=SENTINEL[, permanent=False]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>key</b> -- Setting name.</li> <li><b>value</b> -- New value for the setting (optional).</li> <li><b>permanent</b> -- Apply this pragma whenever a connection is opened.</li>
</ul>
<p>Execute a PRAGMA query once on the active connection. If a value is not specified, then the current value will be returned.</p>
<p>If <b>permanent</b> is specified, then the PRAGMA query will also be executed whenever a new connection is opened, ensuring it is always in-effect.</p>
<p><b>Note:</b></p> <p>By default this only affects the current connection. If the PRAGMA being executed is not persistent, then you must specify <b>permanent=True</b> to ensure the pragma is set on subsequent connections.</p>
<dl> 
<dt><b>cache_size</b></dt> 
<dd>Get or set the cache_size pragma for the current connection.</dd>
</dl>

<dl> 
<dt><b>foreign_keys</b></dt> 
<dd>Get or set the foreign_keys pragma for the current connection.</dd>
</dl>

<dl> 
<dt><b>journal_mode</b></dt> 
<dd>Get or set the journal_mode pragma.</dd>
</dl>

<dl> 
<dt><b>journal_size_limit</b></dt> 
<dd>Get or set the journal_size_limit pragma.</dd>
</dl>

<dl> 
<dt><b>mmap_size</b></dt> 
<dd>Get or set the mmap_size pragma for the current connection.</dd>
</dl>

<dl> 
<dt><b>page_size</b></dt> 
<dd>Get or set the page_size pragma.</dd>
</dl>

<dl> 
<dt><b>read_uncommitted</b></dt> 
<dd>Get or set the read_uncommitted pragma for the current connection.</dd>
</dl>

<dl> 
<dt><b>synchronous</b></dt> 
<dd>Get or set the synchronous pragma for the current connection.</dd>
</dl>

<dl> 
<dt><b>wal_autocheckpoint</b></dt> 
<dd>Get or set the wal_autocheckpoint pragma for the current connection.</dd>
</dl>

<dl> 
<dt><b>timeout</b></dt> 
<dd>Get or set the busy timeout (seconds).</dd>
</dl>

<dl> 
<dt><b>register_aggregate(klass[, name=None[, num_params=-1]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>klass</b> -- Class implementing aggregate API.</li> <li><b>name</b> (<i>str</i>) -- Aggregate function name (defaults to name of class).</li> <li><b>num_params</b> (<i>int</i>) -- Number of parameters the aggregate accepts, or -1 for any number.</li>
</ul>
<p>Register a user-defined aggregate function.</p>
<p>The function will be registered each time a new connection is opened. Additionally, if a connection is already open, the aggregate will be registered with the open connection.</p>

<dl> 
<dt><b>aggregate([name=None[, num_params=-1]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> (<i>str</i>) -- Name of the aggregate (defaults to class name).</li> <li><b>num_params</b> (<i>int</i>) -- Number of parameters the aggregate accepts, or -1 for any number.</li>
</ul>
<p>Class decorator to register a user-defined aggregate function.</p>
<p>Example:</p> 
<pre>@db.aggregate('md5')
class MD5(object):
    def initialize(self):
        self.md5 = hashlib.md5()
    def step(self, value):
        self.md5.update(value)
    def finalize(self):
        return self.md5.hexdigest()
@db.aggregate()
class Product(object):
    '''Like SUM() except calculates cumulative product.'''
    def __init__(self):
        self.product = 1
    def step(self, value):
        self.product *= value
    def finalize(self):
        return self.product
</pre>

<dl> 
<dt><b>register_collation(fn[, name=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>fn</b> -- The collation function.</li> <li><b>name</b> (<i>str</i>) -- Name of collation (defaults to function name)</li>
</ul>
<p>Register a user-defined collation. The collation will be registered each time a new connection is opened. Additionally, if a connection is already open, the collation will be registered with the open connection.</p>

<dl> 
<dt><b>collation([name=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>name</b> (<i>str</i>) -- Name of collation (defaults to function name)</dd>
</dl>
<p>Decorator to register a user-defined collation.</p>
<p>Example:</p> 
<pre>@db.collation('reverse')
def collate_reverse(s1, s2):
    return -cmp(s1, s2)
# Usage:
Book.select().order_by(collate_reverse.collation(Book.title))
# Equivalent:
Book.select().order_by(Book.title.asc(collation='reverse'))
</pre>
<p>As you might have noticed, the original <b>collate_reverse</b> function has a special attribute called <b>collation</b> attached to it. This extra attribute provides a shorthand way to generate the SQL necessary to use our custom collation.</p>

<dl> 
<dt><b>register_function(fn[, name=None[, num_params=-1[, deterministic=None]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>fn</b> -- The user-defined scalar function.</li> <li><b>name</b> (<i>str</i>) -- Name of function (defaults to function name)</li> <li><b>num_params</b> (<i>int</i>) -- Number of arguments the function accepts, or -1 for any number.</li> <li><b>deterministic</b> (<i>bool</i>) -- Whether the function is deterministic for a given input (this is required to use the function in an index). Requires Sqlite 3.20 or newer, and <b>sqlite3</b> driver support (added to stdlib in Python 3.8).</li>
</ul>
<p>Register a user-defined scalar function. The function will be registered each time a new connection is opened. Additionally, if a connection is already open, the function will be registered with the open connection.</p>

<dl> 
<dt><b>func([name=None[, num_params=-1[, deterministic=None]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> (<i>str</i>) -- Name of the function (defaults to function name).</li> <li><b>num_params</b> (<i>int</i>) -- Number of parameters the function accepts, or -1 for any number.</li> <li><b>deterministic</b> (<i>bool</i>) -- Whether the function is deterministic for a given input (this is required to use the function in an index). Requires Sqlite 3.20 or newer, and <b>sqlite3</b> driver support (added to stdlib in Python 3.8).</li>
</ul>
<p>Decorator to register a user-defined scalar function.</p>
<p>Example:</p> 
<pre>@db.func('title_case')
def title_case(s):
    return s.title() if s else ''
# Usage:
title_case_books = Book.select(fn.title_case(Book.title))
</pre>

<dl> 
<dt><b>register_window_function(klass[, name=None[, num_params=-1]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>klass</b> -- Class implementing window function API.</li> <li><b>name</b> (<i>str</i>) -- Window function name (defaults to name of class).</li> <li><b>num_params</b> (<i>int</i>) -- Number of parameters the function accepts, or -1 for any number.</li>
</ul>
<p>Register a user-defined window function.</p>
<p><b>Attention:</b></p> <p>This feature requires SQLite &gt;= 3.25.0 <b>and</b> pysqlite3 &lt;https://github.com/coleifer/pysqlite3&gt; &gt;= 0.2.0.</p><p>The window function will be registered each time a new connection is opened. Additionally, if a connection is already open, the window function will be registered with the open connection.</p>

<dl> 
<dt><b>window_function([name=None[, num_params=-1]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> (<i>str</i>) -- Name of the window function (defaults to class name).</li> <li><b>num_params</b> (<i>int</i>) -- Number of parameters the function accepts, or -1 for any number.</li>
</ul>
<p>Class decorator to register a user-defined window function. Window functions must define the following methods:</p> <ul> <li><b>step(&lt;params&gt;)</b> - receive values from a row and update state.</li> <li><b>inverse(&lt;params&gt;)</b> - inverse of <b>step()</b> for the given values.</li> <li><b>value()</b> - return the current value of the window function.</li> <li><b>finalize()</b> - return the final value of the window function.</li>
</ul>
<p>Example:</p> 
<pre>@db.window_function('my_sum')
class MySum(object):
    def __init__(self):
        self._value = 0
    def step(self, value):
        self._value += value
    def inverse(self, value):
        self._value -= value
    def value(self):
        return self._value
    def finalize(self):
        return self._value
</pre>

<dl> 
<dt><b>table_function([name=None])</b></dt> 
<dd>Class-decorator for registering a <b>TableFunction</b>. Table functions are user-defined functions that, rather than returning a single, scalar value, can return any number of rows of tabular data. <p>Example:</p> </dd>
</dl> 
<pre>from playhouse.sqlite_ext import TableFunction
@db.table_function('series')
class Series(TableFunction):
    columns = ['value']
    params = ['start', 'stop', 'step']
    def initialize(self, start=0, stop=None, step=1):
        &quot;&quot;&quot;
        Table-functions declare an initialize() method, which is
        called with whatever arguments the user has called the
        function with.
        &quot;&quot;&quot;
        self.start = self.current = start
        self.stop = stop or float('Inf')
        self.step = step
    def iterate(self, idx):
        &quot;&quot;&quot;
        Iterate is called repeatedly by the SQLite database engine
        until the required number of rows has been read **or** the
        function raises a `StopIteration` signalling no more rows
        are available.
        &quot;&quot;&quot;
        if self.current &gt; self.stop:
            raise StopIteration
        ret, self.current = self.current, self.current + self.step
        return (ret,)
# Usage:
cursor = db.execute_sql('SELECT * FROM series(?, ?, ?)', (0, 5, 2))
for value, in cursor:
    print(value)
# Prints:
# 0
# 2
# 4
</pre>

<dl> 
<dt><b>unregister_aggregate(name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>name</b> -- Name of the user-defined aggregate function.</dd>
</dl>
<p>Unregister the user-defined aggregate function.</p>

<dl> 
<dt><b>unregister_collation(name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>name</b> -- Name of the user-defined collation.</dd>
</dl>
<p>Unregister the user-defined collation.</p>

<dl> 
<dt><b>unregister_function(name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>name</b> -- Name of the user-defined scalar function.</dd>
</dl>
<p>Unregister the user-defined scalar function.</p>

<dl> 
<dt><b>unregister_table_function(name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>name</b> -- Name of the user-defined table function.</dd> 
<dt><b>Returns</b></dt> 
<dd>True or False, depending on whether the function was removed.</dd>
</dl>
<p>Unregister the user-defined scalar function.</p>

<dl> 
<dt><b>load_extension(extension_module)</b></dt> 
<dd>Load the given C extension. If a connection is currently open in the calling thread, then the extension will be loaded for that connection as well as all subsequent connections. <p>For example, if you've compiled the closure table extension and wish to use it in your application, you might write:</p> </dd>
</dl> 
<pre>db = SqliteExtDatabase('my_app.db')
db.load_extension('closure')
</pre>

<dl> 
<dt><b>attach(filename, name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>filename</b> (<i>str</i>) -- Database to attach (or <b>:memory:</b> for in-memory)</li> <li><b>name</b> (<i>str</i>) -- Schema name for attached database.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>boolean indicating success</dd>
</dl>
<p>Register another database file that will be attached to every database connection. If the main database is currently connected, the new database will be attached on the open connection.</p>
<p><b>Note:</b></p> <p>Databases that are attached using this method will be attached every time a database connection is opened.</p>
<dl> 
<dt><b>detach(name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>name</b> (<i>str</i>) -- Schema name for attached database.</dd> 
<dt><b>Returns</b></dt> 
<dd>boolean indicating success</dd>
</dl>
<p>Unregister another database file that was attached previously with a call to <b>attach()</b>. If the main database is currently connected, the attached database will be detached from the open connection.</p>

<dl> 
<dt><b>atomic([lock_type=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>lock_type</b> (<i>str</i>) -- Locking strategy: DEFERRED, IMMEDIATE, EXCLUSIVE.</dd>
</dl>
<p>Create an atomic context-manager, optionally using the specified locking strategy (if unspecified, DEFERRED is used).</p>
<p><b>Note:</b></p> <p>Lock type only applies to the outermost <b>atomic()</b> block.</p>
<dl> 
<dt><b>transaction([lock_type=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>lock_type</b> (<i>str</i>) -- Locking strategy: DEFERRED, IMMEDIATE, EXCLUSIVE.</dd>
</dl>
<p>Create a transaction context-manager using the specified locking strategy (defaults to DEFERRED).</p>
<dl> 
<dt><b>class PostgresqlDatabase(database[, register_unicode=True[, encoding=None[, isolation_level=None]]])</b></dt> 
<dd>Postgresql database implementation. <p>Additional optional keyword-parameters:</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>register_unicode</b> (<i>bool</i>) -- Register unicode types.</li> <li><b>encoding</b> (<i>str</i>) -- Database encoding.</li> <li><b>isolation_level</b> (<i>int</i>) -- Isolation level constant, defined in the <b>psycopg2.extensions</b> module.</li>
</ul>

<dl> 
<dt><b>set_time_zone(timezone)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>timezone</b> (<i>str</i>) -- timezone name, e.g. &quot;US/Central&quot;.</dd> 
<dt><b>Returns</b></dt> 
<dd>no return value.</dd>
</dl>
<p>Set the timezone on the current connection. If no connection is open, then one will be opened.</p>

<dl> 
<dt><b>atomic([isolation_level=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>isolation_level</b> (<i>str</i>) -- Isolation strategy: SERIALIZABLE, READ COMMITTED, REPEATABLE READ, READ UNCOMMITTED</dd>
</dl>
<p>Create an atomic context-manager, optionally using the specified isolation level (if unspecified, the server default will be used).</p>
<p><b>Note:</b></p> <p>Isolation level only applies to the outermost <b>atomic()</b> block.</p>
<dl> 
<dt><b>transaction([isolation_level=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>isolation_level</b> (<i>str</i>) -- Isolation strategy: SERIALIZABLE, READ COMMITTED, REPEATABLE READ, READ UNCOMMITTED</dd>
</dl>
<p>Create a transaction context-manager, optionally using the specified isolation level (if unspecified, the server default will be used).</p>
<dl> 
<dt><b>class MySQLDatabase(database[, **kwargs])</b></dt> 
<dd>MySQL database implementation.</dd>
</dl> <dl> 
<dt><b>atomic([isolation_level=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>isolation_level</b> (<i>str</i>) -- Isolation strategy: SERIALIZABLE, READ COMMITTED, REPEATABLE READ, READ UNCOMMITTED</dd>
</dl>
<p>Create an atomic context-manager, optionally using the specified isolation level (if unspecified, the server default will be used).</p>
<p><b>Note:</b></p> <p>Isolation level only applies to the outermost <b>atomic()</b> block.</p>
<dl> 
<dt><b>transaction([isolation_level=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>isolation_level</b> (<i>str</i>) -- Isolation strategy: SERIALIZABLE, READ COMMITTED, REPEATABLE READ, READ UNCOMMITTED</dd>
</dl>
<p>Create a transaction context-manager, optionally using the specified isolation level (if unspecified, the server default will be used).</p>
<h3>Query-builder</h3> <dl> 
<dt><b>class Node</b></dt> 
<dd>Base-class for all components which make up the AST for a SQL query.</dd>
</dl> <dl> 
<dt><b>static copy(method)</b></dt> 
<dd>Decorator to use with Node methods that mutate the node's state. This allows method-chaining, e.g.:</dd>
</dl> 
<pre>query = MyModel.select()
new_query = query.where(MyModel.field == 'value')
</pre>

<dl> 
<dt><b>unwrap()</b></dt> 
<dd>API for recursively unwrapping &quot;wrapped&quot; nodes. Base case is to return self.</dd>
</dl>

<dl> 
<dt><b>is_alias()</b></dt> 
<dd>API for determining if a node, at any point, has been explicitly aliased by the user.</dd>
</dl>
<dl> 
<dt><b>class Source([alias=None])</b></dt> 
<dd>A source of row tuples, for example a table, join, or select query. By default provides a &quot;magic&quot; attribute named &quot;c&quot; that is a factory for column/attribute lookups, for example:</dd>
</dl> 
<pre>User = Table('users')
query = (User
         .select(User.c.username)
         .where(User.c.active == True)
         .order_by(User.c.username))
</pre>

<dl> 
<dt><b>alias(name)</b></dt> 
<dd>Returns a copy of the object with the given alias applied.</dd>
</dl>

<dl> 
<dt><b>select(*columns)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>columns</b> -- <b>Column</b> instances, expressions, functions, sub-queries, or anything else that you would like to select.</dd>
</dl>
<p>Create a <b>Select</b> query on the table. If the table explicitly declares columns and no columns are provided, then by default all the table's defined columns will be selected.</p>

<dl> 
<dt><b>join(dest[, join_type='INNER'[, on=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>dest</b> (<i>Source</i>) -- Join the table with the given destination.</li> <li><b>join_type</b> (<i>str</i>) -- Join type.</li> <li><b>on</b> -- Expression to use as join predicate.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a <b>Join</b> instance.</dd>
</dl>
<p>Join type may be one of:</p> <ul> <li><b>JOIN.INNER</b></li> <li><b>JOIN.LEFT_OUTER</b></li> <li><b>JOIN.RIGHT_OUTER</b></li> <li><b>JOIN.FULL</b></li> <li><b>JOIN.FULL_OUTER</b></li> <li><b>JOIN.CROSS</b></li>
</ul>

<dl> 
<dt><b>left_outer_join(dest[, on=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>dest</b> (<i>Source</i>) -- Join the table with the given destination.</li> <li><b>on</b> -- Expression to use as join predicate.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a <b>Join</b> instance.</dd>
</dl>
<p>Convenience method for calling <b>join()</b> using a LEFT OUTER join.</p>
<dl> 
<dt><b>class BaseTable</b></dt> 
<dd>Base class for table-like objects, which support JOINs via operator overloading.</dd>
</dl> <dl> 
<dt><b>__and__(dest)</b></dt> 
<dd>Perform an INNER join on <b>dest</b>.</dd>
</dl>

<dl> 
<dt><b>__add__(dest)</b></dt> 
<dd>Perform a LEFT OUTER join on <b>dest</b>.</dd>
</dl>

<dl> 
<dt><b>__sub__(dest)</b></dt> 
<dd>Perform a RIGHT OUTER join on <b>dest</b>.</dd>
</dl>

<dl> 
<dt><b>__or__(dest)</b></dt> 
<dd>Perform a FULL OUTER join on <b>dest</b>.</dd>
</dl>

<dl> 
<dt><b>__mul__(dest)</b></dt> 
<dd>Perform a CROSS join on <b>dest</b>.</dd>
</dl>
<dl> 
<dt><b>class Table(name[, columns=None[, primary_key=None[, schema=None[, alias=None]]]])</b></dt> 
<dd>Represents a table in the database (or a table-like object such as a view).</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> (<i>str</i>) -- Database table name</li> <li><b>columns</b> (<i>tuple</i>) -- List of column names (optional).</li> <li><b>primary_key</b> (<i>str</i>) -- Name of primary key column.</li> <li><b>schema</b> (<i>str</i>) -- Schema name used to access table (if necessary).</li> <li><b>alias</b> (<i>str</i>) -- Alias to use for table in SQL queries.</li>
</ul>
<p><b>Note:</b></p> <p>If columns are specified, the magic &quot;c&quot; attribute will be disabled.</p><p>When columns are not explicitly defined, tables have a special attribute &quot;c&quot; which is a factory that provides access to table columns dynamically.</p>
<p>Example:</p> 
<pre>User = Table('users')
query = (User
         .select(User.c.id, User.c.username)
         .order_by(User.c.username))
</pre>
<p>Equivalent example when columns <b>are</b> specified:</p> 
<pre>User = Table('users', ('id', 'username'))
query = (User
         .select(User.id, User.username)
         .order_by(User.username))
</pre>

<dl> 
<dt><b>bind([database=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>database</b> -- <b>Database</b> object.</dd>
</dl>
<p>Bind this table to the given database (or unbind by leaving empty).</p>
<p>When a table is <i>bound</i> to a database, queries may be executed against it without the need to specify the database in the query's execute method.</p>

<dl> 
<dt><b>bind_ctx([database=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>database</b> -- <b>Database</b> object.</dd>
</dl>
<p>Return a context manager that will bind the table to the given database for the duration of the wrapped block.</p>

<dl> 
<dt><b>select(*columns)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>columns</b> -- <b>Column</b> instances, expressions, functions, sub-queries, or anything else that you would like to select.</dd>
</dl>
<p>Create a <b>Select</b> query on the table. If the table explicitly declares columns and no columns are provided, then by default all the table's defined columns will be selected.</p>
<p>Example:</p> 
<pre>User = Table('users', ('id', 'username'))
# Because columns were defined on the Table, we will default to
# selecting both of the User table's columns.
# Evaluates to SELECT id, username FROM users
query = User.select()
Note = Table('notes')
query = (Note
         .select(Note.c.content, Note.c.timestamp, User.username)
         .join(User, on=(Note.c.user_id == User.id))
         .where(Note.c.is_published == True)
         .order_by(Note.c.timestamp.desc()))
# Using a function to select users and the number of notes they
# have authored.
query = (User
         .select(
            User.username,
            fn.COUNT(Note.c.id).alias('n_notes'))
         .join(
            Note,
            JOIN.LEFT_OUTER,
            on=(User.id == Note.c.user_id))
         .order_by(fn.COUNT(Note.c.id).desc()))
</pre>

<dl> 
<dt><b>insert([insert=None[, columns=None[, **kwargs]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>insert</b> -- A dictionary mapping column to value, an iterable that yields dictionaries (i.e. list), or a <b>Select</b> query.</li> <li><b>columns</b> (<i>list</i>) -- The list of columns to insert into when the data being inserted is not a dictionary.</li> <li><b>kwargs</b> -- Mapping of column-name to value.</li>
</ul>
<p>Create a <b>Insert</b> query into the table.</p>

<dl> 
<dt><b>replace([insert=None[, columns=None[, **kwargs]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>insert</b> -- A dictionary mapping column to value, an iterable that yields dictionaries (i.e. list), or a <b>Select</b> query.</li> <li><b>columns</b> (<i>list</i>) -- The list of columns to insert into when the data being inserted is not a dictionary.</li> <li><b>kwargs</b> -- Mapping of column-name to value.</li>
</ul>
<p>Create a <b>Insert</b> query into the table whose conflict resolution method is to replace.</p>

<dl> 
<dt><b>update([update=None[, **kwargs]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>update</b> -- A dictionary mapping column to value.</li> <li><b>kwargs</b> -- Mapping of column-name to value.</li>
</ul>
<p>Create a <b>Update</b> query for the table.</p>

<dl> 
<dt><b>delete()</b></dt> 
<dd>Create a <b>Delete</b> query for the table.</dd>
</dl>
<dl> 
<dt><b>class Join(lhs, rhs[, join_type=JOIN.INNER[, on=None[, alias=None]]])</b></dt> 
<dd>Represent a JOIN between to table-like objects.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>lhs</b> -- Left-hand side of the join.</li> <li><b>rhs</b> -- Right-hand side of the join.</li> <li><b>join_type</b> -- Type of join. e.g. JOIN.INNER, JOIN.LEFT_OUTER, etc.</li> <li><b>on</b> -- Expression describing the join predicate.</li> <li><b>alias</b> (<i>str</i>) -- Alias to apply to joined data.</li>
</ul>

<dl> 
<dt><b>on(predicate)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>predicate</b> (<i>Expression</i>) -- join predicate.</dd>
</dl>
<p>Specify the predicate expression used for this join.</p>
<dl> 
<dt><b>class ValuesList(values[, columns=None[, alias=None]])</b></dt> 
<dd>Represent a values list that can be used like a table.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>values</b> -- a list-of-lists containing the row data to represent.</li> <li><b>columns</b> (<i>list</i>) -- the names to give to the columns in each row.</li> <li><b>alias</b> (<i>str</i>) -- alias to use for values-list.</li>
</ul>
<p>Example:</p> 
<pre>data = [(1, 'first'), (2, 'second')]
vl = ValuesList(data, columns=('idx', 'name'))
query = (vl
         .select(vl.c.idx, vl.c.name)
         .order_by(vl.c.idx))
# Yields:
# SELECT t1.idx, t1.name
# FROM (VALUES (1, 'first'), (2, 'second')) AS t1(idx, name)
# ORDER BY t1.idx
</pre>

<dl> 
<dt><b>columns(*names)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>names</b> -- names to apply to the columns of data.</dd>
</dl>
<p>Example:</p> 
<pre>vl = ValuesList([(1, 'first'), (2, 'second')])
vl = vl.columns('idx', 'name').alias('v')
query = vl.select(vl.c.idx, vl.c.name)
# Yields:
# SELECT v.idx, v.name
# FROM (VALUES (1, 'first'), (2, 'second')) AS v(idx, name)
</pre>
<dl> 
<dt><b>class CTE(name, query[, recursive=False[, columns=None]])</b></dt> 
<dd>Represent a common-table-expression. For example queries, see Common Table Expressions.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> -- Name for the CTE.</li> <li><b>query</b> -- <b>Select</b> query describing CTE.</li> <li><b>recursive</b> (<i>bool</i>) -- Whether the CTE is recursive.</li> <li><b>columns</b> (<i>list</i>) -- Explicit list of columns produced by CTE (optional).</li>
</ul>

<dl> 
<dt><b>select_from(*columns)</b></dt> 
<dd>Create a SELECT query that utilizes the given common table expression as the source for a new query.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>columns</b> -- One or more columns to select from the CTE.</dd> 
<dt><b>Returns</b></dt> 
<dd><b>Select</b> query utilizing the common table expression</dd>
</dl>

<dl> 
<dt><b>union_all(other)</b></dt> 
<dd>Used on the base-case CTE to construct the recursive term of the CTE.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>other</b> -- recursive term, generally a <b>Select</b> query.</dd> 
<dt><b>Returns</b></dt> 
<dd>a recursive <b>CTE</b> with the given recursive term.</dd>
</dl>
<dl> 
<dt><b>class ColumnBase</b></dt> 
<dd>Base-class for column-like objects, attributes or expressions. <p>Column-like objects can be composed using various operators and special methods.</p> </dd>
</dl> <ul> <li><b>&amp;</b>: Logical AND</li> <li><b>|</b>: Logical OR</li> <li><b>+</b>: Addition</li> <li><b>-</b>: Subtraction</li> <li><b>*</b>: Multiplication</li> <li><b>/</b>: Division</li> <li><b>^</b>: Exclusive-OR</li> <li><b>==</b>: Equality</li> <li><b>!=</b>: Inequality</li> <li><b>&gt;</b>: Greater-than</li> <li><b>&lt;</b>: Less-than</li> <li><b>&gt;=</b>: Greater-than or equal</li> <li><b>&lt;=</b>: Less-than or equal</li> <li><b>&lt;&lt;</b>: <b>IN</b></li> <li><b>&gt;&gt;</b>: <b>IS</b> (i.e. <b>IS NULL</b>)</li> <li><b>%</b>: <b>LIKE</b></li> <li><b>**</b>: <b>ILIKE</b></li> <li><b>bin_and()</b>: Binary AND</li> <li><b>bin_or()</b>: Binary OR</li> <li><b>in_()</b>: <b>IN</b></li> <li><b>not_in()</b>: <b>NOT IN</b></li> <li><b>regexp()</b>: <b>REGEXP</b></li> <li><b>is_null(True/False)</b>: <b>IS NULL</b> or <b>IS NOT NULL</b></li> <li><b>contains(s)</b>: <b>LIKE %s%</b></li> <li><b>startswith(s)</b>: <b>LIKE s%</b></li> <li><b>endswith(s)</b>: <b>LIKE %s</b></li> <li><b>between(low, high)</b>: <b>BETWEEN low AND high</b></li> <li><b>concat()</b>: <b>||</b></li>
</ul>

<dl> 
<dt><b>alias(alias)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>alias</b> (<i>str</i>) -- Alias for the given column-like object.</dd> 
<dt><b>Returns</b></dt> 
<dd>a <b>Alias</b> object.</dd>
</dl>
<p>Indicate the alias that should be given to the specified column-like object.</p>

<dl> 
<dt><b>cast(as_type)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>as_type</b> (<i>str</i>) -- Type name to cast to.</dd> 
<dt><b>Returns</b></dt> 
<dd>a <b>Cast</b> object.</dd>
</dl>
<p>Create a <b>CAST</b> expression.</p>

<dl> 
<dt><b>asc([collation=None[, nulls=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>collation</b> (<i>str</i>) -- Collation name to use for sorting.</li> <li><b>nulls</b> (<i>str</i>) -- Sort nulls (FIRST or LAST).</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an ascending <b>Ordering</b> object for the column.</dd>
</dl>

<dl> 
<dt><b>desc([collation=None[, nulls=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>collation</b> (<i>str</i>) -- Collation name to use for sorting.</li> <li><b>nulls</b> (<i>str</i>) -- Sort nulls (FIRST or LAST).</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an descending <b>Ordering</b> object for the column.</dd>
</dl>

<dl> 
<dt><b>__invert__()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>a <b>Negated</b> wrapper for the column.</dd>
</dl>
<dl> 
<dt><b>class Column(source, name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>source</b> (<i>Source</i>) -- Source for column.</li> <li><b>name</b> (<i>str</i>) -- Column name.</li>
</ul>
<p>Column on a table or a column returned by a sub-query.</p><dl> 
<dt><b>class Alias(node, alias)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>node</b> (<i>Node</i>) -- a column-like object.</li> <li><b>alias</b> (<i>str</i>) -- alias to assign to column.</li>
</ul>
<p>Create a named alias for the given column-like object.</p> <dl> 
<dt><b>alias([alias=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>alias</b> (<i>str</i>) -- new name (or None) for aliased column.</dd>
</dl>
<p>Create a new <b>Alias</b> for the aliased column-like object. If the new alias is <b>None</b>, then the original column-like object is returned.</p>
<dl> 
<dt><b>class Negated(node)</b></dt> 
<dd>Represents a negated column-like object.</dd>
</dl><dl> 
<dt><b>class Value(value[, converterNone[, unpack=True]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>value</b> -- Python object or scalar value.</li> <li><b>converter</b> -- Function used to convert value into type the database understands.</li> <li><b>unpack</b> (<i>bool</i>) -- Whether lists or tuples should be unpacked into a list of values or treated as-is.</li>
</ul>
<p>Value to be used in a parameterized query. It is the responsibility of the caller to ensure that the value passed in can be adapted to a type the database driver understands.</p><dl> 
<dt><b>AsIs(value)</b></dt> 
<dd>Represents a <b>Value</b> that is treated as-is, and passed directly back to the database driver. This may be useful if you are using database extensions that accept native Python data-types and you do not wish Peewee to impose any handling of the values.</dd>
</dl><dl> 
<dt><b>class Cast(node, cast)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>node</b> -- A column-like object.</li> <li><b>cast</b> (<i>str</i>) -- Type to cast to.</li>
</ul>
<p>Represents a <b>CAST(&lt;node&gt; AS &lt;cast&gt;)</b> expression.</p><dl> 
<dt><b>class Ordering(node, direction[, collation=None[, nulls=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>node</b> -- A column-like object.</li> <li><b>direction</b> (<i>str</i>) -- ASC or DESC</li> <li><b>collation</b> (<i>str</i>) -- Collation name to use for sorting.</li> <li><b>nulls</b> (<i>str</i>) -- Sort nulls (FIRST or LAST).</li>
</ul>
<p>Represent ordering by a column-like object.</p>
<p>Postgresql supports a non-standard clause (&quot;NULLS FIRST/LAST&quot;). Peewee will automatically use an equivalent <b>CASE</b> statement for databases that do not support this (Sqlite / MySQL).</p> <dl> 
<dt><b>collate([collation=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>collation</b> (<i>str</i>) -- Collation name to use for sorting.</dd>
</dl>
<dl> 
<dt><b>Asc(node[, collation=None[, nulls=None]])</b></dt> 
<dd>Short-hand for instantiating an ascending <b>Ordering</b> object.</dd>
</dl><dl> 
<dt><b>Desc(node[, collation=None[, nulls=None]])</b></dt> 
<dd>Short-hand for instantiating an descending <b>Ordering</b> object.</dd>
</dl><dl> 
<dt><b>class Expression(lhs, op, rhs[, flat=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>lhs</b> -- Left-hand side.</li> <li><b>op</b> -- Operation.</li> <li><b>rhs</b> -- Right-hand side.</li> <li><b>flat</b> (<i>bool</i>) -- Whether to wrap expression in parentheses.</li>
</ul>
<p>Represent a binary expression of the form (lhs op rhs), e.g. (foo + 1).</p><dl> 
<dt><b>class Entity(*path)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>path</b> -- Components that make up the dotted-path of the entity name.</dd>
</dl>
<p>Represent a quoted entity in a query, such as a table, column, alias. The name may consist of multiple components, e.g. &quot;a_table&quot;.&quot;column_name&quot;.</p> <dl> 
<dt><b>__getattr__(self, attr)</b></dt> 
<dd>Factory method for creating sub-entities.</dd>
</dl>
<dl> 
<dt><b>class SQL(sql[, params=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>sql</b> (<i>str</i>) -- SQL query string.</li> <li><b>params</b> (<i>tuple</i>) -- Parameters for query (optional).</li>
</ul>
<p>Represent a parameterized SQL query or query-fragment.</p><dl> 
<dt><b>Check(constraint[, name=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>constraint</b> (<i>str</i>) -- Constraint SQL.</li> <li><b>name</b> (<i>str</i>) -- constraint name.</li>
</ul>
<p>Represent a CHECK constraint.</p>
<p><b>Warning:</b></p> <p>MySQL may not support a <b>name</b> parameter when inlining the constraint along with the column definition. The solution is to just put the named <b>Check</b> constraint in the model's <b>Meta.constraints</b> list instead of in the field instances <b>constraints=[...]</b> list.</p><dl> 
<dt><b>class Function(name, arguments[, coerce=True[, python_value=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> (<i>str</i>) -- Function name.</li> <li><b>arguments</b> (<i>tuple</i>) -- Arguments to function.</li> <li><b>coerce</b> (<i>bool</i>) -- Whether to coerce the function result to a particular data-type when reading function return values from the cursor.</li> <li><b>python_value</b> (<i>callable</i>) -- Function to use for converting the return value from the cursor.</li>
</ul>
<p>Represent an arbitrary SQL function call.</p>
<p><b>Note:</b></p> <p>Rather than instantiating this class directly, it is recommended to use the <b>fn</b> helper.</p><p>Example of using <b>fn</b> to call an arbitrary SQL function:</p> 
<pre># Query users and count of tweets authored.
query = (User
         .select(User.username, fn.COUNT(Tweet.id).alias('ct'))
         .join(Tweet, JOIN.LEFT_OUTER, on=(User.id == Tweet.user_id))
         .group_by(User.username)
         .order_by(fn.COUNT(Tweet.id).desc()))
</pre>

<dl> 
<dt><b>over([partition_by=None[, order_by=None[, start=None[, end=None[, window=None[, exclude=None]]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>partition_by</b> (<i>list</i>) -- List of columns to partition by.</li> <li><b>order_by</b> (<i>list</i>) -- List of columns / expressions to order window by.</li> <li><b>start</b> -- A <b>SQL</b> instance or a string expressing the start of the window range.</li> <li><b>end</b> -- A <b>SQL</b> instance or a string expressing the end of the window range.</li> <li><b>frame_type</b> (<i>str</i>) -- <b>Window.RANGE</b>, <b>Window.ROWS</b> or <b>Window.GROUPS</b>.</li> <li><b>window</b> (<i>Window</i>) -- A <b>Window</b> instance.</li> <li><b>exclude</b> -- Frame exclusion, one of <b>Window.CURRENT_ROW</b>, <b>Window.GROUP</b>, <b>Window.TIES</b> or <b>Window.NO_OTHERS</b>.</li>
</ul>
<p><b>Note:</b></p> <p>For an in-depth guide to using window functions with Peewee, see the Window functions section.</p><p>Examples:</p> 
<pre># Using a simple partition on a single column.
query = (Sample
         .select(
            Sample.counter,
            Sample.value,
            fn.AVG(Sample.value).over([Sample.counter]))
         .order_by(Sample.counter))
# Equivalent example Using a Window() instance instead.
window = Window(partition_by=[Sample.counter])
query = (Sample
         .select(
            Sample.counter,
            Sample.value,
            fn.AVG(Sample.value).over(window))
         .window(window)  # Note call to &quot;.window()&quot;
         .order_by(Sample.counter))
# Example using bounded window.
query = (Sample
         .select(Sample.value,
                 fn.SUM(Sample.value).over(
                    partition_by=[Sample.counter],
                    start=Window.CURRENT_ROW,  # current row
                    end=Window.following()))  # unbounded following
         .order_by(Sample.id))
</pre>

<dl> 
<dt><b>filter(where)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>where</b> -- Expression for filtering aggregate.</dd>
</dl>
<p>Add a <b>FILTER (WHERE...)</b> clause to an aggregate function. The where expression is evaluated to determine which rows are fed to the aggregate function. This SQL feature is supported for Postgres and SQLite.</p>

<dl> 
<dt><b>coerce([coerce=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>coerce</b> (<i>bool</i>) -- Whether to attempt to coerce function-call result to a Python data-type.</dd>
</dl>
<p>When coerce is <b>True</b>, the target data-type is inferred using several heuristics. Read the source for <b>BaseModelCursorWrapper._initialize_columns</b> method to see how this works.</p>

<dl> 
<dt><b>python_value([func=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>python_value</b> (<i>callable</i>) -- Function to use for converting the return value from the cursor.</dd>
</dl>
<p>Specify a particular function to use when converting values returned by the database cursor. For example:</p> 
<pre># Get user and a list of their tweet IDs. The tweet IDs are
# returned as a comma-separated string by the db, so we'll split
# the result string and convert the values to python ints.
convert_ids = lambda s: [int(i) for i in (s or '').split(',') if i]
tweet_ids = (fn
             .GROUP_CONCAT(Tweet.id)
             .python_value(convert_ids))
query = (User
         .select(User.username, tweet_ids.alias('tweet_ids'))
         .join(Tweet)
         .group_by(User.username))
for user in query:
    print(user.username, user.tweet_ids)
# e.g.,
# huey [1, 4, 5, 7]
# mickey [2, 3, 6]
# zaizee []
</pre>
<dl> 
<dt><b>fn()</b></dt> 
<dd>The <b>fn()</b> helper is actually an instance of <b>Function</b> that implements a <b>__getattr__</b> hook to provide a nice API for calling SQL functions. <p>To create a node representative of a SQL function call, use the function name as an attribute on <b>fn</b> and then provide the arguments as you would if calling a Python function:</p> </dd>
</dl> 
<pre># List users and the number of tweets they have authored,
# from highest-to-lowest:
sql_count = fn.COUNT(Tweet.id)
query = (User
         .select(User, sql_count.alias('count'))
         .join(Tweet, JOIN.LEFT_OUTER)
         .group_by(User)
         .order_by(sql_count.desc()))
# Get the timestamp of the most recent tweet:
query = Tweet.select(fn.MAX(Tweet.timestamp))
max_timestamp = query.scalar()  # Retrieve scalar result from query.
</pre>
<p>Function calls can, like anything else, be composed and nested:</p> 
<pre># Get users whose username begins with &quot;A&quot; or &quot;a&quot;:
a_users = User.select().where(fn.LOWER(fn.SUBSTR(User.username, 1, 1)) == 'a')
</pre>
<dl> 
<dt><b>class Window([partition_by=None[, order_by=None[, start=None[, end=None[, frame_type=None[, extends=None[, exclude=None[, alias=None]]]]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>partition_by</b> (<i>list</i>) -- List of columns to partition by.</li> <li><b>order_by</b> (<i>list</i>) -- List of columns to order by.</li> <li><b>start</b> -- A <b>SQL</b> instance or a string expressing the start of the window range.</li> <li><b>end</b> -- A <b>SQL</b> instance or a string expressing the end of the window range.</li> <li><b>frame_type</b> (<i>str</i>) -- <b>Window.RANGE</b>, <b>Window.ROWS</b> or <b>Window.GROUPS</b>.</li> <li><b>extends</b> -- A <b>Window</b> definition to extend. Alternately, you may specify the window's alias instead.</li> <li><b>exclude</b> -- Frame exclusion, one of <b>Window.CURRENT_ROW</b>, <b>Window.GROUP</b>, <b>Window.TIES</b> or <b>Window.NO_OTHERS</b>.</li> <li><b>alias</b> (<i>str</i>) -- Alias for the window.</li>
</ul>
<p>Represent a WINDOW clause.</p>
<p><b>Note:</b></p> <p>For an in-depth guide to using window functions with Peewee, see the Window functions section.</p>
<dl> 
<dt><b>RANGE</b></dt> 

</dl>

<dl> 
<dt><b>ROWS</b></dt> 

</dl>

<dl> 
<dt><b>GROUPS</b></dt> 
<dd>Specify the window <b>frame_type</b>. See Frame types: RANGE vs ROWS vs GROUPS.</dd>
</dl>

<dl> 
<dt><b>CURRENT_ROW</b></dt> 
<dd>Reference to current row for use in start/end clause or the frame exclusion parameter.</dd>
</dl>

<dl> 
<dt><b>NO_OTHERS</b></dt> 

</dl>

<dl> 
<dt><b>GROUP</b></dt> 

</dl>

<dl> 
<dt><b>TIES</b></dt> 
<dd>Specify the window frame exclusion parameter.</dd>
</dl>

<dl> 
<dt><b>static preceding([value=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>value</b> -- Number of rows preceding. If <b>None</b> is UNBOUNDED.</dd>
</dl>
<p>Convenience method for generating SQL suitable for passing in as the <b>start</b> parameter for a window range.</p>

<dl> 
<dt><b>static following([value=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>value</b> -- Number of rows following. If <b>None</b> is UNBOUNDED.</dd>
</dl>
<p>Convenience method for generating SQL suitable for passing in as the <b>end</b> parameter for a window range.</p>

<dl> 
<dt><b>as_rows()</b></dt> 

</dl>

<dl> 
<dt><b>as_range()</b></dt> 

</dl>

<dl> 
<dt><b>as_groups()</b></dt> 
<dd>Specify the frame type.</dd>
</dl>

<dl> 
<dt><b>extends([window=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>window</b> (<i>Window</i>) -- A <b>Window</b> definition to extend. Alternately, you may specify the window's alias instead.</dd>
</dl>

<dl> 
<dt><b>exclude([frame_exclusion=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>frame_exclusion</b> -- Frame exclusion, one of <b>Window.CURRENT_ROW</b>, <b>Window.GROUP</b>, <b>Window.TIES</b> or <b>Window.NO_OTHERS</b>.</dd>
</dl>

<dl> 
<dt><b>alias([alias=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>alias</b> (<i>str</i>) -- Alias to use for window.</dd>
</dl>
<dl> 
<dt><b>Case(predicate, expression_tuples[, default=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>predicate</b> -- Predicate for CASE query (optional).</li> <li><b>expression_tuples</b> -- One or more cases to evaluate.</li> <li><b>default</b> -- Default value (optional).</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Representation of CASE statement.</dd>
</dl>
<p>Examples:</p> 
<pre>Number = Table('numbers', ('val',))
num_as_str = Case(Number.val, (
    (1, 'one'),
    (2, 'two'),
    (3, 'three')), 'a lot')
query = Number.select(Number.val, num_as_str.alias('num_str'))
# The above is equivalent to:
# SELECT &quot;val&quot;,
#   CASE &quot;val&quot;
#       WHEN 1 THEN 'one'
#       WHEN 2 THEN 'two'
#       WHEN 3 THEN 'three'
#       ELSE 'a lot' END AS &quot;num_str&quot;
# FROM &quot;numbers&quot;
num_as_str = Case(None, (
    (Number.val == 1, 'one'),
    (Number.val == 2, 'two'),
    (Number.val == 3, 'three')), 'a lot')
query = Number.select(Number.val, num_as_str.alias('num_str'))
# The above is equivalent to:
# SELECT &quot;val&quot;,
#   CASE
#       WHEN &quot;val&quot; = 1 THEN 'one'
#       WHEN &quot;val&quot; = 2 THEN 'two'
#       WHEN &quot;val&quot; = 3 THEN 'three'
#       ELSE 'a lot' END AS &quot;num_str&quot;
# FROM &quot;numbers&quot;
</pre>
<dl> 
<dt><b>class NodeList(nodes[, glue=' '[, parens=False]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>nodes</b> (<i>list</i>) -- Zero or more nodes.</li> <li><b>glue</b> (<i>str</i>) -- How to join the nodes when converting to SQL.</li> <li><b>parens</b> (<i>bool</i>) -- Whether to wrap the resulting SQL in parentheses.</li>
</ul>
<p>Represent a list of nodes, a multi-part clause, a list of parameters, etc.</p><dl> 
<dt><b>CommaNodeList(nodes)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>nodes</b> (<i>list</i>) -- Zero or more nodes.</dd> 
<dt><b>Returns</b></dt> 
<dd>a <b>NodeList</b></dd>
</dl>
<p>Represent a list of nodes joined by commas.</p><dl> 
<dt><b>EnclosedNodeList(nodes)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>nodes</b> (<i>list</i>) -- Zero or more nodes.</dd> 
<dt><b>Returns</b></dt> 
<dd>a <b>NodeList</b></dd>
</dl>
<p>Represent a list of nodes joined by commas and wrapped in parentheses.</p><dl> 
<dt><b>class DQ(**query)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>query</b> -- Arbitrary filter expressions using Django-style lookups.</dd>
</dl>
<p>Represent a composable Django-style filter expression suitable for use with the <b>Model.filter()</b> or <b>ModelSelect.filter()</b> methods.</p><dl> 
<dt><b>class Tuple(*args)</b></dt> 
<dd>Represent a SQL row value &lt;https://www.sqlite.org/rowvalue.html&gt;. Row-values are supported by most databases.</dd>
</dl><dl> 
<dt><b>class OnConflict([action=None[, update=None[, preserve=None[, where=None[, conflict_target=None[, conflict_where=None[, conflict_constraint=None]]]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>action</b> (<i>str</i>) -- Action to take when resolving conflict.</li> <li><b>update</b> -- A dictionary mapping column to new value.</li> <li><b>preserve</b> -- A list of columns whose values should be preserved from the original INSERT. See also <b>EXCLUDED</b>.</li> <li><b>where</b> -- Expression to restrict the conflict resolution.</li> <li><b>conflict_target</b> -- Column(s) that comprise the constraint.</li> <li><b>conflict_where</b> -- Expressions needed to match the constraint target if it is a partial index (index with a WHERE clause).</li> <li><b>conflict_constraint</b> (<i>str</i>) -- Name of constraint to use for conflict resolution. Currently only supported by Postgres.</li>
</ul>
<p>Represent a conflict resolution clause for a data-modification query.</p>
<p>Depending on the database-driver being used, one or more of the above parameters may be required.</p> <dl> 
<dt><b>preserve(*columns)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>columns</b> -- Columns whose values should be preserved.</dd>
</dl>

<dl> 
<dt><b>update([_data=None[, **kwargs]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>_data</b> (<i>dict</i>) -- Dictionary mapping column to new value.</li> <li><b>kwargs</b> -- Dictionary mapping column name to new value.</li>
</ul>
<p>The <b>update()</b> method supports being called with either a dictionary of column-to-value, <b>or</b> keyword arguments representing the same.</p>

<dl> 
<dt><b>where(*expressions)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>expressions</b> -- Expressions that restrict the action of the conflict resolution clause.</dd>
</dl>

<dl> 
<dt><b>conflict_target(*constraints)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>constraints</b> -- Column(s) to use as target for conflict resolution.</dd>
</dl>

<dl> 
<dt><b>conflict_where(*expressions)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>expressions</b> -- Expressions that match the conflict target index, in the case the conflict target is a partial index.</dd>
</dl>

<dl> 
<dt><b>conflict_constraint(constraint)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>constraint</b> (<i>str</i>) -- Name of constraints to use as target for conflict resolution. Currently only supported by Postgres.</dd>
</dl>
<dl> 
<dt><b>class EXCLUDED</b></dt> 
<dd>Helper object that exposes the <b>EXCLUDED</b> namespace that is used with <b>INSERT ... ON CONFLICT</b> to reference values in the conflicting data. This is a &quot;magic&quot; helper, such that one uses it by accessing attributes on it that correspond to a particular column. <p>Example:</p> </dd>
</dl> 
<pre>class KV(Model):
    key = CharField(unique=True)
    value = IntegerField()
# Create one row.
KV.create(key='k1', value=1)
# Demonstrate usage of EXCLUDED.
# Here we will attempt to insert a new value for a given key. If that
# key already exists, then we will update its value with the *sum* of its
# original value and the value we attempted to insert -- provided that
# the new value is larger than the original value.
query = (KV.insert(key='k1', value=10)
         .on_conflict(conflict_target=[KV.key],
                      update={KV.value: KV.value + EXCLUDED.value},
                      where=(EXCLUDED.value &gt; KV.value)))
# Executing the above query will result in the following data being
# present in the &quot;kv&quot; table:
# (key='k1', value=11)
query.execute()
# If we attempted to execute the query *again*, then nothing would be
# updated, as the new value (10) is now less than the value in the
# original row (11).
</pre>
<dl> 
<dt><b>class BaseQuery</b></dt> 
<dd>The parent class from which all other query classes are derived. While you will not deal with <b>BaseQuery</b> directly in your code, it implements some methods that are common across all query types.</dd>
</dl> <dl> 
<dt><b>default_row_type = ROW.DICT</b></dt> 

</dl>

<dl> 
<dt><b>bind([database=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>database</b> (<i>Database</i>) -- Database to execute query against.</dd>
</dl>
<p>Bind the query to the given database for execution.</p>

<dl> 
<dt><b>dicts([as_dict=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>as_dict</b> (<i>bool</i>) -- Specify whether to return rows as dictionaries.</dd>
</dl>
<p>Return rows as dictionaries.</p>

<dl> 
<dt><b>tuples([as_tuples=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>as_tuple</b> (<i>bool</i>) -- Specify whether to return rows as tuples.</dd>
</dl>
<p>Return rows as tuples.</p>

<dl> 
<dt><b>namedtuples([as_namedtuple=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>as_namedtuple</b> (<i>bool</i>) -- Specify whether to return rows as named tuples.</dd>
</dl>
<p>Return rows as named tuples.</p>

<dl> 
<dt><b>objects([constructor=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>constructor</b> -- Function that accepts row dict and returns an arbitrary object.</dd>
</dl>
<p>Return rows as arbitrary objects using the given constructor.</p>

<dl> 
<dt><b>sql()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A 2-tuple consisting of the query's SQL and parameters.</dd>
</dl>

<dl> 
<dt><b>execute(database)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>database</b> (<i>Database</i>) -- Database to execute query against. Not required if query was previously bound to a database.</dd>
</dl>
<p>Execute the query and return result (depends on type of query being executed). For example, select queries the return result will be an iterator over the query results.</p>

<dl> 
<dt><b>iterator([database=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>database</b> (<i>Database</i>) -- Database to execute query against. Not required if query was previously bound to a database.</dd>
</dl>
<p>Execute the query and return an iterator over the result-set. For large result-sets this method is preferable as rows are not cached in-memory during iteration.</p>
<p><b>Note:</b></p> <p>Because rows are not cached, the query may only be iterated over once. Subsequent iterations will return empty result-sets as the cursor will have been consumed.</p><p>Example:</p> 
<pre>query = StatTbl.select().order_by(StatTbl.timestamp).tuples()
for row in query.iterator(db):
    process_row(row)
</pre>

<dl> 
<dt><b>__iter__()</b></dt> 
<dd>Execute the query and return an iterator over the result-set. <p>Unlike <b>iterator()</b>, this method will cause rows to be cached in order to allow efficient iteration, indexing and slicing.</p> </dd>
</dl>

<dl> 
<dt><b>__getitem__(value)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>value</b> -- Either an integer index or a slice.</dd>
</dl>
<p>Retrieve a row or range of rows from the result-set.</p>

<dl> 
<dt><b>__len__()</b></dt> 
<dd>Return the number of rows in the result-set. <p><b>Warning:</b></p> </dd>
</dl> <p>This does not issue a <b>COUNT()</b> query. Instead, the result-set is loaded as it would be during normal iteration, and the length is determined from the size of the result set.</p><dl> 
<dt><b>class RawQuery([sql=None[, params=None[, **kwargs]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>sql</b> (<i>str</i>) -- SQL query.</li> <li><b>params</b> (<i>tuple</i>) -- Parameters (optional).</li>
</ul>
<p>Create a query by directly specifying the SQL to execute.</p><dl> 
<dt><b>class Query([where=None[, order_by=None[, limit=None[, offset=None[, **kwargs]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>where</b> -- Representation of WHERE clause.</li> <li><b>order_by</b> (<i>tuple</i>) -- Columns or values to order by.</li> <li><b>limit</b> (<i>int</i>) -- Value of LIMIT clause.</li> <li><b>offset</b> (<i>int</i>) -- Value of OFFSET clause.</li>
</ul>
<p>Base-class for queries that support method-chaining APIs.</p> <dl> 
<dt><b>with_cte(*cte_list)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>cte_list</b> -- zero or more <b>CTE</b> objects.</dd>
</dl>
<p>Include the given common-table expressions in the query. Any previously specified CTEs will be overwritten. For examples of common-table expressions, see Common Table Expressions.</p>

<dl> 
<dt><b>cte(name[, recursive=False[, columns=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> (<i>str</i>) -- Alias for common table expression.</li> <li><b>recursive</b> (<i>bool</i>) -- Will this be a recursive CTE?</li> <li><b>columns</b> (<i>list</i>) -- List of column names (as strings).</li>
</ul>
<p>Indicate that a query will be used as a common table expression. For example, if we are modelling a category tree and are using a parent-link foreign key, we can retrieve all categories and their absolute depths using a recursive CTE:</p> 
<pre>class Category(Model):
    name = TextField()
    parent = ForeignKeyField('self', backref='children', null=True)
# The base case of our recursive CTE will be categories that are at
# the root level -- in other words, categories without parents.
roots = (Category
         .select(Category.name, Value(0).alias('level'))
         .where(Category.parent.is_null())
         .cte(name='roots', recursive=True))
# The recursive term will select the category name and increment
# the depth, joining on the base term so that the recursive term
# consists of all children of the base category.
RTerm = Category.alias()
recursive = (RTerm
             .select(RTerm.name, (roots.c.level + 1).alias('level'))
             .join(roots, on=(RTerm.parent == roots.c.id)))
# Express &lt;base term&gt; UNION ALL &lt;recursive term&gt;.
cte = roots.union_all(recursive)
# Select name and level from the recursive CTE.
query = (cte
         .select_from(cte.c.name, cte.c.level)
         .order_by(cte.c.name))
for category in query:
    print(category.name, category.level)
</pre>
<p>For more examples of CTEs, see Common Table Expressions.</p>

<dl> 
<dt><b>where(*expressions)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>expressions</b> -- zero or more expressions to include in the WHERE clause.</dd>
</dl>
<p>Include the given expressions in the WHERE clause of the query. The expressions will be AND-ed together with any previously-specified WHERE expressions.</p>
<p>Example selection users where the username is equal to 'somebody':</p> 
<pre>sq = User.select().where(User.username == 'somebody')
</pre>
<p>Example selecting tweets made by users who are either editors or administrators:</p> 
<pre>sq = Tweet.select().join(User).where(
    (User.is_editor == True) |
    (User.is_admin == True))
</pre>
<p>Example of deleting tweets by users who are no longer active:</p> 
<pre>inactive_users = User.select().where(User.active == False)
dq = (Tweet
      .delete()
      .where(Tweet.user.in_(inactive_users)))
dq.execute()  # Return number of tweets deleted.
</pre>
<p><b>Note:</b></p> <p><b>where()</b> calls are chainable. Multiple calls will be &quot;AND&quot;-ed together.</p>
<dl> 
<dt><b>orwhere(*expressions)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>expressions</b> -- zero or more expressions to include in the WHERE clause.</dd>
</dl>
<p>Include the given expressions in the WHERE clause of the query. This method is the same as the <b>Query.where()</b> method, except that the expressions will be OR-ed together with any previously-specified WHERE expressions.</p>

<dl> 
<dt><b>order_by(*values)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>values</b> -- zero or more Column-like objects to order by.</dd>
</dl>
<p>Define the ORDER BY clause. Any previously-specified values will be overwritten.</p>

<dl> 
<dt><b>order_by_extend(*values)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>values</b> -- zero or more Column-like objects to order by.</dd>
</dl>
<p>Extend any previously-specified ORDER BY clause with the given values.</p>

<dl> 
<dt><b>limit([value=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>value</b> (<i>int</i>) -- specify value for LIMIT clause.</dd>
</dl>

<dl> 
<dt><b>offset([value=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>value</b> (<i>int</i>) -- specify value for OFFSET clause.</dd>
</dl>

<dl> 
<dt><b>paginate(page[, paginate_by=20])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>page</b> (<i>int</i>) -- Page number of results (starting from 1).</li> <li><b>paginate_by</b> (<i>int</i>) -- Rows-per-page.</li>
</ul>
<p>Convenience method for specifying the LIMIT and OFFSET in a more intuitive way.</p>
<p>This feature is designed with web-site pagination in mind, so the first page starts with <b>page=1</b>.</p>
<dl> 
<dt><b>class SelectQuery</b></dt> 
<dd>Select query helper-class that implements operator-overloads for creating compound queries.</dd>
</dl> <dl> 
<dt><b>select_from(*columns)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>columns</b> -- one or more columns to select from the inner query.</dd> 
<dt><b>Returns</b></dt> 
<dd>a new query that wraps the calling query.</dd>
</dl>
<p>Create a new query that wraps the current (calling) query. For example, suppose you have a simple <b>UNION</b> query, and need to apply an aggregation on the union result-set. To do this, you need to write something like:</p> 
<pre>SELECT &quot;u&quot;.&quot;owner&quot;, COUNT(&quot;u&quot;.&quot;id&quot;) AS &quot;ct&quot;
FROM (
    SELECT &quot;id&quot;, &quot;owner&quot;, ... FROM &quot;cars&quot;
    UNION
    SELECT &quot;id&quot;, &quot;owner&quot;, ... FROM &quot;motorcycles&quot;
    UNION
    SELECT &quot;id&quot;, &quot;owner&quot;, ... FROM &quot;boats&quot;) AS &quot;u&quot;
GROUP BY &quot;u&quot;.&quot;owner&quot;
</pre>
<p>The <b>select_from()</b> method is designed to simplify constructing this type of query.</p>
<p>Example peewee code:</p> 
<pre>class Car(Model):
    owner = ForeignKeyField(Owner, backref='cars')
    # ... car-specific fields, etc ...
class Motorcycle(Model):
    owner = ForeignKeyField(Owner, backref='motorcycles')
    # ... motorcycle-specific fields, etc ...
class Boat(Model):
    owner = ForeignKeyField(Owner, backref='boats')
    # ... boat-specific fields, etc ...
cars = Car.select(Car.owner)
motorcycles = Motorcycle.select(Motorcycle.owner)
boats = Boat.select(Boat.owner)
union = cars | motorcycles | boats
query = (union
         .select_from(union.c.owner, fn.COUNT(union.c.id))
         .group_by(union.c.owner))
</pre>

<dl> 
<dt><b>union_all(dest)</b></dt> 
<dd>Create a UNION ALL query with <b>dest</b>.</dd>
</dl>

<dl> 
<dt><b>__add__(dest)</b></dt> 
<dd>Create a UNION ALL query with <b>dest</b>.</dd>
</dl>

<dl> 
<dt><b>union(dest)</b></dt> 
<dd>Create a UNION query with <b>dest</b>.</dd>
</dl>

<dl> 
<dt><b>__or__(dest)</b></dt> 
<dd>Create a UNION query with <b>dest</b>.</dd>
</dl>

<dl> 
<dt><b>intersect(dest)</b></dt> 
<dd>Create an INTERSECT query with <b>dest</b>.</dd>
</dl>

<dl> 
<dt><b>__and__(dest)</b></dt> 
<dd>Create an INTERSECT query with <b>dest</b>.</dd>
</dl>

<dl> 
<dt><b>except_(dest)</b></dt> 
<dd>Create an EXCEPT query with <b>dest</b>. Note that the method name has a trailing &quot;_&quot; character since <b>except</b> is a Python reserved word.</dd>
</dl>

<dl> 
<dt><b>__sub__(dest)</b></dt> 
<dd>Create an EXCEPT query with <b>dest</b>.</dd>
</dl>
<dl> 
<dt><b>class SelectBase</b></dt> 
<dd>Base-class for <b>Select</b> and <b>CompoundSelect</b> queries.</dd>
</dl> <dl> 
<dt><b>peek(database[, n=1])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> (<i>Database</i>) -- database to execute query against.</li> <li><b>n</b> (<i>int</i>) -- Number of rows to return.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A single row if n = 1, else a list of rows.</dd>
</dl>
<p>Execute the query and return the given number of rows from the start of the cursor. This function may be called multiple times safely, and will always return the first N rows of results.</p>

<dl> 
<dt><b>first(database[, n=1])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> (<i>Database</i>) -- database to execute query against.</li> <li><b>n</b> (<i>int</i>) -- Number of rows to return.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A single row if n = 1, else a list of rows.</dd>
</dl>
<p>Like the <b>peek()</b> method, except a <b>LIMIT</b> is applied to the query to ensure that only <b>n</b> rows are returned. Multiple calls for the same value of <b>n</b> will not result in multiple executions.</p>
<p>The query is altered in-place so it is not possible to call <b>first()</b> and then later iterate over the full result-set using the same query object. Again, this is done to ensure that multiple calls to <b>first()</b> will not result in multiple query executions.</p>

<dl> 
<dt><b>scalar(database[, as_tuple=False[, as_dict=False]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> (<i>Database</i>) -- database to execute query against.</li> <li><b>as_tuple</b> (<i>bool</i>) -- Return the result as a tuple?</li> <li><b>as_dict</b> (<i>bool</i>) -- Return the result as a dict?</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Single scalar value. If <b>as_tuple = True</b>, a row tuple is returned. If <b>as_dict = True</b>, a row dict is returned.</dd>
</dl>
<p>Return a scalar value from the first row of results. If multiple scalar values are anticipated (e.g. multiple aggregations in a single query) then you may specify <b>as_tuple=True</b> to get the row tuple.</p>
<p>Example:</p> 
<pre>query = Note.select(fn.MAX(Note.timestamp))
max_ts = query.scalar(db)
query = Note.select(fn.MAX(Note.timestamp), fn.COUNT(Note.id))
max_ts, n_notes = query.scalar(db, as_tuple=True)
query = Note.select(fn.COUNT(Note.id).alias('count'))
assert query.scalar(db, as_dict=True) == {'count': 123}
</pre>

<dl> 
<dt><b>count(database[, clear_limit=False])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> (<i>Database</i>) -- database to execute query against.</li> <li><b>clear_limit</b> (<i>bool</i>) -- Clear any LIMIT clause when counting.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Number of rows in the query result-set.</dd>
</dl>
<p>Return number of rows in the query result-set.</p>
<p>Implemented by running SELECT COUNT(1) FROM (&lt;current query&gt;).</p>

<dl> 
<dt><b>exists(database)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>database</b> (<i>Database</i>) -- database to execute query against.</dd> 
<dt><b>Returns</b></dt> 
<dd>Whether any results exist for the current query.</dd>
</dl>
<p>Return a boolean indicating whether the current query has any results.</p>

<dl> 
<dt><b>get(database)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>database</b> (<i>Database</i>) -- database to execute query against.</dd> 
<dt><b>Returns</b></dt> 
<dd>A single row from the database or <b>None</b>.</dd>
</dl>
<p>Execute the query and return the first row, if it exists. Multiple calls will result in multiple queries being executed.</p>
<dl> 
<dt><b>class CompoundSelectQuery(lhs, op, rhs)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>lhs</b> (<i>SelectBase</i>) -- A Select or CompoundSelect query.</li> <li><b>op</b> (<i>str</i>) -- Operation (e.g. UNION, INTERSECT, EXCEPT).</li> <li><b>rhs</b> (<i>SelectBase</i>) -- A Select or CompoundSelect query.</li>
</ul>
<p>Class representing a compound SELECT query.</p><dl> 
<dt><b>class Select([from_list=None[, columns=None[, group_by=None[, having=None[, distinct=None[, windows=None[, for_update=None[, for_update_of=None[, for_update_nowait=None[, **kwargs]]]]]]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>from_list</b> (<i>list</i>) -- List of sources for FROM clause.</li> <li><b>columns</b> (<i>list</i>) -- Columns or values to select.</li> <li><b>group_by</b> (<i>list</i>) -- List of columns or values to group by.</li> <li><b>having</b> (<i>Expression</i>) -- Expression for HAVING clause.</li> <li><b>distinct</b> -- Either a boolean or a list of column-like objects.</li> <li><b>windows</b> (<i>list</i>) -- List of <b>Window</b> clauses.</li> <li><b>for_update</b> -- Boolean or str indicating if SELECT...FOR UPDATE.</li> <li><b>for_update_of</b> -- One or more tables for FOR UPDATE OF clause.</li> <li><b>for_update_nowait</b> (<i>bool</i>) -- Specify NOWAIT locking.</li>
</ul>
<p>Class representing a SELECT query.</p>
<p><b>Note:</b></p> <p>Rather than instantiating this directly, most-commonly you will use a factory method like <b>Table.select()</b> or <b>Model.select()</b>.</p><p>Methods on the select query can be chained together.</p>
<p>Example selecting some user instances from the database. Only the <b>id</b> and <b>username</b> columns are selected. When iterated, will return instances of the <b>User</b> model:</p> 
<pre>query = User.select(User.id, User.username)
for user in query:
    print(user.username)
</pre>
<p>Example selecting users and additionally the number of tweets made by the user. The <b>User</b> instances returned will have an additional attribute, 'count', that corresponds to the number of tweets made:</p> 
<pre>query = (User
         .select(User, fn.COUNT(Tweet.id).alias('count'))
         .join(Tweet, JOIN.LEFT_OUTER)
         .group_by(User))
for user in query:
    print(user.username, 'has tweeted', user.count, 'times')
</pre>
<p><b>Note:</b></p> <p>While it is possible to instantiate <b>Select</b> directly, more commonly you will build the query using the method-chaining APIs.</p>
<dl> 
<dt><b>columns(*columns)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>columns</b> -- Zero or more column-like objects to SELECT.</dd>
</dl>
<p>Specify which columns or column-like values to SELECT.</p>

<dl> 
<dt><b>select(*columns)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>columns</b> -- Zero or more column-like objects to SELECT.</dd>
</dl>
<p>Same as <b>Select.columns()</b>, provided for backwards-compatibility.</p>

<dl> 
<dt><b>select_extend(*columns)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>columns</b> -- Zero or more column-like objects to SELECT.</dd>
</dl>
<p>Extend the current selection with the given columns.</p>
<p>Example:</p> 
<pre>def get_users(with_count=False):
    query = User.select()
    if with_count:
        query = (query
                 .select_extend(fn.COUNT(Tweet.id).alias('count'))
                 .join(Tweet, JOIN.LEFT_OUTER)
                 .group_by(User))
    return query
</pre>

<dl> 
<dt><b>from_(*sources)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>sources</b> -- Zero or more sources for the FROM clause.</dd>
</dl>
<p>Specify which table-like objects should be used in the FROM clause.</p> 
<pre>User = Table('users')
Tweet = Table('tweets')
query = (User
         .select(User.c.username, Tweet.c.content)
         .from_(User, Tweet)
         .where(User.c.id == Tweet.c.user_id))
for row in query.execute(db):
    print(row['username'], '-&gt;', row['content'])
</pre>

<dl> 
<dt><b>join(dest[, join_type='INNER'[, on=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>dest</b> -- A table or table-like object.</li> <li><b>join_type</b> (<i>str</i>) -- Type of JOIN, default is &quot;INNER&quot;.</li> <li><b>on</b> (<i>Expression</i>) -- Join predicate.</li>
</ul>
<p>Join type may be one of:</p> <ul> <li><b>JOIN.INNER</b></li> <li><b>JOIN.LEFT_OUTER</b></li> <li><b>JOIN.RIGHT_OUTER</b></li> <li><b>JOIN.FULL</b></li> <li><b>JOIN.FULL_OUTER</b></li> <li><b>JOIN.CROSS</b></li>
</ul>
<p>Express a JOIN:</p> 
<pre>User = Table('users', ('id', 'username'))
Note = Table('notes', ('id', 'user_id', 'content'))
query = (Note
         .select(Note.content, User.username)
         .join(User, on=(Note.user_id == User.id)))
</pre>

<dl> 
<dt><b>group_by(*columns)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>values</b> -- zero or more Column-like objects to group by.</dd>
</dl>
<p>Define the GROUP BY clause. Any previously-specified values will be overwritten.</p>
<p>Additionally, to specify all columns on a given table, you can pass the table/model object in place of the individual columns.</p>
<p>Example:</p> 
<pre>query = (User
         .select(User, fn.Count(Tweet.id).alias('count'))
         .join(Tweet)
         .group_by(User))
</pre>

<dl> 
<dt><b>group_by_extend(*columns)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>values</b> -- zero or more Column-like objects to group by.</dd>
</dl>
<p>Extend the GROUP BY clause with the given columns.</p>

<dl> 
<dt><b>having(*expressions)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>expressions</b> -- zero or more expressions to include in the HAVING clause.</dd>
</dl>
<p>Include the given expressions in the HAVING clause of the query. The expressions will be AND-ed together with any previously-specified HAVING expressions.</p>

<dl> 
<dt><b>distinct(*columns)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>columns</b> -- Zero or more column-like objects.</dd>
</dl>
<p>Indicate whether this query should use a DISTINCT clause. By specifying a single value of <b>True</b> the query will use a simple SELECT DISTINCT. Specifying one or more columns will result in a SELECT DISTINCT ON.</p>

<dl> 
<dt><b>window(*windows)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>windows</b> -- zero or more <b>Window</b> objects.</dd>
</dl>
<p>Define the WINDOW clause. Any previously-specified values will be overwritten.</p>
<p>Example:</p> 
<pre># Equivalent example Using a Window() instance instead.
window = Window(partition_by=[Sample.counter])
query = (Sample
         .select(
            Sample.counter,
            Sample.value,
            fn.AVG(Sample.value).over(window))
         .window(window)  # Note call to &quot;.window()&quot;
         .order_by(Sample.counter))
</pre>

<dl> 
<dt><b>for_update([for_update=True[, of=None[, nowait=None]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>for_update</b> -- Either a boolean or a string indicating the desired expression, e.g. &quot;FOR SHARE&quot;.</li> <li><b>of</b> -- One or more models to restrict locking to.</li> <li><b>nowait</b> (<i>bool</i>) -- Specify NOWAIT option when locking.</li>
</ul>
<dl> 
<dt><b>class _WriteQuery(table[, returning=None[, **kwargs]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>Table</i>) -- Table to write to.</li> <li><b>returning</b> (<i>list</i>) -- List of columns for RETURNING clause.</li>
</ul>
<p>Base-class for write queries.</p> <dl> 
<dt><b>returning(*returning)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>returning</b> -- Zero or more column-like objects for RETURNING clause</dd>
</dl>
<p>Specify the RETURNING clause of query (if supported by your database).</p> 
<pre>query = (User
         .insert_many([{'username': 'foo'},
                       {'username': 'bar'},
                       {'username': 'baz'}])
         .returning(User.id, User.username)
         .namedtuples())
data = query.execute()
for row in data:
    print('added:', row.username, 'with id=', row.id)
</pre>
<dl> 
<dt><b>class Update(table[, update=None[, **kwargs]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>Table</i>) -- Table to update.</li> <li><b>update</b> (<i>dict</i>) -- Data to update.</li>
</ul>
<p>Class representing an UPDATE query.</p>
<p>Example:</p> 
<pre>PageView = Table('page_views')
query = (PageView
         .update({PageView.c.page_views: PageView.c.page_views + 1})
         .where(PageView.c.url == url))
query.execute(database)
</pre>

<dl> 
<dt><b>from_(*sources)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>sources</b> (<i>Source</i>) -- one or more <b>Table</b>, <b>Model</b>, query, or <b>ValuesList</b> to join with.</dd>
</dl>
<p>Specify additional tables to join with using the UPDATE ... FROM syntax, which is supported by Postgres. The Postgres documentation &lt;https://www.postgresql.org/docs/10/static/sql-update.html#id-1.9.3.176.8&gt; provides additional detail, but to summarize:</p> <p>When a <b>FROM</b> clause is present, what essentially happens is that the target table is joined to the tables mentioned in the from_list, and each output row of the join represents an update operation for the target table. When using <b>FROM</b> you should ensure that the join produces at most one output row for each row to be modified.</p><p>Example:</p> 
<pre># Update multiple users in a single query.
data = [('huey', True),
        ('mickey', False),
        ('zaizee', True)]
vl = ValuesList(data, columns=('username', 'is_admin'), alias='vl')
# Here we'll update the &quot;is_admin&quot; status of the above users,
# &quot;joining&quot; the VALUES() on the &quot;username&quot; column.
query = (User
         .update(is_admin=vl.c.is_admin)
         .from_(vl)
         .where(User.username == vl.c.username))
</pre>
<p>The above query produces the following SQL:</p> 
<pre>UPDATE &quot;users&quot; SET &quot;is_admin&quot; = &quot;vl&quot;.&quot;is_admin&quot;
FROM (
    VALUES ('huey', t), ('mickey', f), ('zaizee', t))
    AS &quot;vl&quot;(&quot;username&quot;, &quot;is_admin&quot;)
WHERE (&quot;users&quot;.&quot;username&quot; = &quot;vl&quot;.&quot;username&quot;)
</pre>
<dl> 
<dt><b>class Insert(table[, insert=None[, columns=None[, on_conflict=None[, **kwargs]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>Table</i>) -- Table to INSERT data into.</li> <li><b>insert</b> -- Either a dict, a list, or a query.</li> <li><b>columns</b> (<i>list</i>) -- List of columns when <b>insert</b> is a list or query.</li> <li><b>on_conflict</b> -- Conflict resolution strategy.</li>
</ul>
<p>Class representing an INSERT query.</p> <dl> 
<dt><b>as_rowcount([as_rowcount=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>as_rowcount</b> (<i>bool</i>) -- Whether to return the modified row count (as opposed to the last-inserted row id).</dd>
</dl>
<p>By default, on databases that do <i>not</i> use RETURNING automatically (currently Sqlite and MySQL), Peewee versions 3.12 through 3.14.10 would return the modified row-count when executing a bulk insert. This change has been reverted so that bulk-inserts will, by default, return the value of <b>cursor.lastrowid</b>.</p>
<p>If you prefer to receive the inserted row-count, then specify <b>as_rowcount()</b>:</p> 
<pre>db = MySQLDatabase(...)
query = User.insert_many([...])
# By default, the last rowid is returned:
#last_id = query.execute()
# To get the modified row-count:
rowcount = query.as_rowcount().execute()
</pre>

<dl> 
<dt><b>on_conflict_ignore([ignore=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ignore</b> (<i>bool</i>) -- Whether to add ON CONFLICT IGNORE clause.</dd>
</dl>
<p>Specify IGNORE conflict resolution strategy.</p>

<dl> 
<dt><b>on_conflict_replace([replace=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>replace</b> (<i>bool</i>) -- Whether to add ON CONFLICT REPLACE clause.</dd>
</dl>
<p>Specify REPLACE conflict resolution strategy.</p>

<dl> 
<dt><b>on_conflict([action=None[, update=None[, preserve=None[, where=None[, conflict_target=None[, conflict_where=None[, conflict_constraint=None]]]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>action</b> (<i>str</i>) -- Action to take when resolving conflict. If blank, action is assumed to be &quot;update&quot;.</li> <li><b>update</b> -- A dictionary mapping column to new value.</li> <li><b>preserve</b> -- A list of columns whose values should be preserved from the original INSERT.</li> <li><b>where</b> -- Expression to restrict the conflict resolution.</li> <li><b>conflict_target</b> -- Column(s) that comprise the constraint.</li> <li><b>conflict_where</b> -- Expressions needed to match the constraint target if it is a partial index (index with a WHERE clause).</li> <li><b>conflict_constraint</b> (<i>str</i>) -- Name of constraint to use for conflict resolution. Currently only supported by Postgres.</li>
</ul>
<p>Specify the parameters for an <b>OnConflict</b> clause to use for conflict resolution.</p>
<p>Examples:</p> 
<pre>class User(Model):
    username = TextField(unique=True)
    last_login = DateTimeField(null=True)
    login_count = IntegerField()
def log_user_in(username):
    now = datetime.datetime.now()
    # INSERT a new row for the user with the current timestamp and
    # login count set to 1. If the user already exists, then we
    # will preserve the last_login value from the &quot;insert()&quot; clause
    # and atomically increment the login-count.
    userid = (User
              .insert(username=username, last_login=now, login_count=1)
              .on_conflict(
                  conflict_target=[User.username],
                  preserve=[User.last_login],
                  update={User.login_count: User.login_count + 1})
              .execute())
    return userid
</pre>
<p>Example using the special <b>EXCLUDED</b> namespace:</p> 
<pre>class KV(Model):
    key = CharField(unique=True)
    value = IntegerField()
# Create one row.
KV.create(key='k1', value=1)
# Demonstrate usage of EXCLUDED.
# Here we will attempt to insert a new value for a given key. If that
# key already exists, then we will update its value with the *sum* of its
# original value and the value we attempted to insert -- provided that
# the new value is larger than the original value.
query = (KV.insert(key='k1', value=10)
         .on_conflict(conflict_target=[KV.key],
                      update={KV.value: KV.value + EXCLUDED.value},
                      where=(EXCLUDED.value &gt; KV.value)))
# Executing the above query will result in the following data being
# present in the &quot;kv&quot; table:
# (key='k1', value=11)
query.execute()
# If we attempted to execute the query *again*, then nothing would be
# updated, as the new value (10) is now less than the value in the
# original row (11).
</pre>
<dl> 
<dt><b>class Delete</b></dt> 
<dd>Class representing a DELETE query.</dd>
</dl><dl> 
<dt><b>class Index(name, table, expressions[, unique=False[, safe=False[, where=None[, using=None]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>name</b> (<i>str</i>) -- Index name.</li> <li><b>table</b> (<i>Table</i>) -- Table to create index on.</li> <li><b>expressions</b> -- List of columns to index on (or expressions).</li> <li><b>unique</b> (<i>bool</i>) -- Whether index is UNIQUE.</li> <li><b>safe</b> (<i>bool</i>) -- Whether to add IF NOT EXISTS clause.</li> <li><b>where</b> (<i>Expression</i>) -- Optional WHERE clause for index.</li> <li><b>using</b> (<i>str</i>) -- Index algorithm.</li>
</ul>

<dl> 
<dt><b>safe([_safe=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>_safe</b> (<i>bool</i>) -- Whether to add IF NOT EXISTS clause.</dd>
</dl>

<dl> 
<dt><b>where(*expressions)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>expressions</b> -- zero or more expressions to include in the WHERE clause.</dd>
</dl>
<p>Include the given expressions in the WHERE clause of the index. The expressions will be AND-ed together with any previously-specified WHERE expressions.</p>

<dl> 
<dt><b>using([_using=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>_using</b> (<i>str</i>) -- Specify index algorithm for USING clause.</dd>
</dl>
<dl> 
<dt><b>class ModelIndex(model, fields[, unique=False[, safe=True[, where=None[, using=None[, name=None]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>model</b> (<i>Model</i>) -- Model class to create index on.</li> <li><b>fields</b> (<i>list</i>) -- Fields to index.</li> <li><b>unique</b> (<i>bool</i>) -- Whether index is UNIQUE.</li> <li><b>safe</b> (<i>bool</i>) -- Whether to add IF NOT EXISTS clause.</li> <li><b>where</b> (<i>Expression</i>) -- Optional WHERE clause for index.</li> <li><b>using</b> (<i>str</i>) -- Index algorithm or type, e.g. 'BRIN', 'GiST' or 'GIN'.</li> <li><b>name</b> (<i>str</i>) -- Optional index name.</li>
</ul>
<p>Expressive method for declaring an index on a model.</p>
<p>Examples:</p> 
<pre>class Article(Model):
    name = TextField()
    timestamp = TimestampField()
    status = IntegerField()
    flags = BitField()
    is_sticky = flags.flag(1)
    is_favorite = flags.flag(2)
# CREATE INDEX ... ON &quot;article&quot; (&quot;name&quot;, &quot;timestamp&quot;)
idx = ModelIndex(Article, (Article.name, Article.timestamp))
# CREATE INDEX ... ON &quot;article&quot; (&quot;name&quot;, &quot;timestamp&quot;) WHERE &quot;status&quot; = 1
idx = idx.where(Article.status == 1)
# CREATE UNIQUE INDEX ... ON &quot;article&quot; (&quot;timestamp&quot; DESC, &quot;flags&quot; &amp; 2) WHERE &quot;status&quot; = 1
idx = ModelIndex(
    Article,
    (Article.timestamp.desc(), Article.flags.bin_and(2)),
    unique = True).where(Article.status == 1)
</pre>
<p>You can also use <b>Model.index()</b>:</p> 
<pre>idx = Article.index(Article.name, Article.timestamp).where(Article.status == 1)
</pre>
<p>To add an index to a model definition use <b>Model.add_index()</b>:</p> 
<pre>idx = Article.index(Article.name, Article.timestamp).where(Article.status == 1)
# Add above index definition to the model definition. When you call
# Article.create_table() (or database.create_tables([Article])), the
# index will be created.
Article.add_index(idx)
</pre>
<h3>Fields</h3> <dl> 
<dt><b>class Field([null=False[, index=False[, unique=False[, column_name=None[, default=None[, primary_key=False[, constraints=None[, sequence=None[, collation=None[, unindexed=False[, choices=None[, help_text=None[, verbose_name=None[, index_type=None]]]]]]]]]]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>null</b> (<i>bool</i>) -- Field allows NULLs.</li> <li><b>index</b> (<i>bool</i>) -- Create an index on field.</li> <li><b>unique</b> (<i>bool</i>) -- Create a unique index on field.</li> <li><b>column_name</b> (<i>str</i>) -- Specify column name for field.</li> <li><b>default</b> -- Default value (enforced in Python, not on server).</li> <li><b>primary_key</b> (<i>bool</i>) -- Field is the primary key.</li> <li><b>constraints</b> (<i>list</i>) -- List of constraints to apply to column, for example: <b>[Check('price &gt; 0')]</b>.</li> <li><b>sequence</b> (<i>str</i>) -- Sequence name for field.</li> <li><b>collation</b> (<i>str</i>) -- Collation name for field.</li> <li><b>unindexed</b> (<i>bool</i>) -- Declare field UNINDEXED (sqlite only).</li> <li><b>choices</b> (<i>list</i>) -- An iterable of 2-tuples mapping column values to display labels. Used for metadata purposes only, to help when displaying a dropdown of choices for field values, for example.</li> <li><b>help_text</b> (<i>str</i>) -- Help-text for field, metadata purposes only.</li> <li><b>verbose_name</b> (<i>str</i>) -- Verbose name for field, metadata purposes only.</li> <li><b>index_type</b> (<i>str</i>) -- Specify index type (postgres only), e.g. 'BRIN'.</li>
</ul>
<p>Fields on a <b>Model</b> are analogous to columns on a table.</p> <dl> 
<dt><b>field_type = '&lt;some field type&gt;'</b></dt> 
<dd>Attribute used to map this field to a column type, e.g. &quot;INT&quot;. See the <b>FIELD</b> object in the source for more information.</dd>
</dl>

<dl> 
<dt><b>column</b></dt> 
<dd>Retrieve a reference to the underlying <b>Column</b> object.</dd>
</dl>

<dl> 
<dt><b>model</b></dt> 
<dd>The model the field is bound to.</dd>
</dl>

<dl> 
<dt><b>name</b></dt> 
<dd>The name of the field.</dd>
</dl>

<dl> 
<dt><b>db_value(value)</b></dt> 
<dd>Coerce a Python value into a value suitable for storage in the database. Sub-classes operating on special data-types will most likely want to override this method.</dd>
</dl>

<dl> 
<dt><b>python_value(value)</b></dt> 
<dd>Coerce a value from the database into a Python object. Sub-classes operating on special data-types will most likely want to override this method.</dd>
</dl>

<dl> 
<dt><b>coerce(value)</b></dt> 
<dd>This method is a shorthand that is used, by default, by both <b>db_value()</b> and <b>python_value()</b>.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>value</b> -- arbitrary data from app or backend</dd> 
<dt><b>Return type</b></dt> 
<dd>python data type</dd>
</dl>
<dl> 
<dt><b>class IntegerField</b></dt> 
<dd>Field class for storing integers.</dd>
</dl><dl> 
<dt><b>class BigIntegerField</b></dt> 
<dd>Field class for storing big integers (if supported by database).</dd>
</dl><dl> 
<dt><b>class SmallIntegerField</b></dt> 
<dd>Field class for storing small integers (if supported by database).</dd>
</dl><dl> 
<dt><b>class AutoField</b></dt> 
<dd>Field class for storing auto-incrementing primary keys. <p><b>Note:</b></p> </dd>
</dl> <p>In SQLite, for performance reasons, the default primary key type simply uses the max existing value + 1 for new values, as opposed to the max ever value + 1. This means deleted records can have their primary keys reused. In conjunction with SQLite having foreign keys disabled by default (meaning ON DELETE is ignored, even if you specify it explicitly), this can lead to surprising and dangerous behaviour. To avoid this, you may want to use one or both of <b>AutoIncrementField</b> and <b>pragmas=[('foreign_keys', 'on')]</b> when you instantiate <b>SqliteDatabase</b>.</p><dl> 
<dt><b>class BigAutoField</b></dt> 
<dd>Field class for storing auto-incrementing primary keys using 64-bits.</dd>
</dl><dl> 
<dt><b>class IdentityField([generate_always=False])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>generate_always</b> (<i>bool</i>) -- if specified, then the identity will always be generated (and specifying the value explicitly during INSERT will raise a programming error). Otherwise, the identity value is only generated as-needed.</dd>
</dl>
<p>Field class for storing auto-incrementing primary keys using the new Postgres 10 <i>IDENTITY</i> column type. The column definition ends up looking like this:</p> 
<pre>id = IdentityField()
# &quot;id&quot; INT GENERATED BY DEFAULT AS IDENTITY NOT NULL PRIMARY KEY
</pre>
<p><b>Attention:</b></p> <p>Only supported by Postgres 10.0 and newer.</p><dl> 
<dt><b>class FloatField</b></dt> 
<dd>Field class for storing floating-point numbers.</dd>
</dl><dl> 
<dt><b>class DoubleField</b></dt> 
<dd>Field class for storing double-precision floating-point numbers.</dd>
</dl><dl> 
<dt><b>class DecimalField([max_digits=10[, decimal_places=5[, auto_round=False[, rounding=None[, **kwargs]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>max_digits</b> (<i>int</i>) -- Maximum digits to store.</li> <li><b>decimal_places</b> (<i>int</i>) -- Maximum precision.</li> <li><b>auto_round</b> (<i>bool</i>) -- Automatically round values.</li> <li><b>rounding</b> -- <p>Defaults to <b>decimal.DefaultContext.rounding</b>.</p> <p>Field class for storing decimal numbers. Values are represented as <b>decimal.Decimal</b> objects.</p>  </li>
</ul>
<dl> 
<dt><b>class CharField([max_length=255])</b></dt> 
<dd>Field class for storing strings. <p><b>Note:</b></p> </dd>
</dl> <p>Values that exceed length are not truncated automatically.</p><dl> 
<dt><b>class FixedCharField</b></dt> 
<dd>Field class for storing fixed-length strings. <p><b>Note:</b></p> </dd>
</dl> <p>Values that exceed length are not truncated automatically.</p><dl> 
<dt><b>class TextField</b></dt> 
<dd>Field class for storing text.</dd>
</dl><dl> 
<dt><b>class BlobField</b></dt> 
<dd>Field class for storing binary data.</dd>
</dl><dl> 
<dt><b>class BitField</b></dt> 
<dd>Field class for storing options in a 64-bit integer column. <p>Usage:</p> </dd>
</dl> 
<pre>class Post(Model):
    content = TextField()
    flags = BitField()
    is_favorite = flags.flag(1)
    is_sticky = flags.flag(2)
    is_minimized = flags.flag(4)
    is_deleted = flags.flag(8)
&gt;&gt;&gt; p = Post()
&gt;&gt;&gt; p.is_sticky = True
&gt;&gt;&gt; p.is_minimized = True
&gt;&gt;&gt; print(p.flags)  # Prints 4 | 2 --&gt; &quot;6&quot;
6
&gt;&gt;&gt; p.is_favorite
False
&gt;&gt;&gt; p.is_sticky
True
</pre>
<p>We can use the flags on the Post class to build expressions in queries as well:</p> 
<pre># Generates a WHERE clause that looks like:
# WHERE (post.flags &amp; 1 != 0)
query = Post.select().where(Post.is_favorite)
# Query for sticky + favorite posts:
query = Post.select().where(Post.is_sticky &amp; Post.is_favorite)
</pre>
<p>When bulk-updating one or more bits in a <b>BitField</b>, you can use bitwise operators to set or clear one or more bits:</p> 
<pre># Set the 4th bit on all Post objects.
Post.update(flags=Post.flags | 8).execute()
# Clear the 1st and 3rd bits on all Post objects.
Post.update(flags=Post.flags &amp; ~(1 | 4)).execute()
</pre>
<p>For simple operations, the flags provide handy <b>set()</b> and <b>clear()</b> methods for setting or clearing an individual bit:</p> 
<pre># Set the &quot;is_deleted&quot; bit on all posts.
Post.update(flags=Post.is_deleted.set()).execute()
# Clear the &quot;is_deleted&quot; bit on all posts.
Post.update(flags=Post.is_deleted.clear()).execute()
</pre>

<dl> 
<dt><b>flag([value=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>value</b> (<i>int</i>) -- Value associated with flag, typically a power of 2.</dd>
</dl>
<p>Returns a descriptor that can get or set specific bits in the overall value. When accessed on the class itself, it returns a <b>Expression</b> object suitable for use in a query.</p>
<p>If the value is not provided, it is assumed that each flag will be an increasing power of 2, so if you had four flags, they would have the values 1, 2, 4, 8.</p>
<dl> 
<dt><b>class BigBitField</b></dt> 
<dd>Field class for storing arbitrarily-large bitmaps in a <b>BLOB</b>. The field will grow the underlying buffer as necessary, ensuring there are enough bytes of data to support the number of bits of data being stored. <p>Example usage:</p> </dd>
</dl> 
<pre>class Bitmap(Model):
    data = BigBitField()
bitmap = Bitmap()
# Sets the ith bit, e.g. the 1st bit, the 11th bit, the 63rd, etc.
bits_to_set = (1, 11, 63, 31, 55, 48, 100, 99)
for bit_idx in bits_to_set:
    bitmap.data.set_bit(bit_idx)
# We can test whether a bit is set using &quot;is_set&quot;:
assert bitmap.data.is_set(11)
assert not bitmap.data.is_set(12)
# We can clear a bit:
bitmap.data.clear_bit(11)
assert not bitmap.data.is_set(11)
# We can also &quot;toggle&quot; a bit. Recall that the 63rd bit was set earlier.
assert bitmap.data.toggle_bit(63) is False
assert bitmap.data.toggle_bit(63) is True
assert bitmap.data.is_set(63)
# BigBitField supports item accessor by bit-number, e.g.:
assert bitmap.data[63]
bitmap.data[0] = 1
del bitmap.data[0]
# We can also combine bitmaps using bitwise operators, e.g.
b = Bitmap(data=b'\x01')
b.data |= b'\x02'
assert list(b.data) == [1, 1, 0, 0, 0, 0, 0, 0]
assert len(b.data) == 1
</pre>

<dl> 
<dt><b>clear()</b></dt> 
<dd>Clears the bitmap and sets length to 0.</dd>
</dl>

<dl> 
<dt><b>set_bit(idx)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>idx</b> (<i>int</i>) -- Bit to set, indexed starting from zero.</dd>
</dl>
<p>Sets the <i>idx</i>-th bit in the bitmap.</p>

<dl> 
<dt><b>clear_bit(idx)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>idx</b> (<i>int</i>) -- Bit to clear, indexed starting from zero.</dd>
</dl>
<p>Clears the <i>idx</i>-th bit in the bitmap.</p>

<dl> 
<dt><b>toggle_bit(idx)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>idx</b> (<i>int</i>) -- Bit to toggle, indexed starting from zero.</dd> 
<dt><b>Returns</b></dt> 
<dd>Whether the bit is set or not.</dd>
</dl>
<p>Toggles the <i>idx</i>-th bit in the bitmap and returns whether the bit is set or not.</p>
<p>Example:</p> 
<pre>&gt;&gt;&gt; bitmap = Bitmap()
&gt;&gt;&gt; bitmap.data.toggle_bit(10)  # Toggle the 10th bit.
True
&gt;&gt;&gt; bitmap.data.toggle_bit(10)  # This will clear the 10th bit.
False
</pre>

<dl> 
<dt><b>is_set(idx)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>idx</b> (<i>int</i>) -- Bit index, indexed starting from zero.</dd> 
<dt><b>Returns</b></dt> 
<dd>Whether the bit is set or not.</dd>
</dl>
<p>Returns boolean indicating whether the <i>idx</i>-th bit is set or not.</p>

<dl> 
<dt><b>__getitem__(idx)</b></dt> 
<dd>Same as <b>is_set()</b></dd>
</dl>

<dl> 
<dt><b>__setitem__(idx, value)</b></dt> 
<dd>Set the bit at <b>idx</b> to value (True or False).</dd>
</dl>

<dl> 
<dt><b>__delitem__(idx)</b></dt> 
<dd>Same as <b>clear_bit()</b></dd>
</dl>

<dl> 
<dt><b>__len__()</b></dt> 
<dd>Return the length of the bitmap <b>in bytes</b>.</dd>
</dl>

<dl> 
<dt><b>__iter__()</b></dt> 
<dd>Returns an iterator yielding 1 or 0 for each bit in the bitmap.</dd>
</dl>

<dl> 
<dt><b>__and__(other)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>other</b> -- Either <b>BigBitField</b>, <b>bytes</b>, <b>bytearray</b> or <b>memoryview</b> object.</dd> 
<dt><b>Returns</b></dt> 
<dd>bitwise <b>and</b> of two bitmaps.</dd>
</dl>

<dl> 
<dt><b>__or__(other)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>other</b> -- Either <b>BigBitField</b>, <b>bytes</b>, <b>bytearray</b> or <b>memoryview</b> object.</dd> 
<dt><b>Returns</b></dt> 
<dd>bitwise <b>or</b> of two bitmaps.</dd>
</dl>

<dl> 
<dt><b>__xor__(other)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>other</b> -- Either <b>BigBitField</b>, <b>bytes</b>, <b>bytearray</b> or <b>memoryview</b> object.</dd> 
<dt><b>Returns</b></dt> 
<dd>bitwise <b>xor</b> of two bitmaps.</dd>
</dl>
<dl> 
<dt><b>class UUIDField</b></dt> 
<dd>Field class for storing <b>uuid.UUID</b> objects. With Postgres, the underlying column's data-type will be <i>UUID</i>. Since SQLite and MySQL do not have a native UUID type, the UUID is stored as a <i>VARCHAR</i> instead.</dd>
</dl><dl> 
<dt><b>class BinaryUUIDField</b></dt> 
<dd>Field class for storing <b>uuid.UUID</b> objects efficiently in 16-bytes. Uses the database's <i>BLOB</i> data-type (or <i>VARBINARY</i> in MySQL, or <i>BYTEA</i> in Postgres).</dd>
</dl><dl> 
<dt><b>class DateTimeField([formats=None[, **kwargs]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>formats</b> (<i>list</i>) -- A list of format strings to use when coercing a string to a date-time.</dd>
</dl>
<p>Field class for storing <b>datetime.datetime</b> objects.</p>
<p>Accepts a special parameter <b>formats</b>, which contains a list of formats the datetime can be encoded with (for databases that do not have support for a native datetime data-type). The default supported formats are:</p> 
<pre>'%Y-%m-%d %H:%M:%S.%f' # year-month-day hour-minute-second.microsecond
'%Y-%m-%d %H:%M:%S' # year-month-day hour-minute-second
'%Y-%m-%d' # year-month-day
</pre>
<p><b>Note:</b></p> <p>SQLite does not have a native datetime data-type, so datetimes are stored as strings. This is handled transparently by Peewee, but if you have pre-existing data you should ensure it is stored as <b>YYYY-mm-dd HH:MM:SS</b> or one of the other supported formats.</p>
<dl> 
<dt><b>year</b></dt> 
<dd>Reference the year of the value stored in the column in a query.</dd>
</dl> 
<pre>Blog.select().where(Blog.pub_date.year == 2018)
</pre>

<dl> 
<dt><b>month</b></dt> 
<dd>Reference the month of the value stored in the column in a query.</dd>
</dl>

<dl> 
<dt><b>day</b></dt> 
<dd>Reference the day of the value stored in the column in a query.</dd>
</dl>

<dl> 
<dt><b>hour</b></dt> 
<dd>Reference the hour of the value stored in the column in a query.</dd>
</dl>

<dl> 
<dt><b>minute</b></dt> 
<dd>Reference the minute of the value stored in the column in a query.</dd>
</dl>

<dl> 
<dt><b>second</b></dt> 
<dd>Reference the second of the value stored in the column in a query.</dd>
</dl>

<dl> 
<dt><b>to_timestamp()</b></dt> 
<dd>Method that returns a database-specific function call that will allow you to work with the given date-time value as a numeric timestamp. This can sometimes simplify tasks like date math in a compatible way. <p>Example:</p> </dd>
</dl> 
<pre># Find all events that are exactly 1 hour long.
query = (Event
         .select()
         .where((Event.start.to_timestamp() + 3600) ==
                Event.stop.to_timestamp())
         .order_by(Event.start))
</pre>

<dl> 
<dt><b>truncate(date_part)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>date_part</b> (<i>str</i>) -- year, month, day, hour, minute or second.</dd> 
<dt><b>Returns</b></dt> 
<dd>expression node to truncate date/time to given resolution.</dd>
</dl>
<p>Truncates the value in the column to the given part. This method is useful for finding all rows within a given month, for instance.</p>
<dl> 
<dt><b>class DateField([formats=None[, **kwargs]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>formats</b> (<i>list</i>) -- A list of format strings to use when coercing a string to a date.</dd>
</dl>
<p>Field class for storing <b>datetime.date</b> objects.</p>
<p>Accepts a special parameter <b>formats</b>, which contains a list of formats the datetime can be encoded with (for databases that do not have support for a native date data-type). The default supported formats are:</p> 
<pre>'%Y-%m-%d' # year-month-day
'%Y-%m-%d %H:%M:%S' # year-month-day hour-minute-second
'%Y-%m-%d %H:%M:%S.%f' # year-month-day hour-minute-second.microsecond
</pre>
<p><b>Note:</b></p> <p>If the incoming value does not match a format, it is returned as-is.</p>
<dl> 
<dt><b>year</b></dt> 
<dd>Reference the year of the value stored in the column in a query.</dd>
</dl> 
<pre>Person.select().where(Person.dob.year == 1983)
</pre>

<dl> 
<dt><b>month</b></dt> 
<dd>Reference the month of the value stored in the column in a query.</dd>
</dl>

<dl> 
<dt><b>day</b></dt> 
<dd>Reference the day of the value stored in the column in a query.</dd>
</dl>

<dl> 
<dt><b>to_timestamp()</b></dt> 
<dd>See <b>DateTimeField.to_timestamp()</b>.</dd>
</dl>

<dl> 
<dt><b>truncate(date_part)</b></dt> 
<dd>See <b>DateTimeField.truncate()</b>. Note that only <i>year</i>, <i>month</i>, and <i>day</i> are meaningful for <b>DateField</b>.</dd>
</dl>
<dl> 
<dt><b>class TimeField([formats=None[, **kwargs]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>formats</b> (<i>list</i>) -- A list of format strings to use when coercing a string to a time.</dd>
</dl>
<p>Field class for storing <b>datetime.time</b> objects (not <b>timedelta</b>).</p>
<p>Accepts a special parameter <b>formats</b>, which contains a list of formats the datetime can be encoded with (for databases that do not have support for a native time data-type). The default supported formats are:</p> 
<pre>'%H:%M:%S.%f' # hour:minute:second.microsecond
'%H:%M:%S' # hour:minute:second
'%H:%M' # hour:minute
'%Y-%m-%d %H:%M:%S.%f' # year-month-day hour-minute-second.microsecond
'%Y-%m-%d %H:%M:%S' # year-month-day hour-minute-second
</pre>
<p><b>Note:</b></p> <p>If the incoming value does not match a format, it is returned as-is.</p>
<dl> 
<dt><b>hour</b></dt> 
<dd>Reference the hour of the value stored in the column in a query.</dd>
</dl> 
<pre>evening_events = Event.select().where(Event.time.hour &gt; 17)
</pre>

<dl> 
<dt><b>minute</b></dt> 
<dd>Reference the minute of the value stored in the column in a query.</dd>
</dl>

<dl> 
<dt><b>second</b></dt> 
<dd>Reference the second of the value stored in the column in a query.</dd>
</dl>
<dl> 
<dt><b>class TimestampField([resolution=1[, utc=False[, **kwargs]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>resolution</b> -- Can be provided as either a power of 10, or as an exponent indicating how many decimal places to store.</li> <li><b>utc</b> (<i>bool</i>) -- Treat timestamps as UTC.</li>
</ul>
<p>Field class for storing date-times as integer timestamps. Sub-second resolution is supported by multiplying by a power of 10 to get an integer.</p>
<p>If the <b>resolution</b> parameter is <b>0</b> <i>or</i> <b>1</b>, then the timestamp is stored using second resolution. A resolution between <b>2</b> and <b>6</b> is treated as the number of decimal places, e.g. <b>resolution=3</b> corresponds to milliseconds. Alternatively, the decimal can be provided as a multiple of 10, such that <b>resolution=10</b> will store 1/10th of a second resolution.</p>
<p>The <b>resolution</b> parameter can be either 0-6 <i>or</i> 10, 100, etc up to 1000000 (for microsecond resolution). This allows sub-second precision while still using an <b>IntegerField</b> for storage. The default is second resolution.</p>
<p>Also accepts a boolean parameter <b>utc</b>, used to indicate whether the timestamps should be UTC. Default is <b>False</b>.</p>
<p>Finally, the field <b>default</b> is the current timestamp. If you do not want this behavior, then explicitly pass in <b>default=None</b>.</p><dl> 
<dt><b>class IPField</b></dt> 
<dd>Field class for storing IPv4 addresses efficiently (as integers).</dd>
</dl><dl> 
<dt><b>class BooleanField</b></dt> 
<dd>Field class for storing boolean values.</dd>
</dl><dl> 
<dt><b>class BareField([coerce=None[, **kwargs]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>coerce</b> -- Optional function to use for converting raw values into a specific format.</dd>
</dl>
<p>Field class that does not specify a data-type (<b>SQLite-only</b>).</p>
<p>Since data-types are not enforced, you can declare fields without <i>any</i> data-type. It is also common for SQLite virtual tables to use meta-columns or untyped columns, so for those cases as well you may wish to use an untyped field.</p>
<p>Accepts a special <b>coerce</b> parameter, a function that takes a value coming from the database and converts it into the appropriate Python type.</p><dl> 
<dt><b>class ForeignKeyField(model[, field=None[, backref=None[, on_delete=None[, on_update=None[, deferrable=None[, object_id_name=None[, lazy_load=True[, constraint_name=None[, **kwargs]]]]]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>model</b> (<i>Model</i>) -- Model to reference or the string 'self' if declaring a self-referential foreign key.</li> <li><b>field</b> (<i>Field</i>) -- Field to reference on <b>model</b> (default is primary key).</li> <li><b>backref</b> (<i>str</i>) -- Accessor name for back-reference, or &quot;+&quot; to disable the back-reference accessor.</li> <li><b>on_delete</b> (<i>str</i>) -- ON DELETE action, e.g. <b>'CASCADE'</b>..</li> <li><b>on_update</b> (<i>str</i>) -- ON UPDATE action.</li> <li><b>deferrable</b> (<i>str</i>) -- Control when constraint is enforced, e.g. <b>'INITIALLY DEFERRED'</b>.</li> <li><b>object_id_name</b> (<i>str</i>) -- Name for object-id accessor.</li> <li><b>lazy_load</b> (<i>bool</i>) -- Fetch the related object when the foreign-key field attribute is accessed (if it was not already loaded). If this is disabled, accessing the foreign-key field will return the value stored in the foreign-key column.</li> <li><b>constraint_name</b> (<i>str</i>) -- (optional) name to use for foreign-key constraint.</li>
</ul>
<p>Field class for storing a foreign key.</p> 
<pre>class User(Model):
    name = TextField()
class Tweet(Model):
    user = ForeignKeyField(User, backref='tweets')
    content = TextField()
# &quot;user&quot; attribute
&gt;&gt;&gt; some_tweet.user
&lt;User: charlie&gt;
# &quot;tweets&quot; backref attribute
&gt;&gt;&gt; for tweet in charlie.tweets:
...     print(tweet.content)
Some tweet
Another tweet
Yet another tweet
</pre>
<p>For an in-depth discussion of foreign-keys, joins and relationships between models, refer to Relationships and Joins.</p>
<p><b>Note:</b></p> <p>Foreign keys do not have a particular <b>field_type</b> as they will take their field type depending on the type of primary key on the model they are related to.</p><p><b>Note:</b></p> <p>If you manually specify a <b>field</b>, that field must be either a primary key or have a unique constraint.</p><p><b>Note:</b></p> <p>Take care with foreign keys in SQLite. By default, ON DELETE has no effect, which can have surprising (and usually unwanted) effects on your database integrity. This can affect you even if you don't specify <b>on_delete</b>, since the default ON DELETE behaviour (to fail without modifying your data) does not happen, and your data can be silently relinked. The safest thing to do is to specify <b>pragmas={'foreign_keys': 1}</b> when you instantiate <b>SqliteDatabase</b>.</p><dl> 
<dt><b>class DeferredForeignKey(rel_model_name[, **kwargs])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>rel_model_name</b> (<i>str</i>) -- Model name to reference.</dd>
</dl>
<p>Field class for representing a deferred foreign key. Useful for circular foreign-key references, for example:</p> 
<pre>class Husband(Model):
    name = TextField()
    wife = DeferredForeignKey('Wife', deferrable='INITIALLY DEFERRED')
class Wife(Model):
    name = TextField()
    husband = ForeignKeyField(Husband, deferrable='INITIALLY DEFERRED')
</pre>
<p>In the above example, when the <b>Wife</b> model is declared, the foreign-key <b>Husband.wife</b> is automatically resolved and turned into a regular <b>ForeignKeyField</b>.</p>
<p><b>Warning:</b></p> <p><b>DeferredForeignKey</b> references are resolved when model classes are declared and created. This means that if you declare a <b>DeferredForeignKey</b> to a model class that has already been imported and created, the deferred foreign key instance will never be resolved. For example:</p> 
<pre>class User(Model):
    username = TextField()
class Tweet(Model):
    # This will never actually be resolved, because the User
    # model has already been declared.
    user = DeferredForeignKey('user', backref='tweets')
    content = TextField()
</pre>
<p>In cases like these you should use the regular <b>ForeignKeyField</b> <i>or</i> you can manually resolve deferred foreign keys like so:</p> 
<pre># Tweet.user will be resolved into a ForeignKeyField:
DeferredForeignKey.resolve(User)
</pre>
<dl> 
<dt><b>class ManyToManyField(model[, backref=None[, through_model=None[, on_delete=None[, on_update=None]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>model</b> (<i>Model</i>) -- Model to create relationship with.</li> <li><b>backref</b> (<i>str</i>) -- Accessor name for back-reference</li> <li><b>through_model</b> (<i>Model</i>) -- <b>Model</b> to use for the intermediary table. If not provided, a simple through table will be automatically created.</li> <li><b>on_delete</b> (<i>str</i>) -- ON DELETE action, e.g. <b>'CASCADE'</b>. Will be used for foreign-keys in through model.</li> <li><b>on_update</b> (<i>str</i>) -- ON UPDATE action. Will be used for foreign-keys in through model.</li>
</ul>
<p>The <b>ManyToManyField</b> provides a simple interface for working with many-to-many relationships, inspired by Django. A many-to-many relationship is typically implemented by creating a junction table with foreign keys to the two models being related. For instance, if you were building a syllabus manager for college students, the relationship between students and courses would be many-to-many. Here is the schema using standard APIs:</p>
<p><b>Attention:</b></p> <p>This is not a field in the sense that there is no column associated with it. Rather, it provides a convenient interface for accessing rows of data related via a through model.</p><p>Standard way of declaring a many-to-many relationship (without the use of the <b>ManyToManyField</b>):</p> 
<pre>class Student(Model):
    name = CharField()
class Course(Model):
    name = CharField()
class StudentCourse(Model):
    student = ForeignKeyField(Student)
    course = ForeignKeyField(Course)
</pre>
<p>To query the courses for a particular student, you would join through the junction table:</p> 
<pre># List the courses that &quot;Huey&quot; is enrolled in:
courses = (Course
           .select()
           .join(StudentCourse)
           .join(Student)
           .where(Student.name == 'Huey'))
for course in courses:
    print(course.name)
</pre>
<p>The <b>ManyToManyField</b> is designed to simplify this use-case by providing a <i>field-like</i> API for querying and modifying data in the junction table. Here is how our code looks using <b>ManyToManyField</b>:</p> 
<pre>class Student(Model):
    name = CharField()
class Course(Model):
    name = CharField()
    students = ManyToManyField(Student, backref='courses')
</pre>
<p><b>Note:</b></p> <p>It does not matter from Peewee's perspective which model the <b>ManyToManyField</b> goes on, since the back-reference is just the mirror image. In order to write valid Python, though, you will need to add the <b>ManyToManyField</b> on the second model so that the name of the first model is in the scope.</p><p>We still need a junction table to store the relationships between students and courses. This model can be accessed by calling the <b>get_through_model()</b> method. This is useful when creating tables.</p> 
<pre># Create tables for the students, courses, and relationships between
# the two.
db.create_tables([
    Student,
    Course,
    Course.students.get_through_model()])
</pre>
<p>When accessed from a model instance, the <b>ManyToManyField</b> exposes a <b>ModelSelect</b> representing the set of related objects. Let's use the interactive shell to see how all this works:</p> 
<pre>&gt;&gt;&gt; huey = Student.get(Student.name == 'huey')
&gt;&gt;&gt; [course.name for course in huey.courses]
['English 101', 'CS 101']
&gt;&gt;&gt; engl_101 = Course.get(Course.name == 'English 101')
&gt;&gt;&gt; [student.name for student in engl_101.students]
['Huey', 'Mickey', 'Zaizee']
</pre>
<p>To add new relationships between objects, you can either assign the objects directly to the <b>ManyToManyField</b> attribute, or call the <b>add()</b> method. The difference between the two is that simply assigning will clear out any existing relationships, whereas <b>add()</b> can preserve existing relationships.</p> 
<pre>&gt;&gt;&gt; huey.courses = Course.select().where(Course.name.contains('english'))
&gt;&gt;&gt; for course in huey.courses.order_by(Course.name):
...     print(course.name)
English 101
English 151
English 201
English 221
&gt;&gt;&gt; cs_101 = Course.get(Course.name == 'CS 101')
&gt;&gt;&gt; cs_151 = Course.get(Course.name == 'CS 151')
&gt;&gt;&gt; huey.courses.add([cs_101, cs_151])
&gt;&gt;&gt; [course.name for course in huey.courses.order_by(Course.name)]
['CS 101', 'CS151', 'English 101', 'English 151', 'English 201',
 'English 221']
</pre>
<p>This is quite a few courses, so let's remove the 200-level english courses. To remove objects, use the <b>remove()</b> method.</p> 
<pre>&gt;&gt;&gt; huey.courses.remove(Course.select().where(Course.name.contains('2'))
2
&gt;&gt;&gt; [course.name for course in huey.courses.order_by(Course.name)]
['CS 101', 'CS151', 'English 101', 'English 151']
</pre>
<p>To remove all relationships from a collection, you can use the <b>clear()</b> method. Let's say that English 101 is canceled, so we need to remove all the students from it:</p> 
<pre>&gt;&gt;&gt; engl_101 = Course.get(Course.name == 'English 101')
&gt;&gt;&gt; engl_101.students.clear()
</pre>
<p><b>Note:</b></p> <p>For an overview of implementing many-to-many relationships using standard Peewee APIs, check out the Implementing Many to Many section. For all but the most simple cases, you will be better off implementing many-to-many using the standard APIs.</p>
<dl> 
<dt><b>through_model</b></dt> 
<dd>The <b>Model</b> representing the many-to-many junction table. Will be auto-generated if not explicitly declared.</dd>
</dl>

<dl> 
<dt><b>add(value[, clear_existing=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>value</b> -- Either a <b>Model</b> instance, a list of model instances, or a <b>SelectQuery</b>.</li> <li><b>clear_existing</b> (<i>bool</i>) -- Whether to remove existing relationships.</li>
</ul>
<p>Associate <b>value</b> with the current instance. You can pass in a single model instance, a list of model instances, or even a <b>ModelSelect</b>.</p>
<p>Example code:</p> 
<pre># Huey needs to enroll in a bunch of courses, including all
# the English classes, and a couple Comp-Sci classes.
huey = Student.get(Student.name == 'Huey')
# We can add all the objects represented by a query.
english_courses = Course.select().where(
    Course.name.contains('english'))
huey.courses.add(english_courses)
# We can also add lists of individual objects.
cs101 = Course.get(Course.name == 'CS 101')
cs151 = Course.get(Course.name == 'CS 151')
huey.courses.add([cs101, cs151])
</pre>

<dl> 
<dt><b>remove(value)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>value</b> -- Either a <b>Model</b> instance, a list of model instances, or a <b>ModelSelect</b>.</dd>
</dl>
<p>Disassociate <b>value</b> from the current instance. Like <b>add()</b>, you can pass in a model instance, a list of model instances, or even a <b>ModelSelect</b>.</p>
<p>Example code:</p> 
<pre># Huey is currently enrolled in a lot of english classes
# as well as some Comp-Sci. He is changing majors, so we
# will remove all his courses.
english_courses = Course.select().where(
    Course.name.contains('english'))
huey.courses.remove(english_courses)
# Remove the two Comp-Sci classes Huey is enrolled in.
cs101 = Course.get(Course.name == 'CS 101')
cs151 = Course.get(Course.name == 'CS 151')
huey.courses.remove([cs101, cs151])
</pre>

<dl> 
<dt><b>clear()</b></dt> 
<dd>Remove all associated objects. <p>Example code:</p> </dd>
</dl> 
<pre># English 101 is canceled this semester, so remove all
# the enrollments.
english_101 = Course.get(Course.name == 'English 101')
english_101.students.clear()
</pre>

<dl> 
<dt><b>get_through_model()</b></dt> 
<dd>Return the <b>Model</b> representing the many-to-many junction table. This can be specified manually when the field is being instantiated using the <b>through_model</b> parameter. If a <b>through_model</b> is not specified, one will automatically be created. <p>When creating tables for an application that uses <b>ManyToManyField</b>, <b>you must create the through table expicitly</b>.</p> </dd>
</dl> 
<pre># Get a reference to the automatically-created through table.
StudentCourseThrough = Course.students.get_through_model()
# Create tables for our two models as well as the through model.
db.create_tables([
    Student,
    Course,
    StudentCourseThrough])
</pre>
<dl> 
<dt><b>class DeferredThroughModel</b></dt> 
<dd>Place-holder for a through-model in cases where, due to a dependency, you cannot declare either a model or a many-to-many field without introducing NameErrors. <p>Example:</p> </dd>
</dl> 
<pre>class Note(BaseModel):
    content = TextField()
NoteThroughDeferred = DeferredThroughModel()
class User(BaseModel):
    username = TextField()
    notes = ManyToManyField(Note, through_model=NoteThroughDeferred)
# Cannot declare this before &quot;User&quot; since it has a foreign-key to
# the User model.
class NoteThrough(BaseModel):
    note = ForeignKeyField(Note)
    user = ForeignKeyField(User)
# Resolve dependencies.
NoteThroughDeferred.set_model(NoteThrough)
</pre>
<dl> 
<dt><b>class CompositeKey(*field_names)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>field_names</b> -- Names of fields that comprise the primary key.</dd>
</dl>
<p>A primary key composed of multiple columns. Unlike the other fields, a composite key is defined in the model's <b>Meta</b> class after the fields have been defined. It takes as parameters the string names of the fields to use as the primary key:</p> 
<pre>class BlogTagThrough(Model):
    blog = ForeignKeyField(Blog, backref='tags')
    tag = ForeignKeyField(Tag, backref='blogs')
    class Meta:
        primary_key = CompositeKey('blog', 'tag')
</pre>
<h3>Schema Manager</h3> <dl> 
<dt><b>class SchemaManager(model[, database=None[, **context_options]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>model</b> (<i>Model</i>) -- Model class.</li> <li><b>database</b> (<i>Database</i>) -- If unspecified defaults to model._meta.database.</li>
</ul>
<p>Provides methods for managing the creation and deletion of tables and indexes for the given model.</p> <dl> 
<dt><b>create_table([safe=True[, **options]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>safe</b> (<i>bool</i>) -- Specify IF NOT EXISTS clause.</li> <li><b>options</b> -- Arbitrary options.</li>
</ul>
<p>Execute CREATE TABLE query for the given model.</p>

<dl> 
<dt><b>drop_table([safe=True[, drop_sequences=True[, **options]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>safe</b> (<i>bool</i>) -- Specify IF EXISTS clause.</li> <li><b>drop_sequences</b> (<i>bool</i>) -- Drop any sequences associated with the columns on the table (postgres only).</li> <li><b>options</b> -- Arbitrary options.</li>
</ul>
<p>Execute DROP TABLE query for the given model.</p>

<dl> 
<dt><b>truncate_table([restart_identity=False[, cascade=False]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>restart_identity</b> (<i>bool</i>) -- Restart the id sequence (postgres-only).</li> <li><b>cascade</b> (<i>bool</i>) -- Truncate related tables as well (postgres-only).</li>
</ul>
<p>Execute TRUNCATE TABLE for the given model. If the database is Sqlite, which does not support TRUNCATE, then an equivalent DELETE query will be executed.</p>

<dl> 
<dt><b>create_indexes([safe=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>safe</b> (<i>bool</i>) -- Specify IF NOT EXISTS clause.</dd>
</dl>
<p>Execute CREATE INDEX queries for the indexes defined for the model.</p>

<dl> 
<dt><b>drop_indexes([safe=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>safe</b> (<i>bool</i>) -- Specify IF EXISTS clause.</dd>
</dl>
<p>Execute DROP INDEX queries for the indexes defined for the model.</p>

<dl> 
<dt><b>create_sequence(field)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>field</b> (<i>Field</i>) -- Field instance which specifies a sequence.</dd>
</dl>
<p>Create sequence for the given <b>Field</b>.</p>

<dl> 
<dt><b>drop_sequence(field)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>field</b> (<i>Field</i>) -- Field instance which specifies a sequence.</dd>
</dl>
<p>Drop sequence for the given <b>Field</b>.</p>

<dl> 
<dt><b>create_foreign_key(field)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>field</b> (<i>ForeignKeyField</i>) -- Foreign-key field constraint to add.</dd>
</dl>
<p>Add a foreign-key constraint for the given field. This method should not be necessary in most cases, as foreign-key constraints are created as part of table creation. The exception is when you are creating a circular foreign-key relationship using <b>DeferredForeignKey</b>. In those cases, it is necessary to first create the tables, then add the constraint for the deferred foreign-key:</p> 
<pre>class Language(Model):
    name = TextField()
    selected_snippet = DeferredForeignKey('Snippet')
class Snippet(Model):
    code = TextField()
    language = ForeignKeyField(Language, backref='snippets')
# Creates both tables but does not create the constraint for the
# Language.selected_snippet foreign key (because of the circular
# dependency).
db.create_tables([Language, Snippet])
# Explicitly create the constraint:
Language._schema.create_foreign_key(Language.selected_snippet)
</pre>
<p>For more information, see documentation on Circular foreign key dependencies.</p>
<p><b>Warning:</b></p> <p>Because SQLite has limited support for altering existing tables, it is not possible to add a foreign-key constraint to an existing SQLite table.</p>
<dl> 
<dt><b>create_all([safe=True[, **table_options]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>safe</b> (<i>bool</i>) -- Whether to specify IF NOT EXISTS.</dd>
</dl>
<p>Create sequence(s), index(es) and table for the model.</p>

<dl> 
<dt><b>drop_all([safe=True[, drop_sequences=True[, **options]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>safe</b> (<i>bool</i>) -- Whether to specify IF EXISTS.</li> <li><b>drop_sequences</b> (<i>bool</i>) -- Drop any sequences associated with the columns on the table (postgres only).</li> <li><b>options</b> -- Arbitrary options.</li>
</ul>
<p>Drop table for the model and associated indexes.</p>
<h3>Model</h3> <dl> 
<dt><b>class Metadata(model[, database=None[, table_name=None[, indexes=None[, primary_key=None[, constraints=None[, schema=None[, only_save_dirty=False[, depends_on=None[, options=None[, without_rowid=False[, strict_tables=False[, **kwargs]]]]]]]]]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>model</b> (<i>Model</i>) -- Model class.</li> <li><b>database</b> (<i>Database</i>) -- database model is bound to.</li> <li><b>table_name</b> (<i>str</i>) -- Specify table name for model.</li> <li><b>indexes</b> (<i>list</i>) -- List of <b>ModelIndex</b> objects.</li> <li><b>primary_key</b> -- Primary key for model (only specified if this is a <b>CompositeKey</b> or <b>False</b> for no primary key.</li> <li><b>constraints</b> (<i>list</i>) -- List of table constraints.</li> <li><b>schema</b> (<i>str</i>) -- Schema table exists in.</li> <li><b>only_save_dirty</b> (<i>bool</i>) -- When <b>save()</b> is called, only save the fields which have been modified.</li> <li><b>options</b> (<i>dict</i>) -- Arbitrary options for the model.</li> <li><b>without_rowid</b> (<i>bool</i>) -- Specify WITHOUT ROWID (sqlite only).</li> <li><b>strict_tables</b> (<i>bool</i>) -- Specify STRICT (sqlite only, requires 3.37+).</li> <li><b>kwargs</b> -- Arbitrary setting attributes and values.</li>
</ul>
<p>Store metadata for a <b>Model</b>.</p>
<p>This class should not be instantiated directly, but is instantiated using the attributes of a <b>Model</b> class' inner <b>Meta</b> class. Metadata attributes are then available on <b>Model._meta</b>.</p> <dl> 
<dt><b>table</b></dt> 
<dd>Return a reference to the underlying <b>Table</b> object.</dd>
</dl>

<dl> 
<dt><b>model_graph([refs=True[, backrefs=True[, depth_first=True]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>refs</b> (<i>bool</i>) -- Follow foreign-key references.</li> <li><b>backrefs</b> (<i>bool</i>) -- Follow foreign-key back-references.</li> <li><b>depth_first</b> (<i>bool</i>) -- Do a depth-first search (<b>False</b> for breadth-first).</li>
</ul>
<p>Traverse the model graph and return a list of 3-tuples, consisting of <b>(foreign key field, model class, is_backref)</b>.</p>

<dl> 
<dt><b>set_database(database)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>database</b> (<i>Database</i>) -- database object to bind Model to.</dd>
</dl>
<p>Bind the model class to the given <b>Database</b> instance.</p>
<p><b>Warning:</b></p> <p>This API should not need to be used. Instead, to change a <b>Model</b> database at run-time, use one of the following:</p>
<ul> <li><b>Model.bind()</b></li> <li><b>Model.bind_ctx()</b> (bind for scope of a context manager).</li> <li><b>Database.bind()</b></li> <li><b>Database.bind_ctx()</b></li>
</ul>

<dl> 
<dt><b>set_table_name(table_name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>table_name</b> (<i>str</i>) -- table name to bind Model to.</dd>
</dl>
<p>Bind the model class to the given table name at run-time.</p>
<dl> 
<dt><b>class SubclassAwareMetadata</b></dt> 
<dd>Metadata subclass that tracks <b>Model</b> subclasses. Useful for when you need to track all models in a project. <p>Example:</p> </dd>
</dl> 
<pre>from peewee import SubclassAwareMetadata
class Base(Model):
    class Meta:
        database = db
        model_metadata_class = SubclassAwareMetadata
# Create 3 model classes that inherit from Base.
class A(Base): pass
class B(Base): pass
class C(Base): pass
# Now let's make a helper for changing the `schema` for each Model.
def change_schema(schema):
    def _update(model):
        model._meta.schema = schema
    return _update
# Set all models to use &quot;schema1&quot;, e.g. &quot;schema1.a&quot;, &quot;schema1.b&quot;, etc.
# Will apply the function to every subclass of Base.
Base._meta.map_models(change_schema('schema1'))
# Set all models to use &quot;schema2&quot;, e.g. &quot;schema2.a&quot;, &quot;schema2.b&quot;, etc.
Base._meta.map_models(change_schema('schema2'))
</pre>

<dl> 
<dt><b>map_models(fn)</b></dt> 
<dd>Apply a function to all subclasses.</dd>
</dl>
<dl> 
<dt><b>class Model(**kwargs)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>kwargs</b> -- Mapping of field-name to value to initialize model with.</dd>
</dl>
<p>Model class provides a high-level abstraction for working with database tables. Models are a one-to-one mapping with a database table (or a table-like object, such as a view). Subclasses of <b>Model</b> declare any number of <b>Field</b> instances as class attributes. These fields correspond to columns on the table.</p>
<p>Table-level operations, such as <b>select()</b>, <b>update()</b>, <b>insert()</b> and <b>delete()</b> are implemented as classmethods. Row-level operations, such as <b>save()</b> and <b>delete_instance()</b> are implemented as instancemethods.</p>
<p>Example:</p> 
<pre>db = SqliteDatabase(':memory:')
class User(Model):
    username = TextField()
    join_date = DateTimeField(default=datetime.datetime.now)
    is_admin = BooleanField(default=False)
admin = User(username='admin', is_admin=True)
admin.save()
</pre>

<dl> 
<dt><b>classmethod alias([alias=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>alias</b> (<i>str</i>) -- Optional name for alias.</dd> 
<dt><b>Returns</b></dt> 
<dd><b>ModelAlias</b> instance.</dd>
</dl>
<p>Create an alias to the model-class. Model aliases allow you to reference the same <b>Model</b> multiple times in a query, for example when doing a self-join or sub-query.</p>
<p>Example:</p> 
<pre>Parent = Category.alias()
sq = (Category
      .select(Category, Parent)
      .join(Parent, on=(Category.parent == Parent.id))
      .where(Parent.name == 'parent category'))
</pre>

<dl> 
<dt><b>classmethod select(*fields)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>fields</b> -- A list of model classes, field instances, functions or expressions. If no arguments are provided, all columns for the given model will be selected by default.</dd> 
<dt><b>Returns</b></dt> 
<dd><b>ModelSelect</b> query.</dd>
</dl>
<p>Create a SELECT query. If no fields are explicitly provided, the query will by default SELECT all the fields defined on the model, unless you are using the query as a sub-query, in which case only the primary key will be selected by default.</p>
<p>Example of selecting all columns:</p> 
<pre>query = User.select().where(User.active == True).order_by(User.username)
</pre>
<p>Example of selecting all columns on <i>Tweet</i> and the parent model, <i>User</i>. When the <b>user</b> foreign key is accessed on a <i>Tweet</i> instance no additional query will be needed (see N+1 for more details):</p> 
<pre>query = (Tweet
         .select(Tweet, User)
         .join(User)
         .order_by(Tweet.created_date.desc()))
for tweet in query:
    print(tweet.user.username, '-&gt;', tweet.content)
</pre>
<p>Example of subquery only selecting the primary key:</p> 
<pre>inactive_users = User.select().where(User.active == False)
# Here, instead of defaulting to all columns, Peewee will default
# to only selecting the primary key.
Tweet.delete().where(Tweet.user.in_(inactive_users)).execute()
</pre>

<dl> 
<dt><b>classmethod update([__data=None[, **update]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>__data</b> (<i>dict</i>) -- <b>dict</b> of fields to values.</li> <li><b>update</b> -- Field-name to value mapping.</li>
</ul>
<p>Create an UPDATE query.</p>
<p>Example showing users being marked inactive if their registration has expired:</p> 
<pre>q = (User
     .update({User.active: False})
     .where(User.registration_expired == True))
q.execute()  # Execute the query, returning number of rows updated.
</pre>
<p>Example showing an atomic update:</p> 
<pre>q = (PageView
     .update({PageView.count: PageView.count + 1})
     .where(PageView.url == url))
q.execute()  # Execute the query.
</pre>
<p><b>Note:</b></p> <p>When an update query is executed, the number of rows modified will be returned.</p>
<dl> 
<dt><b>classmethod insert([__data=None[, **insert]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>__data</b> (<i>dict</i>) -- <b>dict</b> of fields to values to insert.</li> <li><b>insert</b> -- Field-name to value mapping.</li>
</ul>
<p>Create an INSERT query.</p>
<p>Insert a new row into the database. If any fields on the model have default values, these values will be used if the fields are not explicitly set in the <b>insert</b> dictionary.</p>
<p>Example showing creation of a new user:</p> 
<pre>q = User.insert(username='admin', active=True, registration_expired=False)
q.execute()  # perform the insert.
</pre>
<p>You can also use <b>Field</b> objects as the keys:</p> 
<pre>new_id = User.insert({User.username: 'admin'}).execute()
</pre>
<p>If you have a model with a default value on one of the fields, and that field is not specified in the <b>insert</b> parameter, the default will be used:</p> 
<pre>class User(Model):
    username = CharField()
    active = BooleanField(default=True)
# This INSERT query will automatically specify `active=True`:
User.insert(username='charlie')
</pre>
<p><b>Note:</b></p> <p>When an insert query is executed on a table with an auto-incrementing primary key, the primary key of the new row will be returned.</p>
<dl> 
<dt><b>classmethod insert_many(rows[, fields=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>rows</b> -- An iterable that yields rows to insert.</li> <li><b>fields</b> (<i>list</i>) -- List of fields being inserted.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>number of rows modified (see note).</dd>
</dl>
<p>INSERT multiple rows of data.</p>
<p>The <b>rows</b> parameter must be an iterable that yields dictionaries or tuples, where the ordering of the tuple values corresponds to the fields specified in the <b>fields</b> argument. As with <b>insert()</b>, fields that are not specified in the dictionary will use their default value, if one exists.</p>
<p><b>Note:</b></p> <p>Due to the nature of bulk inserts, each row must contain the same fields. The following will not work:</p> 
<pre>Person.insert_many([
    {'first_name': 'Peewee', 'last_name': 'Herman'},
    {'first_name': 'Huey'},  # Missing &quot;last_name&quot;!
]).execute()
</pre>
<p>Example of inserting multiple Users:</p> 
<pre>data = [
    ('charlie', True),
    ('huey', False),
    ('zaizee', False)]
query = User.insert_many(data, fields=[User.username, User.is_admin])
query.execute()
</pre>
<p>Equivalent example using dictionaries:</p> 
<pre>data = [
    {'username': 'charlie', 'is_admin': True},
    {'username': 'huey', 'is_admin': False},
    {'username': 'zaizee', 'is_admin': False}]
# Insert new rows.
User.insert_many(data).execute()
</pre>
<p>Because the <b>rows</b> parameter can be an arbitrary iterable, you can also use a generator:</p> 
<pre>def get_usernames():
    for username in ['charlie', 'huey', 'peewee']:
        yield {'username': username}
User.insert_many(get_usernames()).execute()
</pre>
<p><b>Warning:</b></p> <p>If you are using SQLite, your SQLite library must be version 3.7.11 or newer to take advantage of bulk inserts.</p><p><b>Note:</b></p> <p>SQLite has a default limit of bound variables per statement. This limit can be modified at compile-time or at run-time, <b>but</b> if modifying at run-time, you can only specify a <i>lower</i> value than the default limit.</p><p>For more information, check out the following SQLite documents:</p> <ul> <li>Max variable number limit &lt;https://www.sqlite.org/limits.html#max_variable_number&gt;</li> <li>Changing run-time limits &lt;https://www.sqlite.org/c3ref/limit.html&gt;</li> <li>SQLite compile-time flags &lt;https://www.sqlite.org/compile.html&gt;</li>
</ul>
<p><b>Note:</b></p> <p>The default return value is the number of rows modified. However, when using Postgres, Peewee will return a cursor by default that yields the primary-keys of the inserted rows. To disable this functionality with Postgres, use <b>as_rowcount()</b>.</p>
<dl> 
<dt><b>classmethod insert_from(query, fields)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>query</b> (<i>Select</i>) -- SELECT query to use as source of data.</li> <li><b>fields</b> -- Fields to insert data into.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>number of rows modified (see note).</dd>
</dl>
<p>INSERT data using a SELECT query as the source. This API should be used for queries of the form <i>INSERT INTO ... SELECT FROM ...</i>.</p>
<p>Example of inserting data across tables for denormalization purposes:</p> 
<pre>source = (User
          .select(User.username, fn.COUNT(Tweet.id))
          .join(Tweet, JOIN.LEFT_OUTER)
          .group_by(User.username))
UserTweetDenorm.insert_from(
    source,
    [UserTweetDenorm.username, UserTweetDenorm.num_tweets]).execute()
</pre>
<p><b>Note:</b></p> <p>The default return value is the number of rows modified. However, when using Postgres, Peewee will return a cursor by default that yields the primary-keys of the inserted rows. To disable this functionality with Postgres, use <b>as_rowcount()</b>.</p>
<dl> 
<dt><b>classmethod replace([__data=None[, **insert]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>__data</b> (<i>dict</i>) -- <b>dict</b> of fields to values to insert.</li> <li><b>insert</b> -- Field-name to value mapping.</li>
</ul>
<p>Create an INSERT query that uses REPLACE for conflict-resolution.</p>
<p>See <b>Model.insert()</b> for examples.</p>

<dl> 
<dt><b>classmethod replace_many(rows[, fields=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>rows</b> -- An iterable that yields rows to insert.</li> <li><b>fields</b> (<i>list</i>) -- List of fields being inserted.</li>
</ul>
<p>INSERT multiple rows of data using REPLACE for conflict-resolution.</p>
<p>See <b>Model.insert_many()</b> for examples.</p>

<dl> 
<dt><b>classmethod raw(sql, *params)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>sql</b> (<i>str</i>) -- SQL query to execute.</li> <li><b>params</b> -- Parameters for query.</li>
</ul>
<p>Execute a SQL query directly.</p>
<p>Example selecting rows from the User table:</p> 
<pre>q = User.raw('select id, username from users')
for user in q:
    print(user.id, user.username)
</pre>
<p><b>Note:</b></p> <p>Generally the use of <b>raw</b> is reserved for those cases where you can significantly optimize a select query. It is useful for select queries since it will return instances of the model.</p>
<dl> 
<dt><b>classmethod delete()</b></dt> 
<dd>Create a DELETE query. <p>Example showing the deletion of all inactive users:</p> </dd>
</dl> 
<pre>q = User.delete().where(User.active == False)
q.execute()  # Remove the rows, return number of rows removed.
</pre>
<p><b>Warning:</b></p> <p>This method performs a delete on the <i>entire table</i>. To delete a single instance, see <b>Model.delete_instance()</b>.</p>
<dl> 
<dt><b>classmethod create(**query)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>query</b> -- Mapping of field-name to value.</dd>
</dl>
<p>INSERT new row into table and return corresponding model instance.</p>
<p>Example showing the creation of a user (a row will be added to the database):</p> 
<pre>user = User.create(username='admin', password='test')
</pre>
<p><b>Note:</b></p> <p>The create() method is a shorthand for instantiate-then-save.</p>
<dl> 
<dt><b>classmethod bulk_create(model_list[, batch_size=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>model_list</b> (<i>iterable</i>) -- a list or other iterable of unsaved <b>Model</b> instances.</li> <li><b>batch_size</b> (<i>int</i>) -- number of rows to batch per insert. If unspecified, all models will be inserted in a single query.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>no return value.</dd>
</dl>
<p>Efficiently INSERT multiple unsaved model instances into the database. Unlike <b>insert_many()</b>, which accepts row data as a list of either dictionaries or lists, this method accepts a list of unsaved model instances.</p>
<p>Example:</p> 
<pre># List of 10 unsaved users.
user_list = [User(username='u%s' % i) for i in range(10)]
# All 10 users are inserted in a single query.
User.bulk_create(user_list)
</pre>
<p>Batches:</p> 
<pre>user_list = [User(username='u%s' % i) for i in range(10)]
with database.atomic():
    # Will execute 4 INSERT queries (3 batches of 3, 1 batch of 1).
    User.bulk_create(user_list, batch_size=3)
</pre>
<p><b>Warning:</b></p> <ul> <li>The primary-key value for the newly-created models will only be set if you are using Postgresql (which supports the <b>RETURNING</b> clause).</li> <li>SQLite generally has a limit of bound parameters for a query, so the maximum batch size should be param-limit / number-of-fields. This limit is typically 999 for Sqlite &lt; 3.32.0, and 32766 for newer versions.</li> <li>When a batch-size is provided it is <b>strongly recommended</b> that you wrap the call in a transaction or savepoint using <b>Database.atomic()</b>. Otherwise an error in a batch mid-way through could leave the database in an inconsistent state.</li>
</ul>

<dl> 
<dt><b>classmethod bulk_update(model_list, fields[, batch_size=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>model_list</b> (<i>iterable</i>) -- a list or other iterable of <b>Model</b> instances.</li> <li><b>fields</b> (<i>list</i>) -- list of fields to update.</li> <li><b>batch_size</b> (<i>int</i>) -- number of rows to batch per insert. If unspecified, all models will be inserted in a single query.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>total number of rows updated.</dd>
</dl>
<p>Efficiently UPDATE multiple model instances.</p>
<p>Example:</p> 
<pre># First, create 3 users.
u1, u2, u3 = [User.create(username='u%s' % i) for i in (1, 2, 3)]
# Now let's modify their usernames.
u1.username = 'u1-x'
u2.username = 'u2-y'
u3.username = 'u3-z'
# Update all three rows using a single UPDATE query.
User.bulk_update([u1, u2, u3], fields=[User.username])
</pre>
<p>This will result in executing the following SQL:</p> 
<pre>UPDATE &quot;users&quot; SET &quot;username&quot; = CASE &quot;users&quot;.&quot;id&quot;
    WHEN 1 THEN &quot;u1-x&quot;
    WHEN 2 THEN &quot;u2-y&quot;
    WHEN 3 THEN &quot;u3-z&quot; END
WHERE &quot;users&quot;.&quot;id&quot; IN (1, 2, 3);
</pre>
<p>If you have a large number of objects to update, it is strongly recommended that you specify a <b>batch_size</b> and wrap the operation in a transaction:</p> 
<pre>with database.atomic():
    User.bulk_update(user_list, fields=['username'], batch_size=50)
</pre>
<p><b>Warning:</b></p> <ul> <li>SQLite generally has a limit of bound parameters for a query. This limit is typically 999 for Sqlite &lt; 3.32.0, and 32766 for newer versions.</li> <li>When a batch-size is provided it is <b>strongly recommended</b> that you wrap the call in a transaction or savepoint using <b>Database.atomic()</b>. Otherwise an error in a batch mid-way through could leave the database in an inconsistent state.</li>
</ul>

<dl> 
<dt><b>classmethod get(*query, **filters)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>query</b> -- Zero or more <b>Expression</b> objects.</li> <li><b>filters</b> -- Mapping of field-name to value for Django-style filter.</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>DoesNotExist</b></dd> 
<dt><b>Returns</b></dt> 
<dd>Model instance matching the specified filters.</dd>
</dl>
<p>Retrieve a single model instance matching the given filters. If no model is returned, a <b>DoesNotExist</b> is raised.</p> 
<pre>user = User.get(User.username == username, User.active == True)
</pre>
<p>This method is also exposed via the <b>SelectQuery</b>, though it takes no parameters:</p> 
<pre>active = User.select().where(User.active == True)
try:
    user = active.where(
        (User.username == username) &amp;
        (User.active == True)
    ).get()
except User.DoesNotExist:
    user = None
</pre>
<p><b>Note:</b></p> <p>The <b>get()</b> method is shorthand for selecting with a limit of 1. It has the added behavior of raising an exception when no matching row is found. If more than one row is found, the first row returned by the database cursor will be used.</p>
<dl> 
<dt><b>classmethod get_or_none(*query, **filters)</b></dt> 
<dd>Identical to <b>Model.get()</b> but returns <b>None</b> if no model matches the given filters.</dd>
</dl>

<dl> 
<dt><b>classmethod get_by_id(pk)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>pk</b> -- Primary-key value.</dd>
</dl>
<p>Short-hand for calling <b>Model.get()</b> specifying a lookup by primary key. Raises a <b>DoesNotExist</b> if instance with the given primary key value does not exist.</p>
<p>Example:</p> 
<pre>user = User.get_by_id(1)  # Returns user with id = 1.
</pre>

<dl> 
<dt><b>classmethod set_by_id(key, value)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>key</b> -- Primary-key value.</li> <li><b>value</b> (<i>dict</i>) -- Mapping of field to value to update.</li>
</ul>
<p>Short-hand for updating the data with the given primary-key. If no row exists with the given primary key, no exception will be raised.</p>
<p>Example:</p> 
<pre># Set &quot;is_admin&quot; to True on user with id=3.
User.set_by_id(3, {'is_admin': True})
</pre>

<dl> 
<dt><b>classmethod delete_by_id(pk)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>pk</b> -- Primary-key value.</dd>
</dl>
<p>Short-hand for deleting the row with the given primary-key. If no row exists with the given primary key, no exception will be raised.</p>

<dl> 
<dt><b>classmethod get_or_create(**kwargs)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>kwargs</b> -- Mapping of field-name to value.</li> <li><b>defaults</b> -- Default values to use if creating a new row.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Tuple of <b>Model</b> instance and boolean indicating if a new object was created.</dd>
</dl>
<p>Attempt to get the row matching the given filters. If no matching row is found, create a new row.</p>
<p><b>Warning:</b></p> <p>Race-conditions are possible when using this method.</p><p>Example <b>without</b> <b>get_or_create</b>:</p> 
<pre># Without `get_or_create`, we might write:
try:
    person = Person.get(
        (Person.first_name == 'John') &amp;
        (Person.last_name == 'Lennon'))
except Person.DoesNotExist:
    person = Person.create(
        first_name='John',
        last_name='Lennon',
        birthday=datetime.date(1940, 10, 9))
</pre>
<p>Equivalent code using <b>get_or_create</b>:</p> 
<pre>person, created = Person.get_or_create(
    first_name='John',
    last_name='Lennon',
    defaults={'birthday': datetime.date(1940, 10, 9)})
</pre>

<dl> 
<dt><b>classmethod filter(*dq_nodes, **filters)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>dq_nodes</b> -- Zero or more <b>DQ</b> objects.</li> <li><b>filters</b> -- Django-style filters.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>ModelSelect</b> query.</dd>
</dl>

<dl> 
<dt><b>get_id()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>The primary-key of the model instance.</dd>
</dl>

<dl> 
<dt><b>save([force_insert=False[, only=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>force_insert</b> (<i>bool</i>) -- Force INSERT query.</li> <li><b>only</b> (<i>list</i>) -- Only save the given <b>Field</b> instances.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Number of rows modified.</dd>
</dl>
<p>Save the data in the model instance. By default, the presence of a primary-key value will cause an UPDATE query to be executed.</p>
<p>Example showing saving a model instance:</p> 
<pre>user = User()
user.username = 'some-user'  # does not touch the database
user.save()  # change is persisted to the db
</pre>

<dl> 
<dt><b>dirty_fields</b></dt> 
<dd>Return list of fields that have been modified.</dd>
</dl> <dl> 
<dt><b>Return type</b></dt> 
<dd>list</dd>
</dl>
<p><b>Note:</b></p> <p>If you just want to persist modified fields, you can call <b>model.save(only=model.dirty_fields)</b>.</p><p>If you <b>always</b> want to only save a model's dirty fields, you can use the Meta option <b>only_save_dirty = True</b>. Then, any time you call <b>Model.save()</b>, by default only the dirty fields will be saved, e.g.</p> 
<pre>class Person(Model):
    first_name = CharField()
    last_name = CharField()
    dob = DateField()
    class Meta:
        database = db
        only_save_dirty = True
</pre>
<p><b>Warning:</b></p> <p>Peewee determines whether a field is &quot;dirty&quot; by observing when the field attribute is set on a model instance. If the field contains a value that is mutable, such as a dictionary instance, and that dictionary is then modified, Peewee will not notice the change.</p>
<dl> 
<dt><b>is_dirty()</b></dt> 
<dd>Return boolean indicating whether any fields were manually set.</dd>
</dl>

<dl> 
<dt><b>delete_instance([recursive=False[, delete_nullable=False]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>recursive</b> (<i>bool</i>) -- Delete related models.</li> <li><b>delete_nullable</b> (<i>bool</i>) -- Delete related models that have a null foreign key. If <b>False</b> nullable relations will be set to NULL.</li>
</ul>
<p>Delete the given instance. Any foreign keys set to cascade on delete will be deleted automatically. For more programmatic control, you can specify <b>recursive=True</b>, which will delete any non-nullable related models (those that <i>are</i> nullable will be set to NULL). If you wish to delete all dependencies regardless of whether they are nullable, set <b>delete_nullable=True</b>.</p>
<p>example:</p> 
<pre>some_obj.delete_instance()  # it is gone forever
</pre>

<dl> 
<dt><b>classmethod bind(database[, bind_refs=True[, bind_backrefs=True]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> (<i>Database</i>) -- database to bind to.</li> <li><b>bind_refs</b> (<i>bool</i>) -- Bind related models.</li> <li><b>bind_backrefs</b> (<i>bool</i>) -- Bind back-reference related models.</li>
</ul>
<p>Bind the model (and specified relations) to the given database.</p>
<p>See also: <b>Database.bind()</b>.</p>

<dl> 
<dt><b>classmethod bind_ctx(database[, bind_refs=True[, bind_backrefs=True]])</b></dt> 
<dd>Like <b>bind()</b>, but returns a context manager that only binds the models for the duration of the wrapped block. <p>See also: <b>Database.bind_ctx()</b>.</p> </dd>
</dl>

<dl> 
<dt><b>classmethod table_exists()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>boolean indicating whether the table exists.</dd>
</dl>

<dl> 
<dt><b>classmethod create_table([safe=True[, **options]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>safe</b> (<i>bool</i>) -- If set to <b>True</b>, the create table query will include an <b>IF NOT EXISTS</b> clause.</dd>
</dl>
<p>Create the model table, indexes, constraints and sequences.</p>
<p>Example:</p> 
<pre>with database:
    SomeModel.create_table()  # Execute the create table query.
</pre>

<dl> 
<dt><b>classmethod drop_table([safe=True[, **options]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>safe</b> (<i>bool</i>) -- If set to <b>True</b>, the drop table query will include an <b>IF EXISTS</b> clause.</dd>
</dl>
<p>Drop the model table.</p>

<dl> 
<dt><b>truncate_table([restart_identity=False[, cascade=False]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>restart_identity</b> (<i>bool</i>) -- Restart the id sequence (postgres-only).</li> <li><b>cascade</b> (<i>bool</i>) -- Truncate related tables as well (postgres-only).</li>
</ul>
<p>Truncate (delete all rows) for the model.</p>

<dl> 
<dt><b>classmethod index(*fields[, unique=False[, safe=True[, where=None[, using=None[, name=None]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>fields</b> -- Fields to index.</li> <li><b>unique</b> (<i>bool</i>) -- Whether index is UNIQUE.</li> <li><b>safe</b> (<i>bool</i>) -- Whether to add IF NOT EXISTS clause.</li> <li><b>where</b> (<i>Expression</i>) -- Optional WHERE clause for index.</li> <li><b>using</b> (<i>str</i>) -- Index algorithm.</li> <li><b>name</b> (<i>str</i>) -- Optional index name.</li>
</ul>
<p>Expressive method for declaring an index on a model. Wraps the declaration of a <b>ModelIndex</b> instance.</p>
<p>Examples:</p> 
<pre>class Article(Model):
    name = TextField()
    timestamp = TimestampField()
    status = IntegerField()
    flags = BitField()
    is_sticky = flags.flag(1)
    is_favorite = flags.flag(2)
# CREATE INDEX ... ON &quot;article&quot; (&quot;name&quot;, &quot;timestamp&quot; DESC)
idx = Article.index(Article.name, Article.timestamp.desc())
# Be sure to add the index to the model:
Article.add_index(idx)
# CREATE UNIQUE INDEX ... ON &quot;article&quot; (&quot;timestamp&quot; DESC, &quot;flags&quot; &amp; 2)
# WHERE (&quot;status&quot; = 1)
idx = (Article
       .index(Article.timestamp.desc(),
              Article.flags.bin_and(2),
              unique=True)
       .where(Article.status == 1))
# Add index to model:
Article.add_index(idx)
</pre>

<dl> 
<dt><b>classmethod add_index(*args, **kwargs)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>args</b> -- a <b>ModelIndex</b> instance, Field(s) to index, or a <b>SQL</b> instance that contains the SQL for creating the index.</li> <li><b>kwargs</b> -- Keyword arguments passed to <b>ModelIndex</b> constructor.</li>
</ul>
<p>Add an index to the model's definition.</p>
<p><b>Note:</b></p> <p>This method does not actually create the index in the database. Rather, it adds the index definition to the model's metadata, so that a subsequent call to <b>create_table()</b> will create the new index (along with the table).</p><p>Examples:</p> 
<pre>class Article(Model):
    name = TextField()
    timestamp = TimestampField()
    status = IntegerField()
    flags = BitField()
    is_sticky = flags.flag(1)
    is_favorite = flags.flag(2)
# CREATE INDEX ... ON &quot;article&quot; (&quot;name&quot;, &quot;timestamp&quot;) WHERE &quot;status&quot; = 1
idx = Article.index(Article.name, Article.timestamp).where(Article.status == 1)
Article.add_index(idx)
# CREATE UNIQUE INDEX ... ON &quot;article&quot; (&quot;timestamp&quot; DESC, &quot;flags&quot; &amp; 2)
ts_flags_idx = Article.index(
    Article.timestamp.desc(),
    Article.flags.bin_and(2),
    unique=True)
Article.add_index(ts_flags_idx)
# You can also specify a list of fields and use the same keyword
# arguments that the ModelIndex constructor accepts:
Article.add_index(
    Article.name,
    Article.timestamp.desc(),
    where=(Article.status == 1))
# Or even specify a SQL query directly:
Article.add_index(SQL('CREATE INDEX ...'))
</pre>

<dl> 
<dt><b>dependencies([search_nullable=False])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>search_nullable</b> (<i>bool</i>) -- Search models related via a nullable foreign key</dd> 
<dt><b>Return type</b></dt> 
<dd>Generator expression yielding queries and foreign key fields.</dd>
</dl>
<p>Generate a list of queries of dependent models. Yields a 2-tuple containing the query and corresponding foreign key field. Useful for searching dependencies of a model, i.e. things that would be orphaned in the event of a delete.</p>

<dl> 
<dt><b>__iter__()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>a <b>ModelSelect</b> for the given class.</dd>
</dl>
<p>Convenience function for iterating over all instances of a model.</p>
<p>Example:</p> 
<pre>Setting.insert_many([
    {'key': 'host', 'value': '192.168.1.2'},
    {'key': 'port': 'value': '1337'},
    {'key': 'user': 'value': 'nuggie'}]).execute()
# Load settings from db into dict.
settings = {setting.key: setting.value for setting in Setting}
</pre>

<dl> 
<dt><b>__len__()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>Count of rows in table.</dd>
</dl>
<p>Example:</p> 
<pre>n_accounts = len(Account)
# Is equivalent to:
n_accounts = Account.select().count()
</pre>
<dl> 
<dt><b>class ModelAlias(model[, alias=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>model</b> (<i>Model</i>) -- Model class to reference.</li> <li><b>alias</b> (<i>str</i>) -- (optional) name for alias.</li>
</ul>
<p>Provide a separate reference to a model in a query.</p><dl> 
<dt><b>class ModelSelect(model, fields_or_models)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>model</b> (<i>Model</i>) -- Model class to select.</li> <li><b>fields_or_models</b> -- List of fields or model classes to select.</li>
</ul>
<p>Model-specific implementation of SELECT query.</p> <dl> 
<dt><b>switch([ctx=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>ctx</b> -- A <b>Model</b>, <b>ModelAlias</b>, subquery, or other object that was joined-on.</dd>
</dl>
<p>Switch the <i>join context</i> - the source which subsequent calls to <b>join()</b> will be joined against. Used for specifying multiple joins against a single table.</p>
<p>If the <b>ctx</b> is not given, then the query's model will be used.</p>
<p>The following example selects from tweet and joins on both user and tweet-flag:</p> 
<pre>sq = Tweet.select().join(User).switch(Tweet).join(TweetFlag)
# Equivalent (since Tweet is the query's model)
sq = Tweet.select().join(User).switch().join(TweetFlag)
</pre>

<dl> 
<dt><b>objects([constructor=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>constructor</b> -- Constructor (defaults to returning model instances)</dd>
</dl>
<p>Return result rows as objects created using the given constructor. The default behavior is to create model instances.</p>
<p><b>Note:</b></p> <p>This method can be used, when selecting field data from multiple sources/models, to make all data available as attributes on the model being queried (as opposed to constructing the graph of joined model instances). For very complex queries this can have a positive performance impact, especially iterating large result sets.</p><p>Similarly, you can use <b>dicts()</b>, <b>tuples()</b> or <b>namedtuples()</b> to achieve even more performance.</p>

<dl> 
<dt><b>join(dest[, join_type='INNER'[, on=None[, src=None[, attr=None]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>dest</b> -- A <b>Model</b>, <b>ModelAlias</b>, <b>Select</b> query, or other object to join to.</li> <li><b>join_type</b> (<i>str</i>) -- Join type, defaults to INNER.</li> <li><b>on</b> -- Join predicate or a <b>ForeignKeyField</b> to join on.</li> <li><b>src</b> -- Explicitly specify the source of the join. If not specified then the current <i>join context</i> will be used.</li> <li><b>attr</b> (<i>str</i>) -- Attribute to use when projecting columns from the joined model.</li>
</ul>
<p>Join with another table-like object.</p>
<p>Join type may be one of:</p> <ul> <li><b>JOIN.INNER</b></li> <li><b>JOIN.LEFT_OUTER</b></li> <li><b>JOIN.RIGHT_OUTER</b></li> <li><b>JOIN.FULL</b></li> <li><b>JOIN.FULL_OUTER</b></li> <li><b>JOIN.CROSS</b></li>
</ul>
<p>Example selecting tweets and joining on user in order to restrict to only those tweets made by &quot;admin&quot; users:</p> 
<pre>sq = Tweet.select().join(User).where(User.is_admin == True)
</pre>
<p>Example selecting users and joining on a particular foreign key field. See the example app for a real-life usage:</p> 
<pre>sq = User.select().join(Relationship, on=Relationship.to_user)
</pre>
<p>For an in-depth discussion of foreign-keys, joins and relationships between models, refer to Relationships and Joins.</p>

<dl> 
<dt><b>join_from(src, dest[, join_type='INNER'[, on=None[, attr=None]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>src</b> -- Source for join.</li> <li><b>dest</b> -- Table to join to.</li>
</ul>
<p>Use same parameter order as the non-model-specific <b>join()</b>. Bypasses the <i>join context</i> by requiring the join source to be specified.</p>

<dl> 
<dt><b>filter(*args, **kwargs)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>args</b> -- Zero or more <b>DQ</b> objects.</li> <li><b>kwargs</b> -- Django-style keyword-argument filters.</li>
</ul>
<p>Use Django-style filters to express a WHERE clause. Joins can be followed by chaining foreign-key fields. The supported operations are:</p> <ul> <li><b>eq</b> - equals</li> <li><b>ne</b> - not equals</li> <li><b>lt</b>, <b>lte</b> - less-than, less-than or equal-to</li> <li><b>gt</b>, <b>gte</b> - greater-than, greater-than or equal-to</li> <li><b>in</b> - IN set of values</li> <li><b>is</b> - IS (e.g. IS NULL).</li> <li><b>like</b>, <b>ilike</b> - LIKE and ILIKE (case-insensitive)</li> <li><b>regexp</b> - regular expression match</li>
</ul>
<p>Examples:</p> 
<pre># Get all tweets by user with username=&quot;peewee&quot;.
q = Tweet.filter(user__username='peewee')
# Get all posts that are draft or published, and written after 2023.
q = Post.filter(
    (DQ(status='draft') | DQ(status='published')),
    timestamp__gte=datetime.date(2023, 1, 1))
</pre>

<dl> 
<dt><b>prefetch(*subqueries[, prefetch_type=PREFETCH_TYPE.WHERE])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>subqueries</b> -- A list of <b>Model</b> classes or select queries to prefetch.</li> <li><b>prefetch_type</b> -- Query type to use for the subqueries.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a list of models with selected relations prefetched.</dd>
</dl>
<p>Execute the query, prefetching the given additional resources.</p>
<p>Prefetch type may be one of:</p> <ul> <li><b>PREFETCH_TYPE.WHERE</b></li> <li><b>PREFETCH_TYPE.JOIN</b></li>
</ul>
<p>See also <b>prefetch()</b> standalone function.</p>
<p>Example:</p> 
<pre># Fetch all Users and prefetch their associated tweets.
query = User.select().prefetch(Tweet)
for user in query:
    print(user.username)
    for tweet in user.tweets:
        print('  *', tweet.content)
</pre>
<p><b>Note:</b></p> <p>Because <b>prefetch</b> must reconstruct a graph of models, it is necessary to be sure that the foreign-key/primary-key of any related models are selected, so that the related objects can be mapped correctly.</p><dl> 
<dt><b>prefetch(sq, *subqueries[, prefetch_type=PREFETCH_TYPE.WHERE])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>sq</b> -- Query to use as starting-point.</li> <li><b>subqueries</b> -- One or more models or <b>ModelSelect</b> queries to eagerly fetch.</li> <li><b>prefetch_type</b> -- Query type to use for the subqueries.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a list of models with selected relations prefetched.</dd>
</dl>
<p>Eagerly fetch related objects, allowing efficient querying of multiple tables when a 1-to-many relationship exists. The prefetch type changes how the subqueries are constructed which may be desirable dependending on the database engine in use.</p> <p>Prefetch type may be one of:</p>
<ul> <li><b>PREFETCH_TYPE.WHERE</b></li> <li><b>PREFETCH_TYPE.JOIN</b></li>
</ul>
<p>For example, it is simple to query a many-to-1 relationship efficiently:</p> 
<pre>query = (Tweet
         .select(Tweet, User)
         .join(User))
for tweet in query:
    # Looking up tweet.user.username does not require a query since
    # the related user's columns were selected.
    print(tweet.user.username, '-&gt;', tweet.content)
</pre>
<p>To efficiently do the inverse, query users and their tweets, you can use prefetch:</p> 
<pre>query = User.select()
for user in prefetch(query, Tweet):
    print(user.username)
    for tweet in user.tweets:  # Does not require additional query.
        print('    ', tweet.content)
</pre>
<p><b>Note:</b></p> <p>Because <b>prefetch</b> must reconstruct a graph of models, it is necessary to be sure that the foreign-key/primary-key of any related models are selected, so that the related objects can be mapped correctly.</p><h3>Query-builder Internals</h3> <dl> 
<dt><b>class AliasManager</b></dt> 
<dd>Manages the aliases assigned to <b>Source</b> objects in SELECT queries, so as to avoid ambiguous references when multiple sources are used in a single query.</dd>
</dl> <dl> 
<dt><b>add(source)</b></dt> 
<dd>Add a source to the AliasManager's internal registry at the current scope. The alias will be automatically generated using the following scheme (where each level of indentation refers to a new scope):</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>source</b> (<i>Source</i>) -- Make the manager aware of a new source. If the source has already been added, the call is a no-op.</dd>
</dl>

<dl> 
<dt><b>get(source[, any_depth=False])</b></dt> 
<dd>Return the alias for the source in the current scope. If the source does not have an alias, it will be given the next available alias.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>source</b> (<i>Source</i>) -- The source whose alias should be retrieved.</dd> 
<dt><b>Returns</b></dt> 
<dd>The alias already assigned to the source, or the next available alias.</dd> 
<dt><b>Return type</b></dt> 
<dd>str</dd>
</dl>

<dl> 
<dt><b>__setitem__(source, alias)</b></dt> 
<dd>Manually set the alias for the source at the current scope.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>source</b> (<i>Source</i>) -- The source for which we set the alias.</dd>
</dl>

<dl> 
<dt><b>push()</b></dt> 
<dd>Push a new scope onto the stack.</dd>
</dl>

<dl> 
<dt><b>pop()</b></dt> 
<dd>Pop scope from the stack.</dd>
</dl>
<dl> 
<dt><b>class State(scope[, parentheses=False[, subquery=False[, **kwargs]]])</b></dt> 
<dd>Lightweight object for representing the state at a given scope. During SQL generation, each object visited by the <b>Context</b> can inspect the state. The <b>State</b> class allows Peewee to do things like:</dd>
</dl> <ul> <li>Use a common interface for field types or SQL expressions, but use vendor-specific data-types or operators.</li> <li>Compile a <b>Column</b> instance into a fully-qualified attribute, as a named alias, etc, depending on the value of the <b>scope</b>.</li> <li>Ensure parentheses are used appropriately.</li>
</ul>

<dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>scope</b> (<i>int</i>) -- The scope rules to be applied while the state is active.</li> <li><b>parentheses</b> (<i>bool</i>) -- Wrap the contained SQL in parentheses.</li> <li><b>subquery</b> (<i>bool</i>) -- Whether the current state is a child of an outer query.</li> <li><b>kwargs</b> (<i>dict</i>) -- Arbitrary settings which should be applied in the current state.</li>
</ul>
<dl> 
<dt><b>class Context(**settings)</b></dt> 
<dd>Converts Peewee structures into parameterized SQL queries. <p>Peewee structures should all implement a <i>__sql__</i> method, which will be called by the <i>Context</i> class during SQL generation. The <i>__sql__</i> method accepts a single parameter, the <i>Context</i> instance, which allows for recursive descent and introspection of scope and state.</p> </dd>
</dl> <dl> 
<dt><b>scope</b></dt> 
<dd>Return the currently-active scope rules.</dd>
</dl>

<dl> 
<dt><b>parentheses</b></dt> 
<dd>Return whether the current state is wrapped in parentheses.</dd>
</dl>

<dl> 
<dt><b>subquery</b></dt> 
<dd>Return whether the current state is the child of another query.</dd>
</dl>

<dl> 
<dt><b>scope_normal([**kwargs])</b></dt> 
<dd>The default scope. Sources are referred to by alias, columns by dotted-path from the source.</dd>
</dl>

<dl> 
<dt><b>scope_source([**kwargs])</b></dt> 
<dd>Scope used when defining sources, e.g. in the column list and FROM clause of a SELECT query. This scope is used for defining the fully-qualified name of the source and assigning an alias.</dd>
</dl>

<dl> 
<dt><b>scope_values([**kwargs])</b></dt> 
<dd>Scope used for UPDATE, INSERT or DELETE queries, where instead of referencing a source by an alias, we refer to it directly. Similarly, since there is a single table, columns do not need to be referenced by dotted-path.</dd>
</dl>

<dl> 
<dt><b>scope_cte([**kwargs])</b></dt> 
<dd>Scope used when generating the contents of a common-table-expression. Used after a WITH statement, when generating the definition for a CTE (as opposed to merely a reference to one).</dd>
</dl>

<dl> 
<dt><b>scope_column([**kwargs])</b></dt> 
<dd>Scope used when generating SQL for a column. Ensures that the column is rendered with it's correct alias. Was needed because when referencing the inner projection of a sub-select, Peewee would render the full SELECT query as the &quot;source&quot; of the column (instead of the query's alias + . + column). This scope allows us to avoid rendering the full query when we only need the alias.</dd>
</dl>

<dl> 
<dt><b>sql(obj)</b></dt> 
<dd>Append a composable Node object, sub-context, or other object to the query AST. Python values, such as integers, strings, floats, etc. are treated as parameterized values.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>The updated Context object.</dd>
</dl>

<dl> 
<dt><b>literal(keyword)</b></dt> 
<dd>Append a string-literal to the current query AST.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>The updated Context object.</dd>
</dl>

<dl> 
<dt><b>parse(node)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>node</b> (<i>Node</i>) -- Instance of a Node subclass.</dd> 
<dt><b>Returns</b></dt> 
<dd>a 2-tuple consisting of (sql, parameters).</dd>
</dl>
<p>Convert the given node to a SQL AST and return a 2-tuple consisting of the SQL query and the parameters.</p>

<dl> 
<dt><b>query()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>a 2-tuple consisting of (sql, parameters) for the context.</dd>
</dl>
<h3>Constants and Helpers</h3> <dl> 
<dt><b>class Proxy</b></dt> 
<dd>Create a proxy or placeholder for another object.</dd>
</dl> <dl> 
<dt><b>initialize(obj)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>obj</b> -- Object to proxy to.</dd>
</dl>
<p>Bind the proxy to the given object. Afterwards all attribute lookups and method calls on the proxy will be sent to the given object.</p>
<p>Any callbacks that have been registered will be called.</p>

<dl> 
<dt><b>attach_callback(callback)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>callback</b> -- A function that accepts a single parameter, the bound object.</dd> 
<dt><b>Returns</b></dt> 
<dd>self</dd>
</dl>
<p>Add a callback to be executed when the proxy is initialized.</p>
<dl> 
<dt><b>class DatabaseProxy</b></dt> 
<dd>Proxy subclass that is suitable to use as a placeholder for a <b>Database</b> instance. <p>See Dynamically defining a database for details on usage.</p> </dd>
</dl><dl> 
<dt><b>chunked(iterable, n)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>iterable</b> -- an iterable that is the source of the data to be chunked.</li> <li><b>n</b> (<i>int</i>) -- chunk size</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a new iterable that yields <i>n</i>-length chunks of the source data.</dd>
</dl>
<p>Efficient implementation for breaking up large lists of data into smaller-sized chunks.</p>
<p>Usage:</p> 
<pre>it = range(10)  # An iterable that yields 0...9.
# Break the iterable into chunks of length 4.
for chunk in chunked(it, 4):
    print(', '.join(str(num) for num in chunk))
# PRINTS:
# 0, 1, 2, 3
# 4, 5, 6, 7
# 8, 9
</pre>
<h3>SQLite Extensions</h3>
<p>The default <b>SqliteDatabase</b> already includes many SQLite-specific features:</p> <ul> <li>General notes on using SQLite.</li> <li>Configuring SQLite using PRAGMA statements.</li> <li>User-defined functions, aggregate and collations.</li> <li>Locking modes for transactions.</li>
</ul><p>The <b>playhouse.sqlite_ext</b> includes even more SQLite features, including:</p> <ul> <li>Full-text search</li> <li>JSON extension integration</li> <li>Closure table extension support</li> <li>LSM1 extension support</li> <li>User-defined table functions</li> <li>Support for online backups using backup API: <b>backup_to_file()</b></li> <li>BLOB API support, for efficient binary data storage.</li> <li>Additional helpers, including bloom filter, more.</li>
</ul><h3>Getting started</h3>
<p>To get started with the features described in this document, you will want to use the <b>SqliteExtDatabase</b> class from the <b>playhouse.sqlite_ext</b> module. Furthermore, some features require the <b>playhouse._sqlite_ext</b> C extension -- these features will be noted in the documentation.</p>
<p>Instantiating a <b>SqliteExtDatabase</b>:</p> 
<pre>from playhouse.sqlite_ext import SqliteExtDatabase
db = SqliteExtDatabase('my_app.db', pragmas=(
    ('cache_size', -1024 * 64),  # 64MB page-cache.
    ('journal_mode', 'wal'),  # Use WAL-mode (you should always use this!).
    ('foreign_keys', 1)))  # Enforce foreign-key constraints.
</pre>
<h3>APIs</h3> <dl> 
<dt><b>class SqliteExtDatabase(database[, pragmas=None[, timeout=5[, c_extensions=None[, rank_functions=True[, hash_functions=False[, regexp_function=False[, bloomfilter=False]]]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>pragmas</b> (<i>list</i>) -- A list of 2-tuples containing pragma key and value to set every time a connection is opened.</li> <li><b>timeout</b> -- Set the busy-timeout on the SQLite driver (in seconds).</li> <li><b>c_extensions</b> (<i>bool</i>) -- Declare that C extension speedups must/must-not be used. If set to <b>True</b> and the extension module is not available, will raise an <b>ImproperlyConfigured</b> exception.</li> <li><b>rank_functions</b> (<i>bool</i>) -- Make search result ranking functions available.</li> <li><b>hash_functions</b> (<i>bool</i>) -- Make hashing functions available (md5, sha1, etc).</li> <li><b>regexp_function</b> (<i>bool</i>) -- Make the REGEXP function available.</li> <li><b>bloomfilter</b> (<i>bool</i>) -- Make the bloom filter available.</li>
</ul>
<p>Extends <b>SqliteDatabase</b> and inherits methods for declaring user-defined functions, pragmas, etc.</p><dl> 
<dt><b>class CSqliteExtDatabase(database[, pragmas=None[, timeout=5[, c_extensions=None[, rank_functions=True[, hash_functions=False[, regexp_function=False[, bloomfilter=False[, replace_busy_handler=False]]]]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>pragmas</b> (<i>list</i>) -- A list of 2-tuples containing pragma key and value to set every time a connection is opened.</li> <li><b>timeout</b> -- Set the busy-timeout on the SQLite driver (in seconds).</li> <li><b>c_extensions</b> (<i>bool</i>) -- Declare that C extension speedups must/must-not be used. If set to <b>True</b> and the extension module is not available, will raise an <b>ImproperlyConfigured</b> exception.</li> <li><b>rank_functions</b> (<i>bool</i>) -- Make search result ranking functions available.</li> <li><b>hash_functions</b> (<i>bool</i>) -- Make hashing functions available (md5, sha1, etc).</li> <li><b>regexp_function</b> (<i>bool</i>) -- Make the REGEXP function available.</li> <li><b>bloomfilter</b> (<i>bool</i>) -- Make the bloom filter available.</li> <li><b>replace_busy_handler</b> (<i>bool</i>) -- Use a smarter busy-handler implementation.</li>
</ul>
<p>Extends <b>SqliteExtDatabase</b> and requires that the <b>playhouse._sqlite_ext</b> extension module be available.</p> <dl> 
<dt><b>on_commit(fn)</b></dt> 
<dd>Register a callback to be executed whenever a transaction is committed on the current connection. The callback accepts no parameters and the return value is ignored. <p>However, if the callback raises a <b>ValueError</b>, the transaction will be aborted and rolled-back.</p> <p>Example:</p> </dd>
</dl> 
<pre>db = CSqliteExtDatabase(':memory:')
@db.on_commit
def on_commit():
    logger.info('COMMITing changes')
</pre>

<dl> 
<dt><b>on_rollback(fn)</b></dt> 
<dd>Register a callback to be executed whenever a transaction is rolled back on the current connection. The callback accepts no parameters and the return value is ignored. <p>Example:</p> </dd>
</dl> 
<pre>@db.on_rollback
def on_rollback():
    logger.info('Rolling back changes')
</pre>

<dl> 
<dt><b>on_update(fn)</b></dt> 
<dd>Register a callback to be executed whenever the database is written to (via an <i>UPDATE</i>, <i>INSERT</i> or <i>DELETE</i> query). The callback should accept the following parameters:</dd>
</dl> <ul> <li><b>query</b> - the type of query, either <i>INSERT</i>, <i>UPDATE</i> or <i>DELETE</i>.</li> <li>database name - the default database is named <i>main</i>.</li> <li>table name - name of table being modified.</li> <li>rowid - the rowid of the row being modified.</li>
</ul>
<p>The callback's return value is ignored.</p>
<p>Example:</p> 
<pre>db = CSqliteExtDatabase(':memory:')
@db.on_update
def on_update(query_type, db, table, rowid):
    # e.g. INSERT row 3 into table users.
    logger.info('%s row %s into table %s', query_type, rowid, table)
</pre>

<dl> 
<dt><b>changes()</b></dt> 
<dd>Return the number of rows modified in the currently-open transaction.</dd>
</dl>

<dl> 
<dt><b>autocommit</b></dt> 
<dd>Property which returns a boolean indicating if autocommit is enabled. By default, this value will be <b>True</b> except when inside a transaction (or <b>atomic()</b> block). <p>Example:</p> </dd>
</dl> 
<pre>&gt;&gt;&gt; db = CSqliteExtDatabase(':memory:')
&gt;&gt;&gt; db.autocommit
True
&gt;&gt;&gt; with db.atomic():
...     print(db.autocommit)
...
False
&gt;&gt;&gt; db.autocommit
True
</pre>

<dl> 
<dt><b>backup(destination[, pages=None, name=None, progress=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>destination</b> (<i>SqliteDatabase</i>) -- Database object to serve as destination for the backup.</li> <li><b>pages</b> (<i>int</i>) -- Number of pages per iteration. Default value of -1 indicates all pages should be backed-up in a single step.</li> <li><b>name</b> (<i>str</i>) -- Name of source database (may differ if you used ATTACH DATABASE to load multiple databases). Defaults to &quot;main&quot;.</li> <li><b>progress</b> -- Progress callback, called with three parameters: the number of pages remaining, the total page count, and whether the backup is complete.</li>
</ul>
<p>Example:</p> 
<pre>master = CSqliteExtDatabase('master.db')
replica = CSqliteExtDatabase('replica.db')
# Backup the contents of master to replica.
master.backup(replica)
</pre>

<dl> 
<dt><b>backup_to_file(filename[, pages, name, progress])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>filename</b> -- Filename to store the database backup.</li> <li><b>pages</b> (<i>int</i>) -- Number of pages per iteration. Default value of -1 indicates all pages should be backed-up in a single step.</li> <li><b>name</b> (<i>str</i>) -- Name of source database (may differ if you used ATTACH DATABASE to load multiple databases). Defaults to &quot;main&quot;.</li> <li><b>progress</b> -- Progress callback, called with three parameters: the number of pages remaining, the total page count, and whether the backup is complete.</li>
</ul>
<p>Backup the current database to a file. The backed-up data is not a database dump, but an actual SQLite database file.</p>
<p>Example:</p> 
<pre>db = CSqliteExtDatabase('app.db')
def nightly_backup():
    filename = 'backup-%s.db' % (datetime.date.today())
    db.backup_to_file(filename)
</pre>

<dl> 
<dt><b>blob_open(table, column, rowid[, read_only=False])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Name of table containing data.</li> <li><b>column</b> (<i>str</i>) -- Name of column containing data.</li> <li><b>rowid</b> (<i>int</i>) -- ID of row to retrieve.</li> <li><b>read_only</b> (<i>bool</i>) -- Open the blob for reading only.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>Blob</b> instance which provides efficient access to the underlying binary data.</dd> 
<dt><b>Return type</b></dt> 
<dd>Blob</dd>
</dl>
<p>See <b>Blob</b> and <b>ZeroBlob</b> for more information.</p>
<p>Example:</p> 
<pre>class Image(Model):
    filename = TextField()
    data = BlobField()
buf_size = 1024 * 1024 * 8  # Allocate 8MB for storing file.
rowid = Image.insert({Image.filename: 'thefile.jpg',
                      Image.data: ZeroBlob(buf_size)}).execute()
# Open the blob, returning a file-like object.
blob = db.blob_open('image', 'data', rowid)
# Write some data to the blob.
blob.write(image_data)
img_size = blob.tell()
# Read the data back out of the blob.
blob.seek(0)
image_data = blob.read(img_size)
</pre>
<dl> 
<dt><b>class RowIDField</b></dt> 
<dd>Primary-key field that corresponds to the SQLite <b>rowid</b> field. For more information, see the SQLite documentation on rowid tables &lt;https://www.sqlite.org/rowidtable.html&gt;.. <p>Example:</p> </dd>
</dl> 
<pre>class Note(Model):
    rowid = RowIDField()  # Will be primary key.
    content = TextField()
    timestamp = TimestampField()
</pre>
<dl> 
<dt><b>class DocIDField</b></dt> 
<dd>Subclass of <b>RowIDField</b> for use on virtual tables that specifically use the convention of <b>docid</b> for the primary key. As far as I know this only pertains to tables using the FTS3 and FTS4 full-text search extensions. <p><b>Attention:</b></p> </dd>
</dl> <p>In FTS3 and FTS4, &quot;docid&quot; is simply an alias for &quot;rowid&quot;. To reduce confusion, it's probably best to just always use <b>RowIDField</b> and never use <b>DocIDField</b>.</p> 
<pre>class NoteIndex(FTSModel):
    docid = DocIDField()  # &quot;docid&quot; is used as an alias for &quot;rowid&quot;.
    content = SearchField()
    class Meta:
        database = db
</pre>
<dl> 
<dt><b>class AutoIncrementField</b></dt> 
<dd>SQLite, by default, may reuse primary key values after rows are deleted. To ensure that the primary key is <i>always</i> monotonically increasing, regardless of deletions, you should use <b>AutoIncrementField</b>. There is a small performance cost for this feature. For more information, see the SQLite docs on autoincrement &lt;https://sqlite.org/autoinc.html&gt;.</dd>
</dl><dl> 
<dt><b>class JSONField(json_dumps=None, json_loads=None, ...)</b></dt> 
<dd>Field class suitable for storing JSON data, with special methods designed to work with the json1 extension &lt;https://sqlite.org/json1.html&gt;. <p>SQLite 3.9.0 added JSON support &lt;https://www.sqlite.org/json1.html&gt; in the form of an extension library. The SQLite json1 extension provides a number of helper functions for working with JSON data. These APIs are exposed as methods of a special field-type, <b>JSONField</b>.</p> <p>To access or modify specific object keys or array indexes in a JSON structure, you can treat the <b>JSONField</b> as if it were a dictionary/list.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>json_dumps</b> -- (optional) function for serializing data to JSON strings. If not provided, will use the stdlib <b>json.dumps</b>.</li> <li><b>json_loads</b> -- (optional) function for de-serializing JSON to Python objects. If not provided, will use the stdlib <b>json.loads</b>.</li>
</ul>
<p><b>Note:</b></p> <p>To customize the JSON serialization or de-serialization, you can specify a custom <b>json_dumps</b> and <b>json_loads</b> callables. These functions should accept a single parameter: the object to serialize, and the JSON string, respectively. To modify the parameters of the stdlib JSON functions, you can use <b>functools.partial</b>:</p> 
<pre># Do not escape unicode code-points.
my_json_dumps = functools.partial(json.dumps, ensure_ascii=False)
class SomeModel(Model):
    # Specify our custom serialization function.
    json_data = JSONField(json_dumps=my_json_dumps)
</pre>
<p>Let's look at some examples of using the SQLite json1 extension with Peewee. Here we'll prepare a database and a simple model for testing the json1 extension &lt;http://sqlite.org/json1.html&gt;:</p> 
<pre>&gt;&gt;&gt; from playhouse.sqlite_ext import *
&gt;&gt;&gt; db = SqliteExtDatabase(':memory:')
&gt;&gt;&gt; class KV(Model):
...     key = TextField()
...     value = JSONField()
...     class Meta:
...         database = db
...
&gt;&gt;&gt; KV.create_table()
</pre>
<p>Storing data works as you might expect. There's no need to serialize dictionaries or lists as JSON, as this is done automatically by Peewee:</p> 
<pre>&gt;&gt;&gt; KV.create(key='a', value={'k1': 'v1'})
&lt;KV: 1&gt;
&gt;&gt;&gt; KV.get(KV.key == 'a').value
{'k1': 'v1'}
</pre>
<p>We can access specific parts of the JSON data using dictionary lookups:</p> 
<pre>&gt;&gt;&gt; KV.get(KV.value['k1'] == 'v1').key
'a'
</pre>
<p>It's possible to update a JSON value in-place using the <b>update()</b> method. Note that &quot;k1=v1&quot; is preserved:</p> 
<pre>&gt;&gt;&gt; KV.update(value=KV.value.update({'k2': 'v2', 'k3': 'v3'})).execute()
1
&gt;&gt;&gt; KV.get(KV.key == 'a').value
{'k1': 'v1', 'k2': 'v2', 'k3': 'v3'}
</pre>
<p>We can also update existing data atomically, or remove keys by setting their value to <b>None</b>. In the following example, we'll update the value of &quot;k1&quot; and remove &quot;k3&quot; (&quot;k2&quot; will not be modified):</p> 
<pre>&gt;&gt;&gt; KV.update(value=KV.value.update({'k1': 'v1-x', 'k3': None})).execute()
1
&gt;&gt;&gt; KV.get(KV.key == 'a').value
{'k1': 'v1-x', 'k2': 'v2'}
</pre>
<p>We can also set individual parts of the JSON data using the <b>set()</b> method:</p> 
<pre>&gt;&gt;&gt; KV.update(value=KV.value['k1'].set('v1')).execute()
1
&gt;&gt;&gt; KV.get(KV.key == 'a').value
{'k1': 'v1', 'k2': 'v2'}
</pre>
<p>The <b>set()</b> method can also be used with objects, in addition to scalar values:</p> 
<pre>&gt;&gt;&gt; KV.update(value=KV.value['k2'].set({'x2': 'y2'})).execute()
1
&gt;&gt;&gt; KV.get(KV.key == 'a').value
{'k1': 'v1', 'k2': {'x2': 'y2'}}
</pre>
<p>Individual parts of the JSON data can be removed atomically as well, using <b>remove()</b>:</p> 
<pre>&gt;&gt;&gt; KV.update(value=KV.value['k2'].remove()).execute()
1
&gt;&gt;&gt; KV.get(KV.key == 'a').value
{'k1': 'v1'}
</pre>
<p>We can also get the type of value stored at a specific location in the JSON data using the <b>json_type()</b> method:</p> 
<pre>&gt;&gt;&gt; KV.select(KV.value.json_type(), KV.value['k1'].json_type()).tuples()[:]
[('object', 'text')]
</pre>
<p>Let's add a nested value and then see how to iterate through it's contents recursively using the <b>tree()</b> method:</p> 
<pre>&gt;&gt;&gt; KV.create(key='b', value={'x1': {'y1': 'z1', 'y2': 'z2'}, 'x2': [1, 2]})
&lt;KV: 2&gt;
&gt;&gt;&gt; tree = KV.value.tree().alias('tree')
&gt;&gt;&gt; query = KV.select(KV.key, tree.c.fullkey, tree.c.value).from_(KV, tree)
&gt;&gt;&gt; query.tuples()[:]
[('a', '$', {'k1': 'v1'}),
 ('a', '$.k1', 'v1'),
 ('b', '$', {'x1': {'y1': 'z1', 'y2': 'z2'}, 'x2': [1, 2]}),
 ('b', '$.x2', [1, 2]),
 ('b', '$.x2[0]', 1),
 ('b', '$.x2[1]', 2),
 ('b', '$.x1', {'y1': 'z1', 'y2': 'z2'}),
 ('b', '$.x1.y1', 'z1'),
 ('b', '$.x1.y2', 'z2')]
</pre>
<p>The <b>tree()</b> and <b>children()</b> methods are powerful. For more information on how to utilize them, see the json1 extension documentation &lt;http://sqlite.org/json1.html#jtree&gt;.</p>
<p>Also note, that <b>JSONField</b> lookups can be chained:</p> 
<pre>&gt;&gt;&gt; query = KV.select().where(KV.value['x1']['y1'] == 'z1')
&gt;&gt;&gt; for obj in query:
...     print(obj.key, obj.value)
...
'b', {'x1': {'y1': 'z1', 'y2': 'z2'}, 'x2': [1, 2]}
</pre>
<p>For more information, refer to the sqlite json1 documentation &lt;http://sqlite.org/json1.html&gt;.</p> <dl> 
<dt><b>__getitem__(item)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>item</b> -- Access a specific key or array index in the JSON data.</dd> 
<dt><b>Returns</b></dt> 
<dd>a special object exposing access to the JSON data.</dd> 
<dt><b>Return type</b></dt> 
<dd>JSONPath</dd>
</dl>
<p>Access a specific key or array index in the JSON data. Returns a <b>JSONPath</b> object, which exposes convenient methods for reading or modifying a particular part of a JSON object.</p>
<p>Example:</p> 
<pre># If metadata contains {&quot;tags&quot;: [&quot;list&quot;, &quot;of&quot;, &quot;tags&quot;]}, we can
# extract the first tag in this way:
Post.select(Post, Post.metadata['tags'][0].alias('first_tag'))
</pre>
<p>For more examples see the <b>JSONPath</b> API documentation.</p>

<dl> 
<dt><b>extract(*paths)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>paths</b> -- One or more JSON paths to extract.</dd>
</dl>
<p>Extract the value(s) at the specified JSON paths. If multiple paths are provided, then Sqlite will return the values as a <b>list</b>.</p>

<dl> 
<dt><b>extract_json(path)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>path</b> (<i>str</i>) -- JSON path</dd>
</dl>
<p>Extract the value at the specified path as a JSON data-type. This corresponds to the <b>-&gt;</b> operator added in Sqlite 3.38.</p>

<dl> 
<dt><b>extract_text(path)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>path</b> (<i>str</i>) -- JSON path</dd>
</dl>
<p>Extract the value at the specified path as a SQL data-type. This corresponds to the <b>-&gt;&gt;</b> operator added in Sqlite 3.38.</p>

<dl> 
<dt><b>set(value[, as_json=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>value</b> -- a scalar value, list, or dictionary.</li> <li><b>as_json</b> (<i>bool</i>) -- force the value to be treated as JSON, in which case it will be serialized as JSON in Python beforehand. By default, lists and dictionaries are treated as JSON to be serialized, while strings and integers are passed as-is.</li>
</ul>
<p>Set the value stored in a <b>JSONField</b>.</p>
<p>Uses the json_set() &lt;http://sqlite.org/json1.html#jset&gt; function from the json1 extension.</p>

<dl> 
<dt><b>replace(value[, as_json=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>value</b> -- a scalar value, list, or dictionary.</li> <li><b>as_json</b> (<i>bool</i>) -- force the value to be treated as JSON, in which case it will be serialized as JSON in Python beforehand. By default, lists and dictionaries are treated as JSON to be serialized, while strings and integers are passed as-is.</li>
</ul>
<p>Replace the existing value stored in a <b>JSONField</b>.</p>
<p>Uses the json_replace() &lt;http://sqlite.org/json1.html#jset&gt; function from the json1 extension.</p>

<dl> 
<dt><b>insert(value[, as_json=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>value</b> -- a scalar value, list, or dictionary.</li> <li><b>as_json</b> (<i>bool</i>) -- force the value to be treated as JSON, in which case it will be serialized as JSON in Python beforehand. By default, lists and dictionaries are treated as JSON to be serialized, while strings and integers are passed as-is.</li>
</ul>
<p>Insert value into <b>JSONField</b>.</p>
<p>Uses the json_insert() &lt;http://sqlite.org/json1.html#jset&gt; function from the json1 extension.</p>

<dl> 
<dt><b>append(value[, as_json=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>value</b> -- a scalar value, list, or dictionary.</li> <li><b>as_json</b> (<i>bool</i>) -- force the value to be treated as JSON, in which case it will be serialized as JSON in Python beforehand. By default, lists and dictionaries are treated as JSON to be serialized, while strings and integers are passed as-is.</li>
</ul>
<p>Append to the array stored in a <b>JSONField</b>.</p>
<p>Uses the json_set() &lt;http://sqlite.org/json1.html#jset&gt; function from the json1 extension.</p>

<dl> 
<dt><b>update(data)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>data</b> -- a scalar value, list or dictionary to merge with the data currently stored in a <b>JSONField</b>. To remove a particular key, set that key to <b>None</b> in the updated data.</dd>
</dl>
<p>Merge new data into the JSON value using the RFC-7396 MergePatch algorithm to apply a patch (<b>data</b> parameter) against the column data. MergePatch can add, modify, or delete elements of a JSON object, which means <b>update()</b> is a generalized replacement for both <b>set()</b> and <b>remove()</b>. MergePatch treats JSON array objects as atomic, so <b>update()</b> cannot append to an array, nor modify individual elements of an array.</p>
<p>For more information as well as examples, see the SQLite json_patch() &lt;http://sqlite.org/json1.html#jpatch&gt; function documentation.</p>

<dl> 
<dt><b>remove()</b></dt> 
<dd>Remove the data stored in the <b>JSONField</b>. <p>Uses the json_remove &lt;https://www.sqlite.org/json1.html#jrm&gt; function from the json1 extension.</p> </dd>
</dl>

<dl> 
<dt><b>json_type()</b></dt> 
<dd>Return a string identifying the type of value stored in the column. <p>The type returned will be one of:</p> </dd>
</dl> <ul> <li>object</li> <li>array</li> <li>integer</li> <li>real</li> <li>true</li> <li>false</li> <li>text</li> <li>null &lt;-- the string &quot;null&quot; means an actual NULL value</li> <li>NULL &lt;-- an actual NULL value means the path was not found</li>
</ul>
<p>Uses the json_type &lt;https://www.sqlite.org/json1.html#jtype&gt; function from the json1 extension.</p>

<dl> 
<dt><b>length()</b></dt> 
<dd>Return the length of the array stored in the column. <p>Uses the json_array_length &lt;https://www.sqlite.org/json1.html#jarraylen&gt; function from the json1 extension.</p> </dd>
</dl>

<dl> 
<dt><b>children()</b></dt> 
<dd>The <b>children</b> function corresponds to <b>json_each</b>, a table-valued function that walks the JSON value provided and returns the immediate children of the top-level array or object. If a path is specified, then that path is treated as the top-most element. <p>The rows returned by calls to <b>children()</b> have the following attributes:</p> </dd>
</dl> <ul> <li><b>key</b>: the key of the current element relative to its parent.</li> <li><b>value</b>: the value of the current element.</li> <li><b>type</b>: one of the data-types (see <b>json_type()</b>).</li> <li><b>atom</b>: the scalar value for primitive types, <b>NULL</b> for arrays and objects.</li> <li><b>id</b>: a unique ID referencing the current node in the tree.</li> <li><b>parent</b>: the ID of the containing node.</li> <li><b>fullkey</b>: the full path describing the current element.</li> <li><b>path</b>: the path to the container of the current row.</li>
</ul>
<p>Internally this method uses the json_each &lt;https://www.sqlite.org/json1.html#jeach&gt; (documentation link) function from the json1 extension.</p>
<p>Example usage (compare to <b>tree()</b> method):</p> 
<pre>class KeyData(Model):
    key = TextField()
    data = JSONField()
KeyData.create(key='a', data={'k1': 'v1', 'x1': {'y1': 'z1'}})
KeyData.create(key='b', data={'x1': {'y1': 'z1', 'y2': 'z2'}})
# We will query the KeyData model for the key and all the
# top-level keys and values in it's data field.
kd = KeyData.data.children().alias('children')
query = (KeyData
         .select(kd.c.key, kd.c.value, kd.c.fullkey)
         .from_(KeyData, kd)
         .order_by(kd.c.key)
         .tuples())
print(query[:])
# PRINTS:
[('a', 'k1', 'v1',                    '$.k1'),
 ('a', 'x1', '{&quot;y1&quot;:&quot;z1&quot;}',           '$.x1'),
 ('b', 'x1', '{&quot;y1&quot;:&quot;z1&quot;,&quot;y2&quot;:&quot;z2&quot;}', '$.x1')]
</pre>

<dl> 
<dt><b>tree()</b></dt> 
<dd>The <b>tree</b> function corresponds to <b>json_tree</b>, a table-valued function that recursively walks the JSON value provided and returns information about the keys at each level. If a path is specified, then that path is treated as the top-most element. <p>The rows returned by calls to <b>tree()</b> have the same attributes as rows returned by calls to <b>children()</b>:</p> </dd>
</dl> <ul> <li><b>key</b>: the key of the current element relative to its parent.</li> <li><b>value</b>: the value of the current element.</li> <li><b>type</b>: one of the data-types (see <b>json_type()</b>).</li> <li><b>atom</b>: the scalar value for primitive types, <b>NULL</b> for arrays and objects.</li> <li><b>id</b>: a unique ID referencing the current node in the tree.</li> <li><b>parent</b>: the ID of the containing node.</li> <li><b>fullkey</b>: the full path describing the current element.</li> <li><b>path</b>: the path to the container of the current row.</li>
</ul>
<p>Internally this method uses the json_tree &lt;https://www.sqlite.org/json1.html#jtree&gt; (documentation link) function from the json1 extension.</p>
<p>Example usage:</p> 
<pre>class KeyData(Model):
    key = TextField()
    data = JSONField()
KeyData.create(key='a', data={'k1': 'v1', 'x1': {'y1': 'z1'}})
KeyData.create(key='b', data={'x1': {'y1': 'z1', 'y2': 'z2'}})
# We will query the KeyData model for the key and all the
# keys and values in it's data field, recursively.
kd = KeyData.data.tree().alias('tree')
query = (KeyData
         .select(kd.c.key, kd.c.value, kd.c.fullkey)
         .from_(KeyData, kd)
         .order_by(kd.c.key)
         .tuples())
print(query[:])
# PRINTS:
[('a',  None,  '{&quot;k1&quot;:&quot;v1&quot;,&quot;x1&quot;:{&quot;y1&quot;:&quot;z1&quot;}}', '$'),
 ('b',  None,  '{&quot;x1&quot;:{&quot;y1&quot;:&quot;z1&quot;,&quot;y2&quot;:&quot;z2&quot;}}', '$'),
 ('a',  'k1',  'v1',                           '$.k1'),
 ('a',  'x1',  '{&quot;y1&quot;:&quot;z1&quot;}',                  '$.x1'),
 ('b',  'x1',  '{&quot;y1&quot;:&quot;z1&quot;,&quot;y2&quot;:&quot;z2&quot;}',        '$.x1'),
 ('a',  'y1',  'z1',                           '$.x1.y1'),
 ('b',  'y1',  'z1',                           '$.x1.y1'),
 ('b',  'y2',  'z2',                           '$.x1.y2')]
</pre>
<dl> 
<dt><b>class JSONPath(field[, path=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>field</b> (<i>JSONField</i>) -- the field object we intend to access.</li> <li><b>path</b> (<i>tuple</i>) -- Components comprising the JSON path.</li>
</ul>
<p>A convenient, Pythonic way of representing JSON paths for use with <b>JSONField</b>.</p>
<p>The <b>JSONPath</b> object implements <b>__getitem__</b>, accumulating path components, which it can turn into the corresponding json-path expression.</p> <dl> 
<dt><b>__getitem__(item)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>item</b> -- Access a sub-key key or array index.</dd> 
<dt><b>Returns</b></dt> 
<dd>a <b>JSONPath</b> representing the new path.</dd>
</dl>
<p>Access a sub-key or array index in the JSON data. Returns a <b>JSONPath</b> object, which exposes convenient methods for reading or modifying a particular part of a JSON object.</p>
<p>Example:</p> 
<pre># If metadata contains {&quot;tags&quot;: [&quot;list&quot;, &quot;of&quot;, &quot;tags&quot;]}, we can
# extract the first tag in this way:
first_tag = Post.metadata['tags'][0]
query = (Post
         .select(Post, first_tag.alias('first_tag'))
         .order_by(first_tag))
</pre>

<dl> 
<dt><b>set(value[, as_json=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>value</b> -- a scalar value, list, or dictionary.</li> <li><b>as_json</b> (<i>bool</i>) -- force the value to be treated as JSON, in which case it will be serialized as JSON in Python beforehand. By default, lists and dictionaries are treated as JSON to be serialized, while strings and integers are passed as-is.</li>
</ul>
<p>Set the value at the given location in the JSON data.</p>
<p>Uses the json_set() &lt;http://sqlite.org/json1.html#jset&gt; function from the json1 extension.</p>

<dl> 
<dt><b>replace(value[, as_json=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>value</b> -- a scalar value, list, or dictionary.</li> <li><b>as_json</b> (<i>bool</i>) -- force the value to be treated as JSON, in which case it will be serialized as JSON in Python beforehand. By default, lists and dictionaries are treated as JSON to be serialized, while strings and integers are passed as-is.</li>
</ul>
<p>Replace the existing value at the given location in the JSON data.</p>
<p>Uses the json_replace() &lt;http://sqlite.org/json1.html#jset&gt; function from the json1 extension.</p>

<dl> 
<dt><b>insert(value[, as_json=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>value</b> -- a scalar value, list, or dictionary.</li> <li><b>as_json</b> (<i>bool</i>) -- force the value to be treated as JSON, in which case it will be serialized as JSON in Python beforehand. By default, lists and dictionaries are treated as JSON to be serialized, while strings and integers are passed as-is.</li>
</ul>
<p>Insert a new value at the given location in the JSON data.</p>
<p>Uses the json_insert() &lt;http://sqlite.org/json1.html#jset&gt; function from the json1 extension.</p>

<dl> 
<dt><b>append(value[, as_json=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>value</b> -- a scalar value, list, or dictionary.</li> <li><b>as_json</b> (<i>bool</i>) -- force the value to be treated as JSON, in which case it will be serialized as JSON in Python beforehand. By default, lists and dictionaries are treated as JSON to be serialized, while strings and integers are passed as-is.</li>
</ul>
<p>Append to the array stored at the given location in the JSON data.</p>
<p>Uses the json_set() &lt;http://sqlite.org/json1.html#jset&gt; function from the json1 extension.</p>

<dl> 
<dt><b>update(data)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>data</b> -- a scalar value, list or dictionary to merge with the data at the given location in the JSON data. To remove a particular key, set that key to <b>None</b> in the updated data.</dd>
</dl>
<p>Merge new data into the JSON value using the RFC-7396 MergePatch algorithm to apply a patch (<b>data</b> parameter) against the column data. MergePatch can add, modify, or delete elements of a JSON object, which means <b>update()</b> is a generalized replacement for both <b>set()</b> and <b>remove()</b>. MergePatch treats JSON array objects as atomic, so <b>update()</b> cannot append to an array, nor modify individual elements of an array.</p>
<p>For more information as well as examples, see the SQLite json_patch() &lt;http://sqlite.org/json1.html#jpatch&gt; function documentation.</p>

<dl> 
<dt><b>remove()</b></dt> 
<dd>Remove the data stored in at the given location in the JSON data. <p>Uses the json_type &lt;https://www.sqlite.org/json1.html#jrm&gt; function from the json1 extension.</p> </dd>
</dl>

<dl> 
<dt><b>json_type()</b></dt> 
<dd>Return a string identifying the type of value stored at the given location in the JSON data. <p>The type returned will be one of:</p> </dd>
</dl> <ul> <li>object</li> <li>array</li> <li>integer</li> <li>real</li> <li>true</li> <li>false</li> <li>text</li> <li>null &lt;-- the string &quot;null&quot; means an actual NULL value</li> <li>NULL &lt;-- an actual NULL value means the path was not found</li>
</ul>
<p>Uses the json_type &lt;https://www.sqlite.org/json1.html#jtype&gt; function from the json1 extension.</p>

<dl> 
<dt><b>length()</b></dt> 
<dd>Return the length of the array stored at the given location in the JSON data. <p>Uses the json_array_length &lt;https://www.sqlite.org/json1.html#jarraylen&gt; function from the json1 extension.</p> </dd>
</dl>

<dl> 
<dt><b>children()</b></dt> 
<dd>Table-valued function that exposes the direct descendants of a JSON object at the given location. See also <b>JSONField.children()</b>.</dd>
</dl>

<dl> 
<dt><b>tree()</b></dt> 
<dd>Table-valued function that exposes all descendants, recursively, of a JSON object at the given location. See also <b>JSONField.tree()</b>.</dd>
</dl>
<dl> 
<dt><b>class JSONBField(json_dumps=None, json_loads=None, ...)</b></dt> 
<dd>Field-class suitable for use with data stored on-disk in <b>jsonb</b> format (available starting Sqlite 3.45.0). This field-class should be used with care, as the data may be returned in it's encoded format depending on how you query it. For example:</dd>
</dl> 
<pre>&gt;&gt;&gt; KV.create(key='a', value={'k1': 'v1'})
&lt;KV: 1&gt;
&gt;&gt;&gt; KV.get(KV.key == 'a').value
b&quot;l'k1'v1&quot;
</pre>
<p>To get the JSON value, it is necessary to use <b>fn.json()</b> or the helper <b>JSONBField.json()</b> method:</p> 
<pre>&gt;&gt;&gt; kv = KV.select(KV.value.json()).get()
&gt;&gt;&gt; kv.value
{'k1': 'v1'}
</pre>
<dl> 
<dt><b>class JSONBPath(field[, path=None])</b></dt> 
<dd>Subclass of <b>JSONPath</b> for working with <b>jsonb</b> data.</dd>
</dl><dl> 
<dt><b>class SearchField([unindexed=False[, column_name=None]])</b></dt> 
<dd>Field-class to be used for columns on models representing full-text search virtual tables. The full-text search extensions prohibit the specification of any typing or constraints on columns. This behavior is enforced by the <b>SearchField</b>, which raises an exception if any configuration is attempted that would be incompatible with the full-text search extensions. <p>Example model for document search index (timestamp is stored in the table but it's data is not searchable):</p> </dd>
</dl> 
<pre>class DocumentIndex(FTSModel):
    title = SearchField()
    content = SearchField()
    tags = SearchField()
    timestamp = SearchField(unindexed=True)
</pre>

<dl> 
<dt><b>match(term)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>term</b> (<i>str</i>) -- full-text search query/terms</dd> 
<dt><b>Returns</b></dt> 
<dd>a <b>Expression</b> corresponding to the <b>MATCH</b> operator.</dd>
</dl>
<p>Sqlite's full-text search supports searching either the full table, including all indexed columns, <b>or</b> searching individual columns. The <b>match()</b> method can be used to restrict search to a single column:</p> 
<pre>class SearchIndex(FTSModel):
    title = SearchField()
    body = SearchField()
# Search *only* the title field and return results ordered by
# relevance, using bm25.
query = (SearchIndex
         .select(SearchIndex, SearchIndex.bm25().alias('score'))
         .where(SearchIndex.title.match('python'))
         .order_by(SearchIndex.bm25()))
</pre>
<p>To instead search <i>all</i> indexed columns, use the <b>FTSModel.match()</b> method:</p> 
<pre># Searches *both* the title and body and return results ordered by
# relevance, using bm25.
query = (SearchIndex
         .select(SearchIndex, SearchIndex.bm25().alias('score'))
         .where(SearchIndex.match('python'))
         .order_by(SearchIndex.bm25()))
</pre>

<dl> 
<dt><b>highlight(left, right)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>left</b> (<i>str</i>) -- opening tag for highlight, e.g. <b>'&lt;b&gt;'</b></li> <li><b>right</b> (<i>str</i>) -- closing tag for highlight, e.g. <b>'&lt;/b&gt;'</b></li>
</ul>
<p>When performing a search using the <b>MATCH</b> operator, FTS5 can return text highlighting matches in a given column.</p> 
<pre># Search for items matching string 'python' and return the title
# highlighted with square brackets.
query = (SearchIndex
         .search('python')
         .select(SearchIndex.title.highlight('[', ']').alias('hi')))
for result in query:
    print(result.hi)
# For example, might print:
# Learn [python] the hard way
</pre>

<dl> 
<dt><b>snippet(left, right, over_length='...', max_tokens=16)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>left</b> (<i>str</i>) -- opening tag for highlight, e.g. <b>'&lt;b&gt;'</b></li> <li><b>right</b> (<i>str</i>) -- closing tag for highlight, e.g. <b>'&lt;/b&gt;'</b></li> <li><b>over_length</b> (<i>str</i>) -- text to prepend or append when snippet exceeds the maximum number of tokens.</li> <li><b>max_tokens</b> (<i>int</i>) -- max tokens returned, <b>must be 1 - 64</b>.</li>
</ul>
<p>When performing a search using the <b>MATCH</b> operator, FTS5 can return text with a snippet containing the highlighted match in a given column.</p> 
<pre># Search for items matching string 'python' and return the title
# highlighted with square brackets.
query = (SearchIndex
         .search('python')
         .select(SearchIndex.title.snippet('[', ']').alias('snip')))
for result in query:
    print(result.snip)
</pre>
<dl> 
<dt><b>class VirtualModel</b></dt> 
<dd>Model class designed to be used to represent virtual tables. The default metadata settings are slightly different, to match those frequently used by virtual tables. <p>Metadata options:</p> </dd>
</dl> <ul> <li><b>arguments</b> - arguments passed to the virtual table constructor.</li> <li><b>extension_module</b> - name of extension to use for virtual table.</li> <li></li>
</ul> <dl> 
<dt><b><b>options</b> - a dictionary of settings to apply in virtual table</b></dt> 
<dd>constructor.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>primary_key</b> - defaults to <b>False</b>, indicating no primary key.</dd>
</dl>
<p>These all are combined in the following way:</p> 
<pre>CREATE VIRTUAL TABLE &lt;table_name&gt;
USING &lt;extension_module&gt;
([prefix_arguments, ...] fields, ... [arguments, ...], [options...])
</pre>
<dl> 
<dt><b>class FTSModel</b></dt> 
<dd>Subclass of <b>VirtualModel</b> to be used with the FTS3 and FTS4 &lt;https://sqlite.org/fts3.html&gt; full-text search extensions. <p>FTSModel subclasses should be defined normally, however there are a couple caveats:</p> </dd>
</dl> <ul> <li>Unique constraints, not null constraints, check constraints and foreign keys are not supported.</li> <li>Indexes on fields and multi-column indexes are ignored completely</li> <li>Sqlite will treat all column types as <b>TEXT</b> (although you can store other data types, Sqlite will treat them as text).</li> <li>FTS models contain a <b>rowid</b> field which is automatically created and managed by SQLite (unless you choose to explicitly set it during model creation). Lookups on this column <b>are fast and efficient</b>.</li>
</ul>
<p>Given these constraints, it is strongly recommended that all fields declared on an <b>FTSModel</b> subclass be instances of <b>SearchField</b> (though an exception is made for explicitly declaring a <b>RowIDField</b>). Using <b>SearchField</b> will help prevent you accidentally creating invalid column constraints. If you wish to store metadata in the index but would not like it to be included in the full-text index, then specify <b>unindexed=True</b> when instantiating the <b>SearchField</b>.</p>
<p>The only exception to the above is for the <b>rowid</b> primary key, which can be declared using <b>RowIDField</b>. Lookups on the <b>rowid</b> are very efficient. If you are using FTS4 you can also use <b>DocIDField</b>, which is an alias for the rowid (though there is no benefit to doing so).</p>
<p>Because of the lack of secondary indexes, it usually makes sense to use the <b>rowid</b> primary key as a pointer to a row in a regular table. For example:</p> 
<pre>class Document(Model):
    # Canonical source of data, stored in a regular table.
    author = ForeignKeyField(User, backref='documents')
    title = TextField(null=False, unique=True)
    content = TextField(null=False)
    timestamp = DateTimeField()
    class Meta:
        database = db
class DocumentIndex(FTSModel):
    # Full-text search index.
    rowid = RowIDField()
    title = SearchField()
    content = SearchField()
    class Meta:
        database = db
        # Use the porter stemming algorithm to tokenize content.
        options = {'tokenize': 'porter'}
</pre>
<p>To store a document in the document index, we will <b>INSERT</b> a row into the <b>DocumentIndex</b> table, manually setting the <b>rowid</b> so that it matches the primary-key of the corresponding <b>Document</b>:</p> 
<pre>def store_document(document):
    DocumentIndex.insert({
        DocumentIndex.rowid: document.id,
        DocumentIndex.title: document.title,
        DocumentIndex.content: document.content}).execute()
</pre>
<p>To perform a search and return ranked results, we can query the <b>Document</b> table and join on the <b>DocumentIndex</b>. This join will be efficient because lookups on an FTSModel's <b>rowid</b> field are fast:</p> 
<pre>def search(phrase):
    # Query the search index and join the corresponding Document
    # object on each search result.
    return (Document
            .select()
            .join(
                DocumentIndex,
                on=(Document.id == DocumentIndex.rowid))
            .where(DocumentIndex.match(phrase))
            .order_by(DocumentIndex.bm25()))
</pre>
<p><b>Warning:</b></p> <p>All SQL queries on <b>FTSModel</b> classes will be full-table scans <b>except</b> full-text searches and <b>rowid</b> lookups.</p><p>If the primary source of the content you are indexing exists in a separate table, you can save some disk space by instructing SQLite to not store an additional copy of the search index content. SQLite will still create the metadata and data-structures needed to perform searches on the content, but the content itself will not be stored in the search index.</p>
<p>To accomplish this, you can specify a table or column using the <b>content</b> option. The FTS4 documentation &lt;http://sqlite.org/fts3.html#section_6_2&gt; has more information.</p>
<p>Here is a short example illustrating how to implement this with peewee:</p> 
<pre>class Blog(Model):
    title = TextField()
    pub_date = DateTimeField(default=datetime.datetime.now)
    content = TextField()  # We want to search this.
    class Meta:
        database = db
class BlogIndex(FTSModel):
    content = SearchField()
    class Meta:
        database = db
        options = {'content': Blog.content}  # &lt;-- specify data source.
db.create_tables([Blog, BlogIndex])
# Now, we can manage content in the BlogIndex. To populate the
# search index:
BlogIndex.rebuild()
# Optimize the index.
BlogIndex.optimize()
</pre>
<p>The <b>content</b> option accepts either a single <b>Field</b> or a <b>Model</b> and can reduce the amount of storage used by the database file. However, content will need to be manually moved to/from the associated <b>FTSModel</b>.</p> <dl> 
<dt><b>classmethod match(term)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>term</b> -- Search term or expression.</dd>
</dl>
<p>Generate a SQL expression representing a search for the given term or expression in the table. SQLite uses the <b>MATCH</b> operator to indicate a full-text search.</p>
<p>Example:</p> 
<pre># Search index for &quot;search phrase&quot; and return results ranked
# by relevancy using the BM25 algorithm.
query = (DocumentIndex
         .select()
         .where(DocumentIndex.match('search phrase'))
         .order_by(DocumentIndex.bm25()))
for result in query:
    print('Result: %s' % result.title)
</pre>

<dl> 
<dt><b>classmethod search(term[, weights=None[, with_score=False[, score_alias='score'[, explicit_ordering=False]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>term</b> (<i>str</i>) -- Search term to use.</li> <li><b>weights</b> -- A list of weights for the columns, ordered with respect to the column's position in the table. <b>Or</b>, a dictionary keyed by the field or field name and mapped to a value.</li> <li><b>with_score</b> -- Whether the score should be returned as part of the <b>SELECT</b> statement.</li> <li><b>score_alias</b> (<i>str</i>) -- Alias to use for the calculated rank score. This is the attribute you will use to access the score if <b>with_score=True</b>.</li> <li><b>explicit_ordering</b> (<i>bool</i>) -- Order using full SQL function to calculate rank, as opposed to simply referencing the score alias in the ORDER BY clause.</li>
</ul>
<p>Shorthand way of searching for a term and sorting results by the quality of the match.</p>
<p><b>Note:</b></p> <p>This method uses a simplified algorithm for determining the relevance rank of results. For more sophisticated result ranking, use the <b>search_bm25()</b> method.</p> 
<pre># Simple search.
docs = DocumentIndex.search('search term')
for result in docs:
    print(result.title)
# More complete example.
docs = DocumentIndex.search(
    'search term',
    weights={'title': 2.0, 'content': 1.0},
    with_score=True,
    score_alias='search_score')
for result in docs:
    print(result.title, result.search_score)
</pre>

<dl> 
<dt><b>classmethod search_bm25(term[, weights=None[, with_score=False[, score_alias='score'[, explicit_ordering=False]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>term</b> (<i>str</i>) -- Search term to use.</li> <li><b>weights</b> -- A list of weights for the columns, ordered with respect to the column's position in the table. <b>Or</b>, a dictionary keyed by the field or field name and mapped to a value.</li> <li><b>with_score</b> -- Whether the score should be returned as part of the <b>SELECT</b> statement.</li> <li><b>score_alias</b> (<i>str</i>) -- Alias to use for the calculated rank score. This is the attribute you will use to access the score if <b>with_score=True</b>.</li> <li><b>explicit_ordering</b> (<i>bool</i>) -- Order using full SQL function to calculate rank, as opposed to simply referencing the score alias in the ORDER BY clause.</li>
</ul>
<p>Shorthand way of searching for a term and sorting results by the quality of the match using the BM25 algorithm.</p>
<p><b>Attention:</b></p> <p>The BM25 ranking algorithm is only available for FTS4. If you are using FTS3, use the <b>search()</b> method instead.</p>
<dl> 
<dt><b>classmethod search_bm25f(term[, weights=None[, with_score=False[, score_alias='score'[, explicit_ordering=False]]]])</b></dt> 
<dd>Same as <b>FTSModel.search_bm25()</b>, but using the BM25f variant of the BM25 ranking algorithm.</dd>
</dl>

<dl> 
<dt><b>classmethod search_lucene(term[, weights=None[, with_score=False[, score_alias='score'[, explicit_ordering=False]]]])</b></dt> 
<dd>Same as <b>FTSModel.search_bm25()</b>, but using the result ranking algorithm from the Lucene search engine.</dd>
</dl>

<dl> 
<dt><b>classmethod rank([col1_weight, col2_weight...coln_weight])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>col_weight</b> (<i>float</i>) -- (Optional) weight to give to the <i>ith</i> column of the model. By default all columns have a weight of <b>1.0</b>.</dd>
</dl>
<p>Generate an expression that will calculate and return the quality of the search match. This <b>rank</b> can be used to sort the search results. A higher rank score indicates a better match.</p>
<p>The <b>rank</b> function accepts optional parameters that allow you to specify weights for the various columns. If no weights are specified, all columns are considered of equal importance.</p>
<p><b>Note:</b></p> <p>The algorithm used by <b>rank()</b> is simple and relatively quick. For more sophisticated result ranking, use:</p>
<ul> <li><b>bm25()</b></li> <li><b>bm25f()</b></li> <li><b>lucene()</b></li>
</ul>
 
<pre>query = (DocumentIndex
         .select(
             DocumentIndex,
             DocumentIndex.rank().alias('score'))
         .where(DocumentIndex.match('search phrase'))
         .order_by(DocumentIndex.rank()))
for search_result in query:
    print(search_result.title, search_result.score)
</pre>

<dl> 
<dt><b>classmethod bm25([col1_weight, col2_weight...coln_weight])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>col_weight</b> (<i>float</i>) -- (Optional) weight to give to the <i>ith</i> column of the model. By default all columns have a weight of <b>1.0</b>.</dd>
</dl>
<p>Generate an expression that will calculate and return the quality of the search match using the BM25 algorithm &lt;https://en.wikipedia.org/wiki/Okapi_BM25&gt;. This value can be used to sort the search results, with higher scores corresponding to better matches.</p>
<p>Like <b>rank()</b>, <b>bm25</b> function accepts optional parameters that allow you to specify weights for the various columns. If no weights are specified, all columns are considered of equal importance.</p>
<p><b>Attention:</b></p> <p>The BM25 result ranking algorithm requires FTS4. If you are using FTS3, use <b>rank()</b> instead.</p> 
<pre>query = (DocumentIndex
         .select(
             DocumentIndex,
             DocumentIndex.bm25().alias('score'))
         .where(DocumentIndex.match('search phrase'))
         .order_by(DocumentIndex.bm25()))
for search_result in query:
    print(search_result.title, search_result.score)
</pre>
<p><b>Note:</b></p> <p>The above code example is equivalent to calling the <b>search_bm25()</b> method:</p> 
<pre>query = DocumentIndex.search_bm25('search phrase', with_score=True)
for search_result in query:
    print(search_result.title, search_result.score)
</pre>

<dl> 
<dt><b>classmethod bm25f([col1_weight, col2_weight...coln_weight])</b></dt> 
<dd>Identical to <b>bm25()</b>, except that it uses the BM25f variant of the BM25 ranking algorithm.</dd>
</dl>

<dl> 
<dt><b>classmethod lucene([col1_weight, col2_weight...coln_weight])</b></dt> 
<dd>Identical to <b>bm25()</b>, except that it uses the Lucene search result ranking algorithm.</dd>
</dl>

<dl> 
<dt><b>classmethod rebuild()</b></dt> 
<dd>Rebuild the search index -- this only works when the <b>content</b> option was specified during table creation.</dd>
</dl>

<dl> 
<dt><b>classmethod optimize()</b></dt> 
<dd>Optimize the search index.</dd>
</dl>
<dl> 
<dt><b>class FTS5Model</b></dt> 
<dd>Subclass of <b>VirtualModel</b> to be used with the FTS5 &lt;https://sqlite.org/fts5.html&gt; full-text search extensions. <p>FTS5Model subclasses should be defined normally, however there are a couple caveats:</p> </dd>
</dl> <ul> <li>FTS5 explicitly disallows specification of any constraints, data-type or indexes on columns. For that reason, all columns <b>must</b> be instances of <b>SearchField</b>.</li> <li>FTS5 models contain a <b>rowid</b> field which is automatically created and managed by SQLite (unless you choose to explicitly set it during model creation). Lookups on this column <b>are fast and efficient</b>.</li> <li>Indexes on fields and multi-column indexes are not supported.</li>
</ul>
<p>The <b>FTS5</b> extension comes with a built-in implementation of the BM25 ranking function. Therefore, the <b>search</b> and <b>search_bm25</b> methods have been overridden to use the builtin ranking functions rather than user-defined functions.</p> <dl> 
<dt><b>classmethod fts5_installed()</b></dt> 
<dd>Return a boolean indicating whether the FTS5 extension is installed. If it is not installed, an attempt will be made to load the extension.</dd>
</dl>

<dl> 
<dt><b>classmethod search(term[, weights=None[, with_score=False[, score_alias='score']]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>term</b> (<i>str</i>) -- Search term to use.</li> <li><b>weights</b> -- A list of weights for the columns, ordered with respect to the column's position in the table. <b>Or</b>, a dictionary keyed by the field or field name and mapped to a value.</li> <li><b>with_score</b> -- Whether the score should be returned as part of the <b>SELECT</b> statement.</li> <li><b>score_alias</b> (<i>str</i>) -- Alias to use for the calculated rank score. This is the attribute you will use to access the score if <b>with_score=True</b>.</li> <li><b>explicit_ordering</b> (<i>bool</i>) -- Order using full SQL function to calculate rank, as opposed to simply referencing the score alias in the ORDER BY clause.</li>
</ul>
<p>Shorthand way of searching for a term and sorting results by the quality of the match. The <b>FTS5</b> extension provides a built-in implementation of the BM25 algorithm, which is used to rank the results by relevance.</p>
<p>Higher scores correspond to better matches.</p> 
<pre># Simple search.
docs = DocumentIndex.search('search term')
for result in docs:
    print(result.title)
# More complete example.
docs = DocumentIndex.search(
    'search term',
    weights={'title': 2.0, 'content': 1.0},
    with_score=True,
    score_alias='search_score')
for result in docs:
    print(result.title, result.search_score)
</pre>

<dl> 
<dt><b>classmethod search_bm25(term[, weights=None[, with_score=False[, score_alias='score']]])</b></dt> 
<dd>With FTS5, <b>search_bm25()</b> is identical to the <b>search()</b> method.</dd>
</dl>

<dl> 
<dt><b>classmethod rank([col1_weight, col2_weight...coln_weight])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>col_weight</b> (<i>float</i>) -- (Optional) weight to give to the <i>ith</i> column of the model. By default all columns have a weight of <b>1.0</b>.</dd>
</dl>
<p>Generate an expression that will calculate and return the quality of the search match using the BM25 algorithm &lt;https://en.wikipedia.org/wiki/Okapi_BM25&gt;. This value can be used to sort the search results, with higher scores corresponding to better matches.</p>
<p>The <b>rank()</b> function accepts optional parameters that allow you to specify weights for the various columns. If no weights are specified, all columns are considered of equal importance.</p> 
<pre>query = (DocumentIndex
         .select(
             DocumentIndex,
             DocumentIndex.rank().alias('score'))
         .where(DocumentIndex.match('search phrase'))
         .order_by(DocumentIndex.rank()))
for search_result in query:
    print(search_result.title, search_result.score)
</pre>
<p><b>Note:</b></p> <p>The above code example is equivalent to calling the <b>search()</b> method:</p> 
<pre>query = DocumentIndex.search('search phrase', with_score=True)
for search_result in query:
    print(search_result.title, search_result.score)
</pre>

<dl> 
<dt><b>classmethod bm25([col1_weight, col2_weight...coln_weight])</b></dt> 
<dd>Because FTS5 provides built-in support for BM25, the <b>bm25()</b> method is identical to the <b>rank()</b> method.</dd>
</dl>

<dl> 
<dt><b>classmethod VocabModel([table_type='row'|'col'|'instance'[, table_name=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table_type</b> (<i>str</i>) -- Either 'row', 'col' or 'instance'.</li> <li><b>table_name</b> -- Name for the vocab table. If not specified, will be &quot;fts5tablename_v&quot;.</li>
</ul>
<p>Generate a model class suitable for accessing the vocab table &lt;http://sqlite.org/fts5.html#the_fts5vocab_virtual_table_module&gt; corresponding to FTS5 search index.</p>
<dl> 
<dt><b>class TableFunction</b></dt> 
<dd>Implement a user-defined table-valued function. Unlike a simple scalar or aggregate function, which returns a single scalar value, a table-valued function can return any number of rows of tabular data. <p>Simple example:</p> </dd>
</dl> 
<pre>from playhouse.sqlite_ext import TableFunction
class Series(TableFunction):
    # Name of columns in each row of generated data.
    columns = ['value']
    # Name of parameters the function may be called with.
    params = ['start', 'stop', 'step']
    def initialize(self, start=0, stop=None, step=1):
        &quot;&quot;&quot;
        Table-functions declare an initialize() method, which is
        called with whatever arguments the user has called the
        function with.
        &quot;&quot;&quot;
        self.start = self.current = start
        self.stop = stop or float('Inf')
        self.step = step
    def iterate(self, idx):
        &quot;&quot;&quot;
        Iterate is called repeatedly by the SQLite database engine
        until the required number of rows has been read **or** the
        function raises a `StopIteration` signalling no more rows
        are available.
        &quot;&quot;&quot;
        if self.current &gt; self.stop:
            raise StopIteration
        ret, self.current = self.current, self.current + self.step
        return (ret,)
# Register the table-function with our database, which ensures it
# is declared whenever a connection is opened.
db.table_function('series')(Series)
# Usage:
cursor = db.execute_sql('SELECT * FROM series(?, ?, ?)', (0, 5, 2))
for value, in cursor:
    print(value)
</pre>
<p><b>Note:</b></p> <p>A <b>TableFunction</b> must be registered with a database connection before it can be used. To ensure the table function is always available, you can use the <b>SqliteDatabase.table_function()</b> decorator to register the function with the database.</p><p><b>TableFunction</b> implementations must provide two attributes and implement two methods, described below.</p> <dl> 
<dt><b>columns</b></dt> 
<dd>A list containing the names of the columns for the data returned by the function. For example, a function that is used to split a string on a delimiter might specify 3 columns: <b>[substring, start_idx, end_idx]</b>.</dd>
</dl>

<dl> 
<dt><b>params</b></dt> 
<dd>The names of the parameters the function may be called with. All parameters, including optional parameters, should be listed. For example, a function that is used to split a string on a delimiter might specify 2 params: <b>[string, delimiter]</b>.</dd>
</dl>

<dl> 
<dt><b>name</b></dt> 
<dd><i>Optional</i> - specify the name for the table function. If not provided, name will be taken from the class name.</dd>
</dl>

<dl> 
<dt><b>print_tracebacks = True</b></dt> 
<dd>Print a full traceback for any errors that occur in the table-function's callback methods. When set to False, only the generic OperationalError will be visible.</dd>
</dl>

<dl> 
<dt><b>initialize(**parameter_values)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>parameter_values</b> -- Parameters the function was called with.</dd> 
<dt><b>Returns</b></dt> 
<dd>No return value.</dd>
</dl>
<p>The <b>initialize</b> method is called to initialize the table function with the parameters the user specified when calling the function.</p>

<dl> 
<dt><b>iterate(idx)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>idx</b> (<i>int</i>) -- current iteration step</dd> 
<dt><b>Returns</b></dt> 
<dd>A tuple of row data corresponding to the columns named in the <b>columns</b> attribute.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>StopIteration</b> -- To signal that no more rows are available.</dd>
</dl>
<p>This function is called repeatedly and returns successive rows of data. The function may terminate before all rows are consumed (especially if the user specified a <b>LIMIT</b> on the results). Alternatively, the function can signal that no more data is available by raising a <b>StopIteration</b> exception.</p>

<dl> 
<dt><b>classmethod register(conn)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>conn</b> -- A <b>sqlite3.Connection</b> object.</dd>
</dl>
<p>Register the table function with a DB-API 2.0 <b>sqlite3.Connection</b> object. Table-valued functions <b>must</b> be registered before they can be used in a query.</p>
<p>Example:</p> 
<pre>class MyTableFunction(TableFunction):
    name = 'my_func'
    # ... other attributes and methods ...
db = SqliteDatabase(':memory:')
db.connect()
MyTableFunction.register(db.connection())
</pre>
<p>To ensure the <b>TableFunction</b> is registered every time a connection is opened, use the <b>table_function()</b> decorator.</p>
<dl> 
<dt><b>ClosureTable(model_class[, foreign_key=None[, referencing_class=None[, referencing_key=None]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>model_class</b> -- The model class containing the nodes in the tree.</li> <li><b>foreign_key</b> -- The self-referential parent-node field on the model class. If not provided, peewee will introspect the model to find a suitable key.</li> <li><b>referencing_class</b> -- Intermediate table for a many-to-many relationship.</li> <li><b>referencing_key</b> -- For a many-to-many relationship, the originating side of the relation.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Returns a <b>VirtualModel</b> for working with a closure table.</dd>
</dl>
<p>Factory function for creating a model class suitable for working with a transitive closure &lt;http://www.sqlite.org/cgi/src/artifact/636024302cde41b2bf0c542f81c40c624cfb7012&gt; table. Closure tables are <b>VirtualModel</b> subclasses that work with the transitive closure SQLite extension. These special tables are designed to make it easy to efficiently query hierarchical data. The SQLite extension manages an AVL tree behind-the-scenes, transparently updating the tree when your table changes and making it easy to perform common queries on hierarchical data.</p>
<p>To use the closure table extension in your project, you need:</p> <dl> 
<dt>1.</dt> 
<dd>A copy of the SQLite extension. The source code can be found in the SQLite code repository &lt;http://www.sqlite.org/cgi/src/artifact/636024302cde41b2bf0c542f81c40c624cfb7012&gt; or by cloning this gist &lt;https://gist.github.com/coleifer/7f3593c5c2a645913b92&gt;:</dd>
</dl> 
<pre>$ git clone https://gist.github.com/coleifer/7f3593c5c2a645913b92 closure
$ cd closure/
</pre>
<dl> 
<dt>2.</dt> 
<dd>Compile the extension as a shared library, e.g.</dd>
</dl> 
<pre>$ gcc -g -fPIC -shared closure.c -o closure.so
</pre>
<dl> 
<dt>3.</dt> 
<dd>Create a model for your hierarchical data. The only requirement here is that the model has an integer primary key and a self-referential foreign key. Any additional fields are fine.</dd>
</dl> 
<pre>class Category(Model):
    name = CharField()
    metadata = TextField()
    parent = ForeignKeyField('self', index=True, null=True)  # Required.
# Generate a model for the closure virtual table.
CategoryClosure = ClosureTable(Category)
</pre>
<p>The self-referentiality can also be achieved via an intermediate table (for a many-to-many relation).</p> 
<pre>class User(Model):
    name = CharField()
class UserRelations(Model):
    user = ForeignKeyField(User)
    knows = ForeignKeyField(User, backref='_known_by')
    class Meta:
        primary_key = CompositeKey('user', 'knows') # Alternatively, a unique index on both columns.
# Generate a model for the closure virtual table, specifying the UserRelations as the referencing table
UserClosure = ClosureTable(
    User,
    referencing_class=UserRelations,
    foreign_key=UserRelations.knows,
    referencing_key=UserRelations.user)
</pre>
<dl> 
<dt>4.</dt> 
<dd>In your application code, make sure you load the extension when you instantiate your <b>Database</b> object. This is done by passing the path to the shared library to the <b>load_extension()</b> method.</dd>
</dl> 
<pre>db = SqliteExtDatabase('my_database.db')
db.load_extension('/path/to/closure')
</pre>
<p><b>Warning:</b></p> <p>There are two caveats you should be aware of when using the <b>transitive_closure</b> extension. First, it requires that your <i>source</i> <i>model</i> have an integer primary key. Second, it is strongly recommended that you create an index on the self-referential foreign key.</p><p>Example:</p> 
<pre>class Category(Model):
    name = CharField()
    metadata = TextField()
    parent = ForeignKeyField('self', index=True, null=True)  # Required.
# Generate a model for the closure virtual table.
CategoryClosure = ClosureTable(Category)
 # Create the tables if they do not exist.
 db.create_tables([Category, CategoryClosure], True)
</pre>
<p>It is now possible to perform interesting queries using the data from the closure table:</p> 
<pre># Get all ancestors for a particular node.
laptops = Category.get(Category.name == 'Laptops')
for parent in Closure.ancestors(laptops):
    print(parent.name)
# Computer Hardware
# Computers
# Electronics
# All products
# Get all descendants for a particular node.
hardware = Category.get(Category.name == 'Computer Hardware')
for node in Closure.descendants(hardware):
    print(node.name)
# Laptops
# Desktops
# Hard-drives
# Monitors
# LCD Monitors
# LED Monitors
</pre>
<p>API of the <b>VirtualModel</b> returned by <b>ClosureTable()</b>.</p> <dl> 
<dt><b>class BaseClosureTable</b></dt> 

</dl> <dl> 
<dt><b>id</b></dt> 
<dd>A field for the primary key of the given node.</dd>
</dl>

<dl> 
<dt><b>depth</b></dt> 
<dd>A field representing the relative depth of the given node.</dd>
</dl>

<dl> 
<dt><b>root</b></dt> 
<dd>A field representing the relative root node.</dd>
</dl>

<dl> 
<dt><b>descendants(node[, depth=None[, include_node=False]])</b></dt> 
<dd>Retrieve all descendants of the given node. If a depth is specified, only nodes at that depth (relative to the given node) will be returned.</dd>
</dl> 
<pre>node = Category.get(Category.name == 'Electronics')
# Direct child categories.
children = CategoryClosure.descendants(node, depth=1)
# Grand-child categories.
children = CategoryClosure.descendants(node, depth=2)
# Descendants at all depths.
all_descendants = CategoryClosure.descendants(node)
</pre>

<dl> 
<dt><b>ancestors(node[, depth=None[, include_node=False]])</b></dt> 
<dd>Retrieve all ancestors of the given node. If a depth is specified, only nodes at that depth (relative to the given node) will be returned.</dd>
</dl> 
<pre>node = Category.get(Category.name == 'Laptops')
# All ancestors.
all_ancestors = CategoryClosure.ancestors(node)
# Grand-parent category.
grandparent = CategoryClosure.ancestores(node, depth=2)
</pre>

<dl> 
<dt><b>siblings(node[, include_node=False])</b></dt> 
<dd>Retrieve all nodes that are children of the specified node's parent.</dd>
</dl>
<p><b>Note:</b></p> <p>For an in-depth discussion of the SQLite transitive closure extension, check out this blog post, Querying Tree Structures in SQLite using Python and the Transitive Closure Extension &lt;https://charlesleifer.com/blog/querying-tree-structures-in-sqlite-using-python-and-the-transitive-closure-extension/&gt;.</p><dl> 
<dt><b>class LSMTable</b></dt> 
<dd><b>VirtualModel</b> subclass suitable for working with the lsm1 extension &lt;https://charlesleifer.com/blog/lsm-key-value-storage-in-sqlite3/&gt; The <i>lsm1</i> extension is a virtual table that provides a SQL interface to the lsm key/value storage engine from SQLite4 &lt;http://sqlite.org/src4/doc/trunk/www/lsmusr.wiki&gt;. <p><b>Note:</b></p> </dd>
</dl> <p>The LSM1 extension has not been released yet (SQLite version 3.22 at time of writing), so consider this feature experimental with potential to change in subsequent releases.</p><p>LSM tables define one primary key column and an arbitrary number of additional value columns (which are serialized and stored in a single value field in the storage engine). The primary key must be all of the same type and use one of the following field types:</p> <ul> <li><b>IntegerField</b></li> <li><b>TextField</b></li> <li><b>BlobField</b></li>
</ul>
<p>Since the LSM storage engine is a key/value store, primary keys (including integers) must be specified by the application.</p>
<p><b>Attention:</b></p> <p>Secondary indexes are not supported by the LSM engine, so the only efficient queries will be lookups (or range queries) on the primary key. Other fields can be queried and filtered on, but may result in a full table-scan.</p><p>Example model declaration:</p> 
<pre>db = SqliteExtDatabase('my_app.db')
db.load_extension('lsm.so')  # Load shared library.
class EventLog(LSMTable):
    timestamp = IntegerField(primary_key=True)
    action = TextField()
    sender = TextField()
    target = TextField()
    class Meta:
        database = db
        filename = 'eventlog.ldb'  # LSM data is stored in separate db.
# Declare virtual table.
EventLog.create_table()
</pre>
<p>Example queries:</p> 
<pre># Use dictionary operators to get, set and delete rows from the LSM
# table. Slices may be passed to represent a range of key values.
def get_timestamp():
    # Return time as integer expressing time in microseconds.
    return int(time.time() * 1000000)
# Create a new row, at current timestamp.
ts = get_timestamp()
EventLog[ts] = ('pageview', 'search', '/blog/some-post/')
# Retrieve row from event log.
log = EventLog[ts]
print(log.action, log.sender, log.target)
# Prints (&quot;pageview&quot;, &quot;search&quot;, &quot;/blog/some-post/&quot;)
# Delete the row.
del EventLog[ts]
# We can also use the &quot;create()&quot; method.
EventLog.create(
    timestamp=get_timestamp(),
    action='signup',
    sender='newsletter',
    target='sqlite-news')
</pre>
<p>Simple key/value model declaration:</p> 
<pre>class KV(LSMTable):
    key = TextField(primary_key=True)
    value = TextField()
    class Meta:
        database = db
        filename = 'kv.ldb'
db.create_tables([KV])
</pre>
<p>For tables consisting of a single value field, Peewee will return the value directly when getting a single item. You can also request slices of rows, in which case Peewee returns a corresponding <b>Select</b> query, which can be iterated over. Below are some examples:</p> 
<pre>&gt;&gt;&gt; KV['k0'] = 'v0'
&gt;&gt;&gt; print(KV['k0'])
'v0'
&gt;&gt;&gt; data = [{'key': 'k%d' % i, 'value': 'v%d' % i} for i in range(20)]
&gt;&gt;&gt; KV.insert_many(data).execute()
&gt;&gt;&gt; KV.select().count()
20
&gt;&gt;&gt; KV['k8']
'v8'
&gt;&gt;&gt; list(KV['k4.1':'k7.x']
[Row(key='k5', value='v5'),
 Row(key='k6', value='v6'),
 Row(key='k7', value='v7')]
&gt;&gt;&gt; list(KV['k6xxx':])
[Row(key='k7', value='v7'),
 Row(key='k8', value='v8'),
 Row(key='k9', value='v9')]
</pre>
<p>You can also index the <b>LSMTable</b> using expressions:</p> 
<pre>&gt;&gt;&gt; list(KV[KV.key &gt; 'k6'])
[Row(key='k7', value='v7'),
 Row(key='k8', value='v8'),
 Row(key='k9', value='v9')]
&gt;&gt;&gt; list(KV[(KV.key &gt; 'k6') &amp; (KV.value != 'v8')])
[Row(key='k7', value='v7'),
 Row(key='k9', value='v9')]
</pre>
<p>You can delete single rows using <b>del</b> or multiple rows using slices or expressions:</p> 
<pre>&gt;&gt;&gt; del KV['k1']
&gt;&gt;&gt; del KV['k3x':'k8']
&gt;&gt;&gt; del KV[KV.key.between('k10', 'k18')]
&gt;&gt;&gt; list(KV[:])
[Row(key='k0', value='v0'),
 Row(key='k19', value='v19'),
 Row(key='k2', value='v2'),
 Row(key='k3', value='v3'),
 Row(key='k9', value='v9')]
</pre>
<p>Attempting to get a single non-existant key will result in a <b>DoesNotExist</b>, but slices will not raise an exception:</p> 
<pre>&gt;&gt;&gt; KV['k1']
...
KV.DoesNotExist: &lt;Model:KV&gt; instance matching query does not exist: ...
&gt;&gt;&gt; list(KV['k1':'k1'])
[]
</pre>
<dl> 
<dt><b>class ZeroBlob(length)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>length</b> (<i>int</i>) -- Size of blob in bytes.</dd>
</dl>
<p><b>ZeroBlob</b> is used solely to reserve space for storing a BLOB that supports incremental I/O. To use the SQLite BLOB-store &lt;https://www.sqlite.org/c3ref/blob_open.html&gt; it is necessary to first insert a ZeroBlob of the desired size into the row you wish to use with incremental I/O.</p>
<p>For example, see <b>Blob</b>.</p><dl> 
<dt><b>class Blob(database, table, column, rowid[, read_only=False])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> -- <b>SqliteExtDatabase</b> instance.</li> <li><b>table</b> (<i>str</i>) -- Name of table being accessed.</li> <li><b>column</b> (<i>str</i>) -- Name of column being accessed.</li> <li><b>rowid</b> (<i>int</i>) -- Primary-key of row being accessed.</li> <li><b>read_only</b> (<i>bool</i>) -- Prevent any modifications to the blob data.</li>
</ul>
<p>Open a blob, stored in the given table/column/row, for incremental I/O. To allocate storage for new data, you can use the <b>ZeroBlob</b>, which is very efficient.</p> 
<pre>class RawData(Model):
    data = BlobField()
# Allocate 100MB of space for writing a large file incrementally:
query = RawData.insert({'data': ZeroBlob(1024 * 1024 * 100)})
rowid = query.execute()
# Now we can open the row for incremental I/O:
blob = Blob(db, 'rawdata', 'data', rowid)
# Read from the file and write to the blob in chunks of 4096 bytes.
while True:
    data = file_handle.read(4096)
    if not data:
        break
    blob.write(data)
bytes_written = blob.tell()
blob.close()
</pre>

<dl> 
<dt><b>read([n=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>n</b> (<i>int</i>) -- Only read up to <i>n</i> bytes from current position in file.</dd>
</dl>
<p>Read up to <i>n</i> bytes from the current position in the blob file. If <i>n</i> is not specified, the entire blob will be read.</p>

<dl> 
<dt><b>seek(offset[, whence=0])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>offset</b> (<i>int</i>) -- Seek to the given offset in the file.</li> <li><b>whence</b> (<i>int</i>) -- Seek relative to the specified frame of reference.</li>
</ul>
<p>Values for <b>whence</b>:</p> <ul> <li><b>0</b>: beginning of file</li> <li><b>1</b>: current position</li> <li><b>2</b>: end of file</li>
</ul>

<dl> 
<dt><b>tell()</b></dt> 
<dd>Return current offset within the file.</dd>
</dl>

<dl> 
<dt><b>write(data)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>data</b> (<i>bytes</i>) -- Data to be written</dd>
</dl>
<p>Writes the given data, starting at the current position in the file.</p>

<dl> 
<dt><b>close()</b></dt> 
<dd>Close the file and free associated resources.</dd>
</dl>

<dl> 
<dt><b>reopen(rowid)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>rowid</b> (<i>int</i>) -- Primary key of row to open.</dd>
</dl>
<p>If a blob has already been opened for a given table/column, you can use the <b>reopen()</b> method to re-use the same <b>Blob</b> object for accessing multiple rows in the table.</p>
<h3>Additional Features</h3>
<p>The <b>SqliteExtDatabase</b> accepts an initialization option to register support for a simple bloom filter &lt;https://en.wikipedia.org/wiki/Bloom_filter&gt;. The bloom filter, once initialized, can then be used for efficient membership queries on large set of data.</p>
<p>Here's an example:</p> 
<pre>db = CSqliteExtDatabase(':memory:', bloomfilter=True)
# Create and define a table to store some data.
db.execute_sql('CREATE TABLE &quot;register&quot; (&quot;data&quot; TEXT)')
Register = Table('register', ('data',)).bind(db)
# Populate the database with a bunch of text.
with db.atomic():
    for i in 'abcdefghijklmnopqrstuvwxyz':
        keys = [i * j for j in range(1, 10)]  # a, aa, aaa, ... aaaaaaaaa
        Register.insert([{'data': key} for key in keys]).execute()
# Collect data into a 16KB bloomfilter.
query = Register.select(fn.bloomfilter(Register.data, 16 * 1024).alias('buf'))
row = query.get()
buf = row['buf']
# Use bloomfilter buf to test whether other keys are members.
test_keys = (
    ('aaaa', True),
    ('abc', False),
    ('zzzzzzz', True),
    ('zyxwvut', False))
for key, is_present in test_keys:
    query = Register.select(fn.bloomfilter_contains(key, buf).alias('is_member'))
    answer = query.get()['is_member']
    assert answer == is_present
</pre>
<p>The <b>SqliteExtDatabase</b> can also register other useful functions:</p> <ul> <li><b>rank_functions</b> (enabled by default): registers functions for ranking search results, such as <i>bm25</i> and <i>lucene</i>.</li> <li><b>hash_functions</b>: registers md5, sha1, sha256, adler32, crc32 and murmurhash functions.</li> <li><b>regexp_function</b>: registers a regexp function.</li>
</ul><p>Examples:</p> 
<pre>def create_new_user(username, password):
    # DO NOT DO THIS IN REAL LIFE. PLEASE.
    query = User.insert({'username': username, 'password': fn.sha1(password)})
    new_user_id = query.execute()
</pre>
<p>You can use the <i>murmurhash</i> function to hash bytes to an integer for compact storage:</p> 
<pre>&gt;&gt;&gt; db = SqliteExtDatabase(':memory:', hash_functions=True)
&gt;&gt;&gt; db.execute_sql('SELECT murmurhash(?)', ('abcdefg',)).fetchone()
(4188131059,)
</pre>
<h3>Playhouse, extensions to Peewee</h3>
<p>Peewee comes with numerous extension modules which are collected under the <b>playhouse</b> namespace. Despite the silly name, there are some very useful extensions, particularly those that expose vendor-specific database features like the SQLite Extensions and Postgresql Extensions extensions.</p>
<p>Below you will find a loosely organized listing of the various modules that make up the <b>playhouse</b>.</p>
<p><b>Database drivers / vendor-specific database functionality</b></p> <ul> <li>SQLite Extensions (on its own page)</li> <li>SqliteQ</li> <li>Sqlite User-Defined Functions</li> <li>apsw, an advanced sqlite driver</li> <li>Sqlcipher backend</li> <li>Postgresql Extensions</li> <li>Cockroach Database</li> <li>MySQL Extensions</li>
</ul><p><b>High-level features</b></p> <ul> <li>Fields</li> <li>Shortcuts</li> <li>Hybrid Attributes</li> <li>Key/Value Store</li> <li>Signal support</li> <li>DataSet</li>
</ul><p><b>Database management and framework integration</b></p> <ul> <li>pwiz, a model generator</li> <li>Schema Migrations</li> <li>Connection pool</li> <li>Reflection</li> <li>Database URL</li> <li>Test Utils</li> <li>Flask Utils</li>
</ul><h3>Sqlite Extensions</h3>
<p>The Sqlite extensions have been moved to their own page.</p> <h3>SqliteQ</h3>
<p>The <b>playhouse.sqliteq</b> module provides a subclass of <b>SqliteExtDatabase</b>, that will serialize concurrent writes to a SQLite database. <b>SqliteQueueDatabase</b> can be used as a drop-in replacement for the regular <b>SqliteDatabase</b> if you want simple <b>read and write</b> access to a SQLite database from <b>multiple threads</b>.</p>
<p>SQLite only allows one connection to write to the database at any given time. As a result, if you have a multi-threaded application (like a web-server, for example) that needs to write to the database, you may see occasional errors when one or more of the threads attempting to write cannot acquire the lock.</p>
<p><b>SqliteQueueDatabase</b> is designed to simplify things by sending all write queries through a single, long-lived connection. The benefit is that you get the appearance of multiple threads writing to the database without conflicts or timeouts. The downside, however, is that you cannot issue write transactions that encompass multiple queries -- all writes run in autocommit mode, essentially.</p>
<p><b>Note:</b></p> <p>The module gets its name from the fact that all write queries get put into a thread-safe queue. A single worker thread listens to the queue and executes all queries that are sent to it.</p><h3>Transactions</h3>
<p>Because all queries are serialized and executed by a single worker thread, it is possible for transactional SQL from separate threads to be executed out-of-order. In the example below, the transaction started by thread &quot;B&quot; is rolled back by thread &quot;A&quot; (with bad consequences!):</p> <ul> <li>Thread A: UPDATE transplants SET organ='liver', ...;</li> <li>Thread B: BEGIN TRANSACTION;</li> <li>Thread B: UPDATE life_support_system SET timer += 60 ...;</li> <li>Thread A: ROLLBACK; -- Oh no....</li>
</ul><p>Since there is a potential for queries from separate transactions to be interleaved, the <b>transaction()</b> and <b>atomic()</b> methods are disabled on <b>SqliteQueueDatabase</b>.</p>
<p>For cases when you wish to temporarily write to the database from a different thread, you can use the <b>pause()</b> and <b>unpause()</b> methods. These methods block the caller until the writer thread is finished with its current workload. The writer then disconnects and the caller takes over until <b>unpause</b> is called.</p>
<p>The <b>stop()</b>, <b>start()</b>, and <b>is_stopped()</b> methods can also be used to control the writer thread.</p>
<p><b>Note:</b></p> <p>Take a look at SQLite's isolation &lt;https://www.sqlite.org/isolation.html&gt; documentation for more information about how SQLite handles concurrent connections.</p><h3>Code sample</h3>
<p>Creating a database instance does not require any special handling. The <b>SqliteQueueDatabase</b> accepts some special parameters which you should be aware of, though. If you are using gevent &lt;http://gevent.org&gt;, you must specify <b>use_gevent=True</b> when instantiating your database -- this way Peewee will know to use the appropriate objects for handling queueing, thread creation, and locking.</p> 
<pre>from playhouse.sqliteq import SqliteQueueDatabase
db = SqliteQueueDatabase(
    'my_app.db',
    use_gevent=False,  # Use the standard library &quot;threading&quot; module.
    autostart=False,  # The worker thread now must be started manually.
    queue_max_size=64,  # Max. # of pending writes that can accumulate.
    results_timeout=5.0)  # Max. time to wait for query to be executed.
</pre>
<p>If <b>autostart=False</b>, as in the above example, you will need to call <b>start()</b> to bring up the worker threads that will do the actual write query execution.</p> 
<pre>@app.before_first_request
def _start_worker_threads():
    db.start()
</pre>
<p>If you plan on performing SELECT queries or generally wanting to access the database, you will need to call <b>connect()</b> and <b>close()</b> as you would with any other database instance.</p>
<p>When your application is ready to terminate, use the <b>stop()</b> method to shut down the worker thread. If there was a backlog of work, then this method will block until all pending work is finished (though no new work is allowed).</p> 
<pre>import atexit
@atexit.register
def _stop_worker_threads():
    db.stop()
</pre>
<p>Lastly, the <b>is_stopped()</b> method can be used to determine whether the database writer is up and running.</p> <h3>Sqlite User-Defined Functions</h3>
<p>The <b>sqlite_udf</b> playhouse module contains a number of user-defined functions, aggregates, and table-valued functions, which you may find useful. The functions are grouped in collections and you can register these user-defined extensions individually, by collection, or register everything.</p>
<p>Scalar functions are functions which take a number of parameters and return a single value. For example, converting a string to upper-case, or calculating the MD5 hex digest.</p>
<p>Aggregate functions are like scalar functions that operate on multiple rows of data, producing a single result. For example, calculating the sum of a list of integers, or finding the smallest value in a particular column.</p>
<p>Table-valued functions are simply functions that can return multiple rows of data. For example, a regular-expression search function that returns all the matches in a given string, or a function that accepts two dates and generates all the intervening days.</p>
<p><b>Note:</b></p> <p>To use table-valued functions, you will need to build the <b>playhouse._sqlite_ext</b> C extension.</p><p>Registering user-defined functions:</p> 
<pre>db = SqliteDatabase('my_app.db')
# Register *all* functions.
register_all(db)
# Alternatively, you can register individual groups. This will just
# register the DATE and MATH groups of functions.
register_groups(db, 'DATE', 'MATH')
# If you only wish to register, say, the aggregate functions for a
# particular group or groups, you can:
register_aggregate_groups(db, 'DATE')
# If you only wish to register a single function, then you can:
from playhouse.sqlite_udf import gzip, gunzip
db.register_function(gzip, 'gzip')
db.register_function(gunzip, 'gunzip')
</pre>
<p>Using a library function (&quot;hostname&quot;):</p> 
<pre># Assume we have a model, Link, that contains lots of arbitrary URLs.
# We want to discover the most common hosts that have been linked.
query = (Link
         .select(fn.hostname(Link.url).alias('host'), fn.COUNT(Link.id))
         .group_by(fn.hostname(Link.url))
         .order_by(fn.COUNT(Link.id).desc())
         .tuples())
# Print the hostname along with number of links associated with it.
for host, count in query:
    print('%s: %s' % (host, count))
</pre>
<h3>Functions, listed by collection name</h3>
<p>Scalar functions are indicated by <b>(f)</b>, aggregate functions by <b>(a)</b>, and table-valued functions by <b>(t)</b>.</p>
<p><b>CONTROL_FLOW</b></p> <dl> 
<dt><b>if_then_else(cond, truthy[, falsey=None])</b></dt> 
<dd>Simple ternary-type operator, where, depending on the truthiness of the <b>cond</b> parameter, either the <b>truthy</b> or <b>falsey</b> value will be returned.</dd>
</dl><p><b>DATE</b></p> <dl> 
<dt><b>strip_tz(date_str)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>date_str</b> -- A datetime, encoded as a string.</dd> 
<dt><b>Returns</b></dt> 
<dd>The datetime with any timezone info stripped off.</dd>
</dl>
<p>The time is not adjusted in any way, the timezone is simply removed.</p><dl> 
<dt><b>humandelta(nseconds[, glue=', '])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>nseconds</b> (<i>int</i>) -- Number of seconds, total, in timedelta.</li> <li><b>glue</b> (<i>str</i>) -- Fragment to join values.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Easy-to-read description of timedelta.</dd>
</dl>
<p>Example, 86471 -&gt; &quot;1 day, 1 minute, 11 seconds&quot;</p><dl> 
<dt><b>mintdiff(datetime_value)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>datetime_value</b> -- A date-time.</dd> 
<dt><b>Returns</b></dt> 
<dd>Minimum difference between any two values in list.</dd>
</dl>
<p>Aggregate function that computes the minimum difference between any two datetimes.</p><dl> 
<dt><b>avgtdiff(datetime_value)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>datetime_value</b> -- A date-time.</dd> 
<dt><b>Returns</b></dt> 
<dd>Average difference between values in list.</dd>
</dl>
<p>Aggregate function that computes the average difference between consecutive values in the list.</p><dl> 
<dt><b>duration(datetime_value)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>datetime_value</b> -- A date-time.</dd> 
<dt><b>Returns</b></dt> 
<dd>Duration from smallest to largest value in list, in seconds.</dd>
</dl>
<p>Aggregate function that computes the duration from the smallest to the largest value in the list, returned in seconds.</p><dl> 
<dt><b>date_series(start, stop[, step_seconds=86400])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>start</b> (<i>datetime</i>) -- Start datetime</li> <li><b>stop</b> (<i>datetime</i>) -- Stop datetime</li> <li><b>step_seconds</b> (<i>int</i>) -- Number of seconds comprising a step.</li>
</ul>
<p>Table-value function that returns rows consisting of the date/+time values encountered iterating from start to stop, <b>step_seconds</b> at a time.</p>
<p>Additionally, if start does not have a time component and step_seconds is greater-than-or-equal-to one day (86400 seconds), the values returned will be dates. Conversely, if start does not have a date component, values will be returned as times. Otherwise values are returned as datetimes.</p>
<p>Example:</p> 
<pre>SELECT * FROM date_series('2017-01-28', '2017-02-02');
value
-----
2017-01-28
2017-01-29
2017-01-30
2017-01-31
2017-02-01
2017-02-02
</pre>
<p><b>FILE</b></p> <dl> 
<dt><b>file_ext(filename)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>filename</b> (<i>str</i>) -- Filename to extract extension from.</dd> 
<dt><b>Returns</b></dt> 
<dd>Returns the file extension, including the leading &quot;.&quot;.</dd>
</dl>
<dl> 
<dt><b>file_read(filename)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>filename</b> (<i>str</i>) -- Filename to read.</dd> 
<dt><b>Returns</b></dt> 
<dd>Contents of the file.</dd>
</dl>
<p><b>HELPER</b></p> <dl> 
<dt><b>gzip(data[, compression=9])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>data</b> (<i>bytes</i>) -- Data to compress.</li> <li><b>compression</b> (<i>int</i>) -- Compression level (9 is max).</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Compressed binary data.</dd>
</dl>
<dl> 
<dt><b>gunzip(data)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>data</b> (<i>bytes</i>) -- Compressed data.</dd> 
<dt><b>Returns</b></dt> 
<dd>Uncompressed binary data.</dd>
</dl>
<dl> 
<dt><b>hostname(url)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>url</b> (<i>str</i>) -- URL to extract hostname from.</dd> 
<dt><b>Returns</b></dt> 
<dd>hostname portion of URL</dd>
</dl>
<dl> 
<dt><b>toggle(key)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>key</b> -- Key to toggle.</dd>
</dl>
<p>Toggle a key between True/False state. Example:</p> 
<pre>&gt;&gt;&gt; toggle('my-key')
True
&gt;&gt;&gt; toggle('my-key')
False
&gt;&gt;&gt; toggle('my-key')
True
</pre>
<dl> 
<dt><b>setting(key[, value=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>key</b> -- Key to set/retrieve.</li> <li><b>value</b> -- Value to set.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Value associated with key.</dd>
</dl>
<p>Store/retrieve a setting in memory and persist during lifetime of application. To get the current value, only specify the key. To set a new value, call with key and new value.</p><dl> 
<dt><b>clear_toggles()</b></dt> 
<dd>Clears all state associated with the <b>toggle()</b> function.</dd>
</dl><dl> 
<dt><b>clear_settings()</b></dt> 
<dd>Clears all state associated with the <b>setting()</b> function.</dd>
</dl><p><b>MATH</b></p> <dl> 
<dt><b>randomrange(start[, stop=None[, step=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>start</b> (<i>int</i>) -- Start of range (inclusive)</li> <li><b>end</b> (<i>int</i>) -- End of range(not inclusive)</li> <li><b>step</b> (<i>int</i>) -- Interval at which to return a value.</li>
</ul>
<p>Return a random integer between <b>[start, end)</b>.</p><dl> 
<dt><b>gauss_distribution(mean, sigma)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>mean</b> (<i>float</i>) -- Mean value</li> <li><b>sigma</b> (<i>float</i>) -- Standard deviation</li>
</ul>
<dl> 
<dt><b>sqrt(n)</b></dt> 
<dd>Calculate the square root of <b>n</b>.</dd>
</dl><dl> 
<dt><b>tonumber(s)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>s</b> (<i>str</i>) -- String to convert to number.</dd> 
<dt><b>Returns</b></dt> 
<dd>Integer, floating-point or NULL on failure.</dd>
</dl>
<dl> 
<dt><b>mode(val)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>val</b> -- Numbers in list.</dd> 
<dt><b>Returns</b></dt> 
<dd>The mode, or most-common, number observed.</dd>
</dl>
<p>Aggregate function which calculates <i>mode</i> of values.</p><dl> 
<dt><b>minrange(val)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>val</b> -- Value</dd> 
<dt><b>Returns</b></dt> 
<dd>Min difference between two values.</dd>
</dl>
<p>Aggregate function which calculates the minimal distance between two numbers in the sequence.</p><dl> 
<dt><b>avgrange(val)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>val</b> -- Value</dd> 
<dt><b>Returns</b></dt> 
<dd>Average difference between values.</dd>
</dl>
<p>Aggregate function which calculates the average distance between two consecutive numbers in the sequence.</p><dl> 
<dt><b>range(val)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>val</b> -- Value</dd> 
<dt><b>Returns</b></dt> 
<dd>The range from the smallest to largest value in sequence.</dd>
</dl>
<p>Aggregate function which returns range of values observed.</p><dl> 
<dt><b>median(val)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>val</b> -- Value</dd> 
<dt><b>Returns</b></dt> 
<dd>The median, or middle, value in a sequence.</dd>
</dl>
<p>Aggregate function which calculates the middle value in a sequence.</p>
<p><b>Note:</b></p> <p>Only available if you compiled the <b>_sqlite_udf</b> extension.</p><p><b>STRING</b></p> <dl> 
<dt><b>substr_count(haystack, needle)</b></dt> 
<dd>Returns number of times <b>needle</b> appears in <b>haystack</b>.</dd>
</dl><dl> 
<dt><b>strip_chars(haystack, chars)</b></dt> 
<dd>Strips any characters in <b>chars</b> from beginning and end of <b>haystack</b>.</dd>
</dl><dl> 
<dt><b>damerau_levenshtein_dist(s1, s2)</b></dt> 
<dd>Computes the edit distance from s1 to s2 using the damerau variant of the levenshtein algorithm. <p><b>Note:</b></p> </dd>
</dl> <p>Only available if you compiled the <b>_sqlite_udf</b> extension.</p><dl> 
<dt><b>levenshtein_dist(s1, s2)</b></dt> 
<dd>Computes the edit distance from s1 to s2 using the levenshtein algorithm. <p><b>Note:</b></p> </dd>
</dl> <p>Only available if you compiled the <b>_sqlite_udf</b> extension.</p><dl> 
<dt><b>str_dist(s1, s2)</b></dt> 
<dd>Computes the edit distance from s1 to s2 using the standard library SequenceMatcher's algorithm. <p><b>Note:</b></p> </dd>
</dl> <p>Only available if you compiled the <b>_sqlite_udf</b> extension.</p><dl> 
<dt><b>regex_search(regex, search_string)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>regex</b> (<i>str</i>) -- Regular expression</li> <li><b>search_string</b> (<i>str</i>) -- String to search for instances of regex.</li>
</ul>
<p>Table-value function that searches a string for substrings that match the provided <b>regex</b>. Returns rows for each match found.</p>
<p>Example:</p> 
<pre>SELECT * FROM regex_search('\w+', 'extract words, ignore! symbols');
value
-----
extract
words
ignore
symbols
</pre>
<h3>apsw, an advanced sqlite driver</h3>
<p>The <b>apsw_ext</b> module contains a database class suitable for use with the apsw sqlite driver.</p>
<p>APSW Project page: &lt;https://github.com/rogerbinns/apsw&gt;</p>
<p>APSW is a really neat library that provides a thin wrapper on top of SQLite's C interface, making it possible to use all of SQLite's advanced features.</p>
<p>Here are just a few reasons to use APSW, taken from the documentation:</p> <ul> <li>APSW gives all functionality of SQLite, including virtual tables, virtual file system, blob i/o, backups and file control.</li> <li>Connections can be shared across threads without any additional locking.</li> <li>Transactions are managed explicitly by your code.</li> <li>APSW can handle nested transactions.</li> <li>Unicode is handled correctly.</li> <li>APSW is faster.</li>
</ul><p>For more information on the differences between apsw and pysqlite, check the apsw docs &lt;http://rogerbinns.github.io/apsw/&gt;.</p> <h3>How to use the APSWDatabase</h3> 
<pre>from apsw_ext import *
db = APSWDatabase(':memory:')
class BaseModel(Model):
    class Meta:
        database = db
class SomeModel(BaseModel):
    col1 = CharField()
    col2 = DateTimeField()
</pre>
<h3>apsw_ext API notes</h3>
<p><b>APSWDatabase</b> extends the <b>SqliteExtDatabase</b> and inherits its advanced features.</p> <dl> 
<dt><b>class APSWDatabase(database, **connect_kwargs)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> (<i>string</i>) -- filename of sqlite database</li> <li><b>connect_kwargs</b> -- keyword arguments passed to apsw when opening a connection</li>
</ul>

<dl> 
<dt><b>register_module(mod_name, mod_inst)</b></dt> 
<dd>Provides a way of globally registering a module. For more information, see the documentation on virtual tables &lt;http://rogerbinns.github.io/apsw/vtable.html&gt;.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>mod_name</b> (<i>string</i>) -- name to use for module</li> <li><b>mod_inst</b> (<i>object</i>) -- an object implementing the Virtual Table &lt;http://rogerbinns.github.io/apsw/vtable.html#vttable-class&gt; interface</li>
</ul>

<dl> 
<dt><b>unregister_module(mod_name)</b></dt> 
<dd>Unregister a module.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>mod_name</b> (<i>string</i>) -- name to use for module</dd>
</dl>
<p><b>Note:</b></p> <p>Be sure to use the <b>Field</b> subclasses defined in the <b>apsw_ext</b> module, as they will properly handle adapting the data types for storage.</p><p>For example, instead of using <b>peewee.DateTimeField</b>, be sure you are importing and using <b>playhouse.apsw_ext.DateTimeField</b>.</p>
<h3>Sqlcipher backend</h3>
<p><b>Note:</b></p> <p>Although this extention's code is short, it has not been properly peer-reviewed yet and may have introduced vulnerabilities.</p><p>Also note that this code relies on sqlcipher3 &lt;https://pypi.python.org/pypi/sqlcipher3&gt; (python bindings) and sqlcipher &lt;http://sqlcipher.net&gt;, and the code there might have vulnerabilities as well, but since these are widely used crypto modules, we can expect &quot;short zero days&quot; there.</p> <h3>sqlcipher_ext API notes</h3> <dl> 
<dt><b>class SqlCipherDatabase(database, passphrase, **kwargs)</b></dt> 
<dd>Subclass of <b>SqliteDatabase</b> that stores the database encrypted. Instead of the standard <b>sqlite3</b> backend, it uses sqlcipher3 &lt;https://pypi.python.org/pypi/sqlcipher3&gt;: a python wrapper for sqlcipher &lt;http://sqlcipher.net&gt;, which -- in turn -- is an encrypted wrapper around <b>sqlite3</b>, so the API is <i>identical</i> to <b>SqliteDatabase</b>'s, except for object construction parameters:</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> -- Path to encrypted database filename to open [or create].</li> <li><b>passphrase</b> -- Database encryption passphrase: should be at least 8 character long, but it is <i>strongly advised</i> to enforce better passphrase strength &lt;https://en.wikipedia.org/wiki/Password_strength&gt; criteria in your implementation.</li>
</ul>

<ul> <li>If the <b>database</b> file doesn't exist, it will be <i>created</i> with encryption by a key derived from <b>passhprase</b>.</li> <li>When trying to open an existing database, <b>passhprase</b> should be identical to the ones used when it was created. If the passphrase is incorrect, an error will be raised when first attempting to access the database.</li>
</ul>

<dl> 
<dt><b>rekey(passphrase)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>passphrase</b> (<i>str</i>) -- New passphrase for database.</dd>
</dl>
<p>Change the passphrase for database.</p>
<p><b>Note:</b></p> <p>SQLCipher can be configured using a number of extension PRAGMAs. The list of PRAGMAs and their descriptions can be found in the SQLCipher documentation &lt;https://www.zetetic.net/sqlcipher/sqlcipher-api/&gt;.</p><p>For example to specify the number of PBKDF2 iterations for the key derivation (64K in SQLCipher 3.x, 256K in SQLCipher 4.x by default):</p> 
<pre># Use 1,000,000 iterations.
db = SqlCipherDatabase('my_app.db', pragmas={'kdf_iter': 1000000})
</pre>
<p>To use a cipher page-size of 16KB and a cache-size of 10,000 pages:</p> 
<pre>db = SqlCipherDatabase('my_app.db', passphrase='secret!!!', pragmas={
    'cipher_page_size': 1024 * 16,
    'cache_size': 10000})  # 10,000 16KB pages, or 160MB.
</pre>
<p>Example of prompting the user for a passphrase:</p> 
<pre>db = SqlCipherDatabase(None)
class BaseModel(Model):
    &quot;&quot;&quot;Parent for all app's models&quot;&quot;&quot;
    class Meta:
        # We won't have a valid db until user enters passhrase.
        database = db
# Derive our model subclasses
class Person(BaseModel):
    name = TextField(primary_key=True)
right_passphrase = False
while not right_passphrase:
    db.init(
        'testsqlcipher.db',
        passphrase=get_passphrase_from_user())
    try:  # Actually execute a query against the db to test passphrase.
        db.get_tables()
    except DatabaseError as exc:
        # This error indicates the password was wrong.
        if exc.args[0] == 'file is encrypted or is not a database':
            tell_user_the_passphrase_was_wrong()
            db.init(None)  # Reset the db.
        else:
            raise exc
    else:
        # The password was correct.
        right_passphrase = True
</pre>
<p>See also: a slightly more elaborate example &lt;https://gist.github.com/thedod/11048875#file-testpeeweesqlcipher-py&gt;.</p> <h3>Postgresql Extensions</h3>
<p>The postgresql extensions module provides a number of &quot;postgres-only&quot; functions, currently:</p> <ul> <li>json support, including <i>jsonb</i> for Postgres 9.4.</li> <li>hstore support</li> <li>server-side cursors</li> <li>full-text search</li> <li><b>ArrayField</b> field type, for storing arrays.</li> <li><b>HStoreField</b> field type, for storing key/value pairs.</li> <li><b>IntervalField</b> field type, for storing <b>timedelta</b> objects.</li> <li><b>JSONField</b> field type, for storing JSON data.</li> <li><b>BinaryJSONField</b> field type for the <b>jsonb</b> JSON data type.</li> <li><b>TSVectorField</b> field type, for storing full-text search data.</li> <li><b>DateTimeTZField</b> field type, a timezone-aware datetime field.</li>
</ul><p>In the future I would like to add support for more of postgresql's features. If there is a particular feature you would like to see added, please open a Github issue &lt;https://github.com/coleifer/peewee/issues&gt;.</p>
<p><b>Warning:</b></p> <p>In order to start using the features described below, you will need to use the extension <b>PostgresqlExtDatabase</b> class instead of <b>PostgresqlDatabase</b>.</p><p>The code below will assume you are using the following database and base model:</p> 
<pre>from playhouse.postgres_ext import *
ext_db = PostgresqlExtDatabase('peewee_test', user='postgres')
class BaseExtModel(Model):
    class Meta:
        database = ext_db
</pre>
<h3>JSON Support</h3>
<p>peewee has basic support for Postgres' native JSON data type, in the form of <b>JSONField</b>. As of version 2.4.7, peewee also supports the Postgres 9.4 binary json <b>jsonb</b> type, via <b>BinaryJSONField</b>.</p>
<p><b>Warning:</b></p> <p>Postgres supports a JSON data type natively as of 9.2 (full support in 9.3). In order to use this functionality you must be using the correct version of Postgres with <i>psycopg2</i> version 2.5 or greater.</p><p>To use <b>BinaryJSONField</b>, which has many performance and querying advantages, you must have Postgres 9.4 or later.</p>
<p><b>Note:</b></p> <p>You must be sure your database is an instance of <b>PostgresqlExtDatabase</b> in order to use the <i>JSONField</i>.</p><p>Here is an example of how you might declare a model with a JSON field:</p> 
<pre>import json
import urllib2
from playhouse.postgres_ext import *
db = PostgresqlExtDatabase('my_database')
class APIResponse(Model):
    url = CharField()
    response = JSONField()
    class Meta:
        database = db
    @classmethod
    def request(cls, url):
        fh = urllib2.urlopen(url)
        return cls.create(url=url, response=json.loads(fh.read()))
APIResponse.create_table()
# Store a JSON response.
offense = APIResponse.request('http://crime-api.com/api/offense/')
booking = APIResponse.request('http://crime-api.com/api/booking/')
# Query a JSON data structure using a nested key lookup:
offense_responses = APIResponse.select().where(
    APIResponse.response['meta']['model'] == 'offense')
# Retrieve a sub-key for each APIResponse. By calling .as_json(), the
# data at the sub-key will be returned as Python objects (dicts, lists,
# etc) instead of serialized JSON.
q = (APIResponse
     .select(
       APIResponse.data['booking']['person'].as_json().alias('person'))
     .where(APIResponse.data['meta']['model'] == 'booking'))
for result in q:
    print(result.person['name'], result.person['dob'])
</pre>
<p>The <b>BinaryJSONField</b> works the same and supports the same operations as the regular <b>JSONField</b>, but provides several additional operations for testing <b>containment</b>. Using the binary json field, you can test whether your JSON data contains other partial JSON structures (<b>contains()</b>, <b>contains_any()</b>, <b>contains_all()</b>), or whether it is a subset of a larger JSON document (<b>contained_by()</b>).</p>
<p>For more examples, see the <b>JSONField</b> and <b>BinaryJSONField</b> API documents below.</p> <h3>hstore support</h3>
<p>Postgresql hstore &lt;http://www.postgresql.org/docs/current/static/hstore.html&gt; is an embedded key/value store. With hstore, you can store arbitrary key/value pairs in your database alongside structured relational data.</p>
<p>To use <b>hstore</b>, you need to specify an additional parameter when instantiating your <b>PostgresqlExtDatabase</b>:</p> 
<pre># Specify &quot;register_hstore=True&quot;:
db = PostgresqlExtDatabase('my_db', register_hstore=True)
</pre>
<p>Currently the <b>postgres_ext</b> module supports the following operations:</p> <ul> <li>Store and retrieve arbitrary dictionaries</li> <li>Filter by key(s) or partial dictionary</li> <li>Update/add one or more keys to an existing dictionary</li> <li>Delete one or more keys from an existing dictionary</li> <li>Select keys, values, or zip keys and values</li> <li>Retrieve a slice of keys/values</li> <li>Test for the existence of a key</li> <li>Test that a key has a non-NULL value</li>
</ul><h3>Using hstore</h3>
<p>To start with, you will need to import the custom database class and the hstore functions from <b>playhouse.postgres_ext</b> (see above code snippet). Then, it is as simple as adding a <b>HStoreField</b> to your model:</p> 
<pre>class House(BaseExtModel):
    address = CharField()
    features = HStoreField()
</pre>
<p>You can now store arbitrary key/value pairs on <b>House</b> instances:</p> 
<pre>&gt;&gt;&gt; h = House.create(
...     address='123 Main St',
...     features={'garage': '2 cars', 'bath': '2 bath'})
...
&gt;&gt;&gt; h_from_db = House.get(House.id == h.id)
&gt;&gt;&gt; h_from_db.features
{'bath': '2 bath', 'garage': '2 cars'}
</pre>
<p>You can filter by individual key, multiple keys or partial dictionary:</p> 
<pre>&gt;&gt;&gt; query = House.select()
&gt;&gt;&gt; garage = query.where(House.features.contains('garage'))
&gt;&gt;&gt; garage_and_bath = query.where(House.features.contains(['garage', 'bath']))
&gt;&gt;&gt; twocar = query.where(House.features.contains({'garage': '2 cars'}))
</pre>
<p>Suppose you want to do an atomic update to the house:</p> 
<pre>&gt;&gt;&gt; new_features = House.features.update({'bath': '2.5 bath', 'sqft': '1100'})
&gt;&gt;&gt; query = House.update(features=new_features)
&gt;&gt;&gt; query.where(House.id == h.id).execute()
1
&gt;&gt;&gt; h = House.get(House.id == h.id)
&gt;&gt;&gt; h.features
{'bath': '2.5 bath', 'garage': '2 cars', 'sqft': '1100'}
</pre>
<p>Or, alternatively an atomic delete:</p> 
<pre>&gt;&gt;&gt; query = House.update(features=House.features.delete('bath'))
&gt;&gt;&gt; query.where(House.id == h.id).execute()
1
&gt;&gt;&gt; h = House.get(House.id == h.id)
&gt;&gt;&gt; h.features
{'garage': '2 cars', 'sqft': '1100'}
</pre>
<p>Multiple keys can be deleted at the same time:</p> 
<pre>&gt;&gt;&gt; query = House.update(features=House.features.delete('garage', 'sqft'))
</pre>
<p>You can select just keys, just values, or zip the two:</p> 
<pre>&gt;&gt;&gt; for h in House.select(House.address, House.features.keys().alias('keys')):
...     print(h.address, h.keys)
123 Main St [u'bath', u'garage']
&gt;&gt;&gt; for h in House.select(House.address, House.features.values().alias('vals')):
...     print(h.address, h.vals)
123 Main St [u'2 bath', u'2 cars']
&gt;&gt;&gt; for h in House.select(House.address, House.features.items().alias('mtx')):
...     print(h.address, h.mtx)
123 Main St [[u'bath', u'2 bath'], [u'garage', u'2 cars']]
</pre>
<p>You can retrieve a slice of data, for example, all the garage data:</p> 
<pre>&gt;&gt;&gt; query = House.select(House.address, House.features.slice('garage').alias('garage_data'))
&gt;&gt;&gt; for house in query:
...     print(house.address, house.garage_data)
123 Main St {'garage': '2 cars'}
</pre>
<p>You can check for the existence of a key and filter rows accordingly:</p> 
<pre>&gt;&gt;&gt; has_garage = House.features.exists('garage')
&gt;&gt;&gt; for house in House.select(House.address, has_garage.alias('has_garage')):
...     print(house.address, house.has_garage)
123 Main St True
&gt;&gt;&gt; for house in House.select().where(House.features.exists('garage')):
...     print(house.address, house.features['garage'])  # &lt;-- just houses w/garage data
123 Main St 2 cars
</pre>
<h3>Interval support</h3>
<p>Postgres supports durations through the <b>INTERVAL</b> data-type (docs &lt;https://www.postgresql.org/docs/current/static/datatype-datetime.html&gt;).</p> <dl> 
<dt><b>class IntervalField([null=False[, ...]])</b></dt> 
<dd>Field class capable of storing Python <b>datetime.timedelta</b> instances. <p>Example:</p> </dd>
</dl> 
<pre>from datetime import timedelta
from playhouse.postgres_ext import *
db = PostgresqlExtDatabase('my_db')
class Event(Model):
    location = CharField()
    duration = IntervalField()
    start_time = DateTimeField()
    class Meta:
        database = db
    @classmethod
    def get_long_meetings(cls):
        return cls.select().where(cls.duration &gt; timedelta(hours=1))
</pre>
<h3>Server-side cursors</h3>
<p>When psycopg2 executes a query, normally all results are fetched and returned to the client by the backend. This can cause your application to use a lot of memory when making large queries. Using server-side cursors, results are returned a little at a time (by default 2000 records). For the definitive reference, please see the psycopg2 documentation &lt;https://www.psycopg.org/docs/usage.html#server-side-cursors&gt;.</p>
<p><b>Note:</b></p> <p>To use server-side (or named) cursors, you must be using <b>PostgresqlExtDatabase</b>.</p><p>To execute a query using a server-side cursor, simply wrap your select query using the <b>ServerSide()</b> helper:</p> 
<pre>large_query = PageView.select()  # Build query normally.
# Iterate over large query inside a transaction.
for page_view in ServerSide(large_query):
    # do some interesting analysis here.
    pass
# Server-side resources are released.
</pre>
<p>If you would like all <b>SELECT</b> queries to automatically use a server-side cursor, you can specify this when creating your <b>PostgresqlExtDatabase</b>:</p> 
<pre>from postgres_ext import PostgresqlExtDatabase
ss_db = PostgresqlExtDatabase('my_db', server_side_cursors=True)
</pre>
<p><b>Note:</b></p> <p>Server-side cursors live only as long as the transaction, so for this reason peewee will not automatically call <b>commit()</b> after executing a <b>SELECT</b> query. If you do not <b>commit</b> after you are done iterating, you will not release the server-side resources until the connection is closed (or the transaction is committed later). Furthermore, since peewee will by default cache rows returned by the cursor, you should always call <b>.iterator()</b> when iterating over a large query.</p><p>If you are using the <b>ServerSide()</b> helper, the transaction and call to <b>iterator()</b> will be handled transparently.</p>
<h3>Full-text search</h3>
<p>Postgresql provides sophisticated full-text search &lt;http://www.postgresql.org/docs/9.3/static/textsearch.html&gt; using special data-types (<b>tsvector</b> and <b>tsquery</b>). Documents should be stored or converted to the <b>tsvector</b> type, and search queries should be converted to <b>tsquery</b>.</p>
<p>For simple cases, you can simply use the <b>Match()</b> function, which will automatically perform the appropriate conversions, and requires no schema changes:</p> 
<pre>def blog_search(search_term):
    return Blog.select().where(
        (Blog.status == Blog.STATUS_PUBLISHED) &amp;
        Match(Blog.content, search_term))
</pre>
<p>The <b>Match()</b> function will automatically convert the left-hand operand to a <b>tsvector</b>, and the right-hand operand to a <b>tsquery</b>. For better performance, it is recommended you create a <b>GIN</b> index on the column you plan to search:</p> 
<pre>CREATE INDEX blog_full_text_search ON blog USING gin(to_tsvector(content));
</pre>
<p>Alternatively, you can use the <b>TSVectorField</b> to maintain a dedicated column for storing <b>tsvector</b> data:</p> 
<pre>class Blog(Model):
    content = TextField()
    search_content = TSVectorField()
</pre>
<p><b>Note:</b></p> <p><b>TSVectorField</b>, will automatically be created with a GIN index.</p><p>You will need to explicitly convert the incoming text data to <b>tsvector</b> when inserting or updating the <b>search_content</b> field:</p> 
<pre>content = 'Excellent blog post about peewee ORM.'
blog_entry = Blog.create(
    content=content,
    search_content=fn.to_tsvector(content))
</pre>
<p>To perform a full-text search, use <b>TSVectorField.match()</b>:</p> 
<pre>terms = 'python &amp; (sqlite | postgres)'
results = Blog.select().where(Blog.search_content.match(terms))
</pre>
<p>For more information, see the Postgres full-text search docs &lt;https://www.postgresql.org/docs/current/textsearch.html&gt;.</p> <h3>postgres_ext API notes</h3> <dl> 
<dt><b>class PostgresqlExtDatabase(database[, server_side_cursors=False[, register_hstore=False[, ...]]])</b></dt> 
<dd>Identical to <b>PostgresqlDatabase</b> but required in order to support:</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> (<i>str</i>) -- Name of database to connect to.</li> <li><b>server_side_cursors</b> (<i>bool</i>) -- Whether <b>SELECT</b> queries should utilize server-side cursors.</li> <li><b>register_hstore</b> (<i>bool</i>) -- Register the HStore extension with the connection.</li>
</ul>

<ul> <li>Server-side cursors</li> <li><b>ArrayField</b></li> <li><b>DateTimeTZField</b></li> <li><b>JSONField</b></li> <li><b>BinaryJSONField</b></li> <li><b>HStoreField</b></li> <li><b>TSVectorField</b></li>
</ul>
<p>If you wish to use the HStore extension, you must specify <b>register_hstore=True</b>.</p>
<p>If using <b>server_side_cursors</b>, also be sure to wrap your queries with <b>ServerSide()</b>.</p><dl> 
<dt><b>ServerSide(select_query)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>select_query</b> -- a <b>SelectQuery</b> instance.</dd> 
<dt><b>Rtype generator</b></dt> 

</dl>
<p>Wrap the given select query in a transaction, and call its <b>iterator()</b> method to avoid caching row instances. In order for the server-side resources to be released, be sure to exhaust the generator (iterate over all the rows).</p>
<p>Usage:</p> 
<pre>large_query = PageView.select()
for page_view in ServerSide(large_query):
    # Do something interesting.
    pass
# At this point server side resources are released.
</pre>
<dl> 
<dt><b>class ArrayField([field_class=IntegerField[, field_kwargs=None[, dimensions=1[, convert_values=False]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>field_class</b> -- a subclass of <b>Field</b>, e.g. <b>IntegerField</b>.</li> <li><b>field_kwargs</b> (<i>dict</i>) -- arguments to initialize <b>field_class</b>.</li> <li><b>dimensions</b> (<i>int</i>) -- dimensions of array.</li> <li><b>convert_values</b> (<i>bool</i>) -- apply <b>field_class</b> value conversion to array data.</li>
</ul>
<p>Field capable of storing arrays of the provided <i>field_class</i>.</p>
<p><b>Note:</b></p> <p>By default ArrayField will use a GIN index. To disable this, initialize the field with <b>index=False</b>.</p><p>You can store and retrieve lists (or lists-of-lists):</p> 
<pre>class BlogPost(BaseModel):
    content = TextField()
    tags = ArrayField(CharField)
post = BlogPost(content='awesome', tags=['foo', 'bar', 'baz'])
</pre>
<p>Additionally, you can use the <b>__getitem__</b> API to query values or slices in the database:</p> 
<pre># Get the first tag on a given blog post.
first_tag = (BlogPost
             .select(BlogPost.tags[0].alias('first_tag'))
             .where(BlogPost.id == 1)
             .dicts()
             .get())
# first_tag = {'first_tag': 'foo'}
</pre>
<p>Get a slice of values:</p> 
<pre># Get the first two tags.
two_tags = (BlogPost
            .select(BlogPost.tags[:2].alias('two'))
            .dicts()
            .get())
# two_tags = {'two': ['foo', 'bar']}
</pre>

<dl> 
<dt><b>contains(*items)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>items</b> -- One or more items that must be in the given array field.</dd>
</dl>
 
<pre># Get all blog posts that are tagged with both &quot;python&quot; and &quot;django&quot;.
Blog.select().where(Blog.tags.contains('python', 'django'))
</pre>

<dl> 
<dt><b>contains_any(*items)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>items</b> -- One or more items to search for in the given array field.</dd>
</dl>
<p>Like <b>contains()</b>, except will match rows where the array contains <i>any</i> of the given items.</p> 
<pre># Get all blog posts that are tagged with &quot;flask&quot; and/or &quot;django&quot;.
Blog.select().where(Blog.tags.contains_any('flask', 'django'))
</pre>
<dl> 
<dt><b>class DateTimeTZField(*args, **kwargs)</b></dt> 
<dd>A timezone-aware subclass of <b>DateTimeField</b>.</dd>
</dl><dl> 
<dt><b>class HStoreField(*args, **kwargs)</b></dt> 
<dd>A field for storing and retrieving arbitrary key/value pairs. For details on usage, see hstore support. <p><b>Attention:</b></p> </dd>
</dl> <p>To use the <b>HStoreField</b> you will need to be sure the <i>hstore</i> extension is registered with the connection. To accomplish this, instantiate the <b>PostgresqlExtDatabase</b> with <b>register_hstore=True</b>.</p><p><b>Note:</b></p> <p>By default <b>HStoreField</b> will use a <i>GiST</i> index. To disable this, initialize the field with <b>index=False</b>.</p>
<dl> 
<dt><b>keys()</b></dt> 
<dd>Returns the keys for a given row.</dd>
</dl> 
<pre>&gt;&gt;&gt; for h in House.select(House.address, House.features.keys().alias('keys')):
...     print(h.address, h.keys)
123 Main St [u'bath', u'garage']
</pre>

<dl> 
<dt><b>values()</b></dt> 
<dd>Return the values for a given row.</dd>
</dl> 
<pre>&gt;&gt;&gt; for h in House.select(House.address, House.features.values().alias('vals')):
...     print(h.address, h.vals)
123 Main St [u'2 bath', u'2 cars']
</pre>

<dl> 
<dt><b>items()</b></dt> 
<dd>Like python's <b>dict</b>, return the keys and values in a list-of-lists:</dd>
</dl> 
<pre>&gt;&gt;&gt; for h in House.select(House.address, House.features.items().alias('mtx')):
...     print(h.address, h.mtx)
123 Main St [[u'bath', u'2 bath'], [u'garage', u'2 cars']]
</pre>

<dl> 
<dt><b>slice(*args)</b></dt> 
<dd>Return a slice of data given a list of keys.</dd>
</dl> 
<pre>&gt;&gt;&gt; for h in House.select(House.address, House.features.slice('garage').alias('garage_data')):
...     print(h.address, h.garage_data)
123 Main St {'garage': '2 cars'}
</pre>

<dl> 
<dt><b>exists(key)</b></dt> 
<dd>Query for whether the given key exists.</dd>
</dl> 
<pre>&gt;&gt;&gt; for h in House.select(House.address, House.features.exists('garage').alias('has_garage')):
...     print(h.address, h.has_garage)
123 Main St True
&gt;&gt;&gt; for h in House.select().where(House.features.exists('garage')):
...     print(h.address, h.features['garage']) # &lt;-- just houses w/garage data
123 Main St 2 cars
</pre>

<dl> 
<dt><b>defined(key)</b></dt> 
<dd>Query for whether the given key has a value associated with it.</dd>
</dl>

<dl> 
<dt><b>update(**data)</b></dt> 
<dd>Perform an atomic update to the keys/values for a given row or rows.</dd>
</dl> 
<pre>&gt;&gt;&gt; query = House.update(features=House.features.update(
...     sqft=2000,
...     year_built=2012))
&gt;&gt;&gt; query.where(House.id == 1).execute()
</pre>

<dl> 
<dt><b>delete(*keys)</b></dt> 
<dd>Delete the provided keys for a given row or rows. <p><b>Note:</b></p> </dd>
</dl> <p>We will use an <b>UPDATE</b> query.</p> 

<pre>&gt;&gt;&gt; query = House.update(features=House.features.delete(
...     'sqft', 'year_built'))
&gt;&gt;&gt; query.where(House.id == 1).execute()
</pre>

<dl> 
<dt><b>contains(value)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>value</b> -- Either a <b>dict</b>, a <b>list</b> of keys, or a single key.</dd>
</dl>
<p>Query rows for the existence of either:</p> <ul> <li>a partial dictionary.</li> <li>a list of keys.</li> <li>a single key.</li>
</ul>
 
<pre>&gt;&gt;&gt; query = House.select()
&gt;&gt;&gt; has_garage = query.where(House.features.contains('garage'))
&gt;&gt;&gt; garage_bath = query.where(House.features.contains(['garage', 'bath']))
&gt;&gt;&gt; twocar = query.where(House.features.contains({'garage': '2 cars'}))
</pre>

<dl> 
<dt><b>contains_any(*keys)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>keys</b> -- One or more keys to search for.</dd>
</dl>
<p>Query rows for the existence of <i>any</i> key.</p>
<dl> 
<dt><b>class JSONField(dumps=None, *args, **kwargs)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>dumps</b> -- The default is to call json.dumps() or the dumps function. You can override this method to create a customized JSON wrapper.</dd>
</dl>
<p>Field class suitable for storing and querying arbitrary JSON. When using this on a model, set the field's value to a Python object (either a <b>dict</b> or a <b>list</b>). When you retrieve your value from the database it will be returned as a Python data structure.</p>
<p><b>Note:</b></p> <p>You must be using Postgres 9.2 / psycopg2 2.5 or greater.</p><p><b>Note:</b></p> <p>If you are using Postgres 9.4, strongly consider using the <b>BinaryJSONField</b> instead as it offers better performance and more powerful querying options.</p><p>Example model declaration:</p> 
<pre>db = PostgresqlExtDatabase('my_db')
class APIResponse(Model):
    url = CharField()
    response = JSONField()
    class Meta:
        database = db
</pre>
<p>Example of storing JSON data:</p> 
<pre>url = 'http://foo.com/api/resource/'
resp = json.loads(urllib2.urlopen(url).read())
APIResponse.create(url=url, response=resp)
APIResponse.create(url='http://foo.com/baz/', response={'key': 'value'})
</pre>
<p>To query, use Python's <b>[]</b> operators to specify nested key or array lookups:</p> 
<pre>APIResponse.select().where(
    APIResponse.response['key1']['nested-key'] == 'some-value')
</pre>
<p>To illustrate the use of the <b>[]</b> operators, imagine we have the following data stored in an <b>APIResponse</b>:</p> 
<pre>{
  &quot;foo&quot;: {
    &quot;bar&quot;: [&quot;i1&quot;, &quot;i2&quot;, &quot;i3&quot;],
    &quot;baz&quot;: {
      &quot;huey&quot;: &quot;mickey&quot;,
      &quot;peewee&quot;: &quot;nugget&quot;
    }
  }
}
</pre>
<p>Here are the results of a few queries:</p> 
<pre>def get_data(expression):
    # Helper function to just retrieve the results of a
    # particular expression.
    query = (APIResponse
             .select(expression.alias('my_data'))
             .dicts()
             .get())
    return query['my_data']
# Accessing the foo -&gt; bar subkey will return a JSON
# representation of the list.
get_data(APIResponse.data['foo']['bar'])
# '[&quot;i1&quot;, &quot;i2&quot;, &quot;i3&quot;]'
# In order to retrieve this list as a Python list,
# we will call .as_json() on the expression.
get_data(APIResponse.data['foo']['bar'].as_json())
# ['i1', 'i2', 'i3']
# Similarly, accessing the foo -&gt; baz subkey will
# return a JSON representation of the dictionary.
get_data(APIResponse.data['foo']['baz'])
# '{&quot;huey&quot;: &quot;mickey&quot;, &quot;peewee&quot;: &quot;nugget&quot;}'
# Again, calling .as_json() will return an actual
# python dictionary.
get_data(APIResponse.data['foo']['baz'].as_json())
# {'huey': 'mickey', 'peewee': 'nugget'}
# When dealing with simple values, either way works as
# you expect.
get_data(APIResponse.data['foo']['bar'][0])
# 'i1'
# Calling .as_json() when the result is a simple value
# will return the same thing as the previous example.
get_data(APIResponse.data['foo']['bar'][0].as_json())
# 'i1'
</pre>
<dl> 
<dt><b>class BinaryJSONField(dumps=None, *args, **kwargs)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>dumps</b> -- The default is to call json.dumps() or the dumps function. You can override this method to create a customized JSON wrapper.</dd>
</dl>
<p>Store and query arbitrary JSON documents. Data should be stored using normal Python <b>dict</b> and <b>list</b> objects, and when data is returned from the database, it will be returned using <b>dict</b> and <b>list</b> as well.</p>
<p>For examples of basic query operations, see the above code samples for <b>JSONField</b>. The example queries below will use the same <b>APIResponse</b> model described above.</p>
<p><b>Note:</b></p> <p>By default BinaryJSONField will use a GiST index. To disable this, initialize the field with <b>index=False</b>.</p><p><b>Note:</b></p> <p>You must be using Postgres 9.4 / psycopg2 2.5 or newer. If you are using Postgres 9.2 or 9.3, you can use the regular <b>JSONField</b> instead.</p>
<dl> 
<dt><b>contains(other)</b></dt> 
<dd>Test whether the given JSON data contains the given JSON. <p>Example:</p> </dd>
</dl> 
<pre>search_fragment = {
    'foo': {'bar': ['i2']}
}
query = (APIResponse
         .select()
         .where(APIResponse.data.contains(search_fragment)))
# If we're searching for a list, the list items do not need to
# be ordered in a particular way:
query = (APIResponse
         .select()
         .where(APIResponse.data.contains({
             'foo': {'bar': ['i2', 'i1']}})))
</pre>
<p>We can also search sub-keys using square-brackets:</p> 
<pre>APIResponse.select().where(
    APIResponse.data['foo']['bar'].contains(['i2', 'i1']))
</pre>

<dl> 
<dt><b>contains_any(*items)</b></dt> 
<dd>Search for the presence of one or more of the given items.</dd>
</dl> 
<pre>APIResponse.select().where(
    APIResponse.data.contains_any('foo', 'baz', 'nugget'))
</pre>
<p>Like <b>contains()</b>, we can also search sub-keys:</p> 
<pre>APIResponse.select().where(
    APIResponse.data['foo']['bar'].contains_any('i2', 'ix'))
</pre>

<dl> 
<dt><b>contains_all(*items)</b></dt> 
<dd>Search for the presence of all of the given items.</dd>
</dl> 
<pre>APIResponse.select().where(
    APIResponse.data.contains_all('foo'))
</pre>
<p>Like <b>contains_any()</b>, we can also search sub-keys:</p> 
<pre>APIResponse.select().where(
    APIResponse.data['foo']['bar'].contains_all('i1', 'i2', 'i3'))
</pre>

<dl> 
<dt><b>contained_by(other)</b></dt> 
<dd>Test whether the given JSON document is contained by (is a subset of) the given JSON document. This method is the inverse of <b>contains()</b>.</dd>
</dl> 
<pre>big_doc = {
    'foo': {
        'bar': ['i1', 'i2', 'i3'],
        'baz': {
            'huey': 'mickey',
            'peewee': 'nugget',
        }
    },
    'other_key': ['nugget', 'bear', 'kitten'],
}
APIResponse.select().where(
    APIResponse.data.contained_by(big_doc))
</pre>

<dl> 
<dt><b>concat(data)</b></dt> 
<dd>Concatenate two field data and the provided data. Note that this operation does not merge or do a &quot;deep concat&quot;.</dd>
</dl>

<dl> 
<dt><b>has_key(key)</b></dt> 
<dd>Test whether the key exists in the JSON object. <p>To find APIResponses that contain the key <b>foo</b> at the top-level:</p> </dd>
</dl> 
<pre>APIResponse.select().where(APIResponse.data.has_key('foo'))
</pre>

<dl> 
<dt><b>remove(*keys)</b></dt> 
<dd>Remove one or more keys from the top-level of the JSON object.</dd>
</dl>
<dl> 
<dt><b>Match(field, query)</b></dt> 
<dd>Generate a full-text search expression, automatically converting the left-hand operand to a <b>tsvector</b>, and the right-hand operand to a <b>tsquery</b>. <p>Example:</p> </dd>
</dl> 
<pre>def blog_search(search_term):
    return Blog.select().where(
        (Blog.status == Blog.STATUS_PUBLISHED) &amp;
        Match(Blog.content, search_term))
</pre>
<dl> 
<dt><b>class TSVectorField</b></dt> 
<dd>Field type suitable for storing <b>tsvector</b> data. This field will automatically be created with a <b>GIN</b> index for improved search performance. <p><b>Note:</b></p> </dd>
</dl> <p>Data stored in this field will still need to be manually converted to the <b>tsvector</b> type.</p><p><b>Note:</b></p> <p>By default TSVectorField will use a GIN index. To disable this, initialize the field with <b>index=False</b>.</p><p>Example usage:</p> 
<pre>class Blog(Model):
    content = TextField()
    search_content = TSVectorField()
content = 'this is a sample blog entry.'
blog_entry = Blog.create(
    content=content,
    search_content=fn.to_tsvector(content))  # Note `to_tsvector()`.
</pre>

<dl> 
<dt><b>match(query[, language=None[, plain=False]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>query</b> (<i>str</i>) -- the full-text search query.</li> <li><b>language</b> (<i>str</i>) -- language name (optional).</li> <li><b>plain</b> (<i>bool</i>) -- parse search query using plain (simple) parser.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an expression representing full-text search/match.</dd>
</dl>
<p>Example:</p> 
<pre># Perform a search using the &quot;match&quot; method.
terms = 'python &amp; (sqlite | postgres)'
results = Blog.select().where(Blog.search_content.match(terms))
</pre>
<h3>Cockroach Database</h3>
<p>CockroachDB &lt;https://www.cockroachlabs.com&gt; (CRDB) is well supported by peewee.</p> 
<pre>from playhouse.cockroachdb import CockroachDatabase
db = CockroachDatabase('my_app', user='root', host='10.1.0.8')
</pre>
<p>If you are using Cockroach Cloud &lt;https://cockroachlabs.cloud/&gt;, you may find it easier to specify the connection parameters using a connection-string:</p> 
<pre>db = CockroachDatabase('postgresql://root:secret@host:26257/defaultdb...')
</pre>
<p><b>Note:</b></p> <p>CockroachDB requires the <b>psycopg2</b> (postgres) Python driver.</p><p><b>Note:</b></p> <p>CockroachDB installation and getting-started guide can be found here: &lt;https://www.cockroachlabs.com/docs/stable/install-cockroachdb.html&gt;</p><h3>SSL Configuration</h3>
<p>SSL certificates are strongly recommended when running a Cockroach cluster. Psycopg2 supports SSL out-of-the-box, but you may need to specify some additional options when initializing your database:</p> 
<pre>db = CockroachDatabase(
    'my_app',
    user='root',
    host='10.1.0.8',
    sslmode='verify-full',  # Verify the cert common-name.
    sslrootcert='/path/to/root.crt')
# Or, alternatively, specified as part of a connection-string:
db = CockroachDatabase('postgresql://root:secret@host:26257/dbname'
                       '?sslmode=verify-full&amp;sslrootcert=/path/to/root.crt'
                       '&amp;options=--cluster=my-cluster-xyz')
</pre>
<p>More details about client verification can be found on the libpq docs &lt;https://www.postgresql.org/docs/9.1/libpq-ssl.html&gt;.</p> <h3>Cockroach Extension APIs</h3>
<p>The <b>playhouse.cockroachdb</b> extension module provides the following classes and helpers:</p> <ul> <li><b>CockroachDatabase</b> - a subclass of <b>PostgresqlDatabase</b>, designed specifically for working with CRDB.</li> <li><b>PooledCockroachDatabase</b> - like the above, but implements connection-pooling.</li> <li><b>run_transaction()</b> - runs a function inside a transaction and provides automatic client-side retry logic.</li>
</ul><p>Special field-types that may be useful when using CRDB:</p> <ul> <li><b>UUIDKeyField</b> - a primary-key field implementation that uses CRDB's <b>UUID</b> type with a default randomly-generated UUID.</li> <li><b>RowIDField</b> - a primary-key field implementation that uses CRDB's <b>INT</b> type with a default <b>unique_rowid()</b>.</li> <li><b>JSONField</b> - same as the Postgres <b>BinaryJSONField</b>, as CRDB treats JSON as JSONB.</li> <li><b>ArrayField</b> - same as the Postgres extension (but does not support multi-dimensional arrays).</li>
</ul><p>CRDB is compatible with Postgres' wire protocol and exposes a very similar SQL interface, so it is possible (though <b>not recommended</b>) to use <b>PostgresqlDatabase</b> with CRDB:</p> <dl> 
<dt>1.</dt> 
<dd>CRDB does not support nested transactions (savepoints), so the <b>atomic()</b> method has been implemented to enforce this when using <b>CockroachDatabase</b>. For more info CRDB Transactions.</dd> 
<dt>2.</dt> 
<dd>CRDB may have subtle differences in field-types, date functions and introspection from Postgres.</dd> 
<dt>3.</dt> 
<dd>CRDB-specific features are exposed by the <b>CockroachDatabase</b>, such as specifying a transaction priority or the <b>AS OF SYSTEM TIME</b> clause.</dd>
</dl><h3>CRDB Transactions</h3>
<p>CRDB does not support nested transactions (savepoints), so the <b>atomic()</b> method on the <b>CockroachDatabase</b> has been modified to raise an exception if an invalid nesting is encountered. If you would like to be able to nest transactional code, you can use the <b>transaction()</b> method, which will ensure that the outer-most block will manage the transaction (e.g., exiting a nested-block will not cause an early commit).</p>
<p>Example:</p> 
<pre>@db.transaction()
def create_user(username):
    return User.create(username=username)
def some_other_function():
    with db.transaction() as txn:
        # do some stuff...
        # This function is wrapped in a transaction, but the nested
        # transaction will be ignored and folded into the outer
        # transaction, as we are already in a wrapped-block (via the
        # context manager).
        create_user('some_user@example.com')
        # do other stuff.
    # At this point we have exited the outer-most block and the transaction
    # will be committed.
    return
</pre>
<p>CRDB provides client-side transaction retries, which are available using a special <b>run_transaction()</b> helper. This helper method accepts a callable, which is responsible for executing any transactional statements that may need to be retried.</p>
<p>Simplest possible example of <b>run_transaction()</b>:</p> 
<pre>def create_user(email):
    # Callable that accepts a single argument (the database instance) and
    # which is responsible for executing the transactional SQL.
    def callback(db_ref):
        return User.create(email=email)
    return db.run_transaction(callback, max_attempts=10)
huey = create_user('huey@example.com')
</pre>
<p><b>Note:</b></p> <p>The <b>cockroachdb.ExceededMaxAttempts</b> exception will be raised if the transaction cannot be committed after the given number of attempts. If the SQL is mal-formed, violates a constraint, etc., then the function will raise the exception to the caller.</p><p>Example of using <b>run_transaction()</b> to implement client-side retries for a transaction that transfers an amount from one account to another:</p> 
<pre>from playhouse.cockroachdb import CockroachDatabase
db = CockroachDatabase('my_app')
def transfer_funds(from_id, to_id, amt):
    &quot;&quot;&quot;
    Returns a 3-tuple of (success?, from balance, to balance). If there are
    not sufficient funds, then the original balances are returned.
    &quot;&quot;&quot;
    def thunk(db_ref):
        src, dest = (Account
                     .select()
                     .where(Account.id.in_([from_id, to_id])))
        if src.id != from_id:
            src, dest = dest, src  # Swap order.
        # Cannot perform transfer, insufficient funds!
        if src.balance &lt; amt:
            return False, src.balance, dest.balance
        # Update each account, returning the new balance.
        src, = (Account
                .update(balance=Account.balance - amt)
                .where(Account.id == from_id)
                .returning(Account.balance)
                .execute())
        dest, = (Account
                 .update(balance=Account.balance + amt)
                 .where(Account.id == to_id)
                 .returning(Account.balance)
                 .execute())
        return True, src.balance, dest.balance
    # Perform the queries that comprise a logical transaction. In the
    # event the transaction fails due to contention, it will be auto-
    # matically retried (up to 10 times).
    return db.run_transaction(thunk, max_attempts=10)
</pre>
<h3>CRDB APIs</h3> <dl> 
<dt><b>class CockroachDatabase(database[, **kwargs])</b></dt> 
<dd>CockroachDB implementation, based on the <b>PostgresqlDatabase</b> and using the <b>psycopg2</b> driver. <p>Additional keyword arguments are passed to the psycopg2 connection constructor, and may be used to specify the database <b>user</b>, <b>port</b>, etc.</p> <p>Alternatively, the connection details can be specified in URL-form.</p> </dd>
</dl> <dl> 
<dt><b>run_transaction(callback[, max_attempts=None[, system_time=None[, priority=None]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>callback</b> -- callable that accepts a single <b>db</b> parameter (which will be the database instance this method is called from).</li> <li><b>max_attempts</b> (<i>int</i>) -- max number of times to try before giving up.</li> <li><b>system_time</b> (<i>datetime</i>) -- execute the transaction <b>AS OF SYSTEM TIME</b> with respect to the given value.</li> <li><b>priority</b> (<i>str</i>) -- either &quot;low&quot;, &quot;normal&quot; or &quot;high&quot;.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>returns the value returned by the callback.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>ExceededMaxAttempts</b> if <b>max_attempts</b> is exceeded.</dd>
</dl>
<p>Run SQL in a transaction with automatic client-side retries.</p>
<p>User-provided <b>callback</b>:</p> <ul> <li><b>Must</b> accept one parameter, the <b>db</b> instance representing the connection the transaction is running under.</li> <li><b>Must</b> not attempt to commit, rollback or otherwise manage the transaction.</li> <li><b>May</b> be called more than one time.</li> <li><b>Should</b> ideally only contain SQL operations.</li>
</ul>
<p>Additionally, the database must not have any open transactions at the time this function is called, as CRDB does not support nested transactions. Attempting to do so will raise a <b>NotImplementedError</b>.</p>
<p>Simplest possible example:</p> 
<pre>def create_user(email):
    def callback(db_ref):
        return User.create(email=email)
    return db.run_transaction(callback, max_attempts=10)
user = create_user('huey@example.com')
</pre>
<dl> 
<dt><b>class PooledCockroachDatabase(database[, **kwargs])</b></dt> 
<dd>CockroachDB connection-pooling implementation, based on <b>PooledPostgresqlDatabase</b>. Implements the same APIs as <b>CockroachDatabase</b>, but will do client-side connection pooling.</dd>
</dl><dl> 
<dt><b>run_transaction(db, callback[, max_attempts=None[, system_time=None[, priority=None]]])</b></dt> 
<dd>Run SQL in a transaction with automatic client-side retries. See <b>CockroachDatabase.run_transaction()</b> for details.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>db</b> (<i>CockroachDatabase</i>) -- database instance.</li> <li><b>callback</b> -- callable that accepts a single <b>db</b> parameter (which will be the same as the value passed above).</li>
</ul>
<p><b>Note:</b></p> <p>This function is equivalent to the identically-named method on the <b>CockroachDatabase</b> class.</p><dl> 
<dt><b>class UUIDKeyField</b></dt> 
<dd>UUID primary-key field that uses the CRDB <b>gen_random_uuid()</b> function to automatically populate the initial value.</dd>
</dl><dl> 
<dt><b>class RowIDField</b></dt> 
<dd>Auto-incrementing integer primary-key field that uses the CRDB <b>unique_rowid()</b> function to automatically populate the initial value.</dd>
</dl><p>See also:</p> <ul> <li><b>BinaryJSONField</b> from the Postgresql extension (available in the <b>cockroachdb</b> extension module, and aliased to <b>JSONField</b>).</li> <li><b>ArrayField</b> from the Postgresql extension.</li>
</ul><h3>MySQL Extensions</h3>
<p>Peewee provides an alternate database implementation for using the mysql-connector &lt;https://dev.mysql.com/doc/connector-python/en/&gt; driver or the mariadb-connector &lt;https://mariadb-corporation.github.io/mariadb-connector-python/&gt;. The implementations can be found in <b>playhouse.mysql_ext</b>.</p> <dl> 
<dt><b>class MySQLConnectorDatabase(database, **kwargs)</b></dt> 
<dd>Database implementation using mysql-connector &lt;https://dev.mysql.com/doc/connector-python/en/&gt;. Full list of supported connection parameters &lt;https://dev.mysql.com/doc/connector-python/en/connector-python-connectargs.html&gt;. <p>Example usage of mysql-connector:</p> </dd>
</dl> 
<pre>from playhouse.mysql_ext import MySQLConnectorDatabase
# MySQL database implementation that utilizes mysql-connector driver.
db = MySQLConnectorDatabase('my_database', host='1.2.3.4', user='mysql')
</pre>
<dl> 
<dt><b>class MariaDBConnectorDatabase(database, **kwargs)</b></dt> 
<dd>Database implementation using mariadb-connector &lt;https://mariadb-corporation.github.io/mariadb-connector-python/&gt;. Full list of supported connection parameters &lt;https://mariadb-corporation.github.io/mariadb-connector-python/module.html#constructors&gt;. <p>Example usage of mariadb-connector:</p> </dd>
</dl> 
<pre>from playhouse.mysql_ext import MariaDBConnectorDatabase
# MySQL database implementation that utilizes mysql-connector driver.
db = MariaDBConnectorDatabase('my_database', host='1.2.3.4', user='mysql')
</pre>
<p><b>Note:</b></p> <p>The <b>MariaDBConnectorDatabase</b> does <b>not</b> accept the following parameters:</p>
<ul> <li><b>charset</b> (it is always utf8mb4)</li> <li><b>sql_mode</b></li> <li><b>use_unicode</b></li>
</ul>
<p>Additional MySQL-specific helpers:</p> <dl> 
<dt><b>class JSONField</b></dt> 
<dd>Extends <b>TextField</b> and implements transparent JSON encoding and decoding in Python.</dd>
</dl> <dl> 
<dt><b>extract(path)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>path</b> (<i>str</i>) -- a JSON path, e.g. <b>$.key1</b></dd>
</dl>
<p>Extract a value from a JSON document at the given path.</p>
<dl> 
<dt><b>Match(columns, expr[, modifier=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>columns</b> -- a single <b>Field</b> or a tuple of multiple fields.</li> <li><b>expr</b> (<i>str</i>) -- the full-text search expression.</li> <li><b>modifier</b> (<i>str</i>) -- optional modifiers for the search, e.g. <i>'in boolean mode'</i>.</li>
</ul>
<p>Helper class for constructing MySQL full-text search queries of the form:</p> 
<pre>MATCH (columns, ...) AGAINST (expr[ modifier])
</pre>
<h3>DataSet</h3>
<p>The <i>dataset</i> module contains a high-level API for working with databases modeled after the popular project of the same name &lt;https://dataset.readthedocs.io/en/latest/index.html&gt;. The aims of the <i>dataset</i> module are to provide:</p> <ul> <li>A simplified API for working with relational data, along the lines of working with JSON.</li> <li>An easy way to export relational data as JSON or CSV.</li> <li>An easy way to import JSON or CSV data into a relational database.</li>
</ul><p>A minimal data-loading script might look like this:</p> 
<pre>from playhouse.dataset import DataSet
db = DataSet('sqlite:///:memory:')
table = db['sometable']
table.insert(name='Huey', age=3)
table.insert(name='Mickey', age=5, gender='male')
huey = table.find_one(name='Huey')
print(huey)
# {'age': 3, 'gender': None, 'id': 1, 'name': 'Huey'}
for obj in table:
    print(obj)
# {'age': 3, 'gender': None, 'id': 1, 'name': 'Huey'}
# {'age': 5, 'gender': 'male', 'id': 2, 'name': 'Mickey'}
</pre>
<p>You can insert, update or delete using the dictionary APIs as well:</p> 
<pre>huey = table.find_one(name='Huey')
# {'age': 3, 'gender': None, 'id': 1, 'name': 'Huey'}
# Perform an update by supplying a partial record of changes.
table[1] = {'gender': 'male', 'age': 4}
print(table[1])
# {'age': 4, 'gender': 'male', 'id': 1, 'name': 'Huey'}
# Or insert a new record:
table[3] = {'name': 'Zaizee', 'age': 2}
print(table[3])
# {'age': 2, 'gender': None, 'id': 3, 'name': 'Zaizee'}
# Or delete a record:
del table[3]  # Remove the row we just added.
</pre>
<p>You can export or import data using <b>freeze()</b> and <b>thaw()</b>:</p> 
<pre># Export table content to the `users.json` file.
db.freeze(table.all(), format='json', filename='users.json')
# Import data from a CSV file into a new table. Columns will be automatically
# created for each field in the CSV file.
new_table = db['stats']
new_table.thaw(format='csv', filename='monthly_stats.csv')
</pre>
<h3>Getting started</h3>
<p><b>DataSet</b> objects are initialized by passing in a database URL of the format <b>dialect://user:password@host/dbname</b>. See the Database URL section for examples of connecting to various databases.</p> 
<pre># Create an in-memory SQLite database.
db = DataSet('sqlite:///:memory:')
</pre>
<h3>Storing data</h3>
<p>To store data, we must first obtain a reference to a table. If the table does not exist, it will be created automatically:</p> 
<pre># Get a table reference, creating the table if it does not exist.
table = db['users']
</pre>
<p>We can now <b>insert()</b> new rows into the table. If the columns do not exist, they will be created automatically:</p> 
<pre>table.insert(name='Huey', age=3, color='white')
table.insert(name='Mickey', age=5, gender='male')
</pre>
<p>To update existing entries in the table, pass in a dictionary containing the new values and filter conditions. The list of columns to use as filters is specified in the <i>columns</i> argument. If no filter columns are specified, then all rows will be updated.</p> 
<pre># Update the gender for &quot;Huey&quot;.
table.update(name='Huey', gender='male', columns=['name'])
# Update all records. If the column does not exist, it will be created.
table.update(favorite_orm='peewee')
</pre>
<h3>Importing data</h3>
<p>To import data from an external source, such as a JSON or CSV file, you can use the <b>thaw()</b> method. By default, new columns will be created for any attributes encountered. If you wish to only populate columns that are already defined on a table, you can pass in <b>strict=True</b>.</p> 
<pre># Load data from a JSON file containing a list of objects.
table = dataset['stock_prices']
table.thaw(filename='stocks.json', format='json')
table.all()[:3]
# Might print...
[{'id': 1, 'ticker': 'GOOG', 'price': 703},
 {'id': 2, 'ticker': 'AAPL', 'price': 109},
 {'id': 3, 'ticker': 'AMZN', 'price': 300}]
</pre>
<h3>Using transactions</h3>
<p>DataSet supports nesting transactions using a simple context manager.</p> 
<pre>table = db['users']
with db.transaction() as txn:
    table.insert(name='Charlie')
    with db.transaction() as nested_txn:
        # Set Charlie's favorite ORM to Django.
        table.update(name='Charlie', favorite_orm='django', columns=['name'])
        # jk/lol
        nested_txn.rollback()
</pre>
<h3>Inspecting the database</h3>
<p>You can use the <b>tables()</b> method to list the tables in the current database:</p> 
<pre>&gt;&gt;&gt; print(db.tables)
['sometable', 'user']
</pre>
<p>And for a given table, you can print the columns:</p> 
<pre>&gt;&gt;&gt; table = db['user']
&gt;&gt;&gt; print(table.columns)
['id', 'age', 'name', 'gender', 'favorite_orm']
</pre>
<p>We can also find out how many rows are in a table:</p> 
<pre>&gt;&gt;&gt; print(len(db['user']))
3
</pre>
<h3>Reading data</h3>
<p>To retrieve all rows, you can use the <b>all()</b> method:</p> 
<pre># Retrieve all the users.
users = db['user'].all()
# We can iterate over all rows without calling `.all()`
for user in db['user']:
    print(user['name'])
</pre>
<p>Specific objects can be retrieved using <b>find()</b> and <b>find_one()</b>.</p> 
<pre># Find all the users who like peewee.
peewee_users = db['user'].find(favorite_orm='peewee')
# Find Huey.
huey = db['user'].find_one(name='Huey')
</pre>
<h3>Exporting data</h3>
<p>To export data, use the <b>freeze()</b> method, passing in the query you wish to export:</p> 
<pre>peewee_users = db['user'].find(favorite_orm='peewee')
db.freeze(peewee_users, format='json', filename='peewee_users.json')
</pre>
<h3>API</h3> <dl> 
<dt><b>class DataSet(url, **kwargs)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>url</b> -- A database URL or a <b>Database</b> instance. For details on using a URL, see Database URL for examples.</li> <li><b>kwargs</b> -- additional keyword arguments passed to <b>Introspector.generate_models()</b> when introspecting the db.</li>
</ul>
<p>The <i>DataSet</i> class provides a high-level API for working with relational databases.</p> <dl> 
<dt><b>tables</b></dt> 
<dd>Return a list of tables stored in the database. This list is computed dynamically each time it is accessed.</dd>
</dl>

<dl> 
<dt><b>__getitem__(table_name)</b></dt> 
<dd>Provide a <b>Table</b> reference to the specified table. If the table does not exist, it will be created.</dd>
</dl>

<dl> 
<dt><b>query(sql[, params=None[, commit=True]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>sql</b> (<i>str</i>) -- A SQL query.</li> <li><b>params</b> (<i>list</i>) -- Optional parameters for the query.</li> <li><b>commit</b> (<i>bool</i>) -- Whether the query should be committed upon execution.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A database cursor.</dd>
</dl>
<p>Execute the provided query against the database.</p>

<dl> 
<dt><b>transaction()</b></dt> 
<dd>Create a context manager representing a new transaction (or savepoint).</dd>
</dl>

<dl> 
<dt><b>freeze(query[, format='csv'[, filename=None[, file_obj=None[, encoding='utf8'[, **kwargs]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>query</b> -- A <b>SelectQuery</b>, generated using <b>all()</b> or <i>~Table.find</i>.</li> <li><b>format</b> -- Output format. By default, <i>csv</i> and <i>json</i> are supported.</li> <li><b>filename</b> -- Filename to write output to.</li> <li><b>file_obj</b> -- File-like object to write output to.</li> <li><b>encoding</b> (<i>str</i>) -- File encoding.</li> <li><b>kwargs</b> -- Arbitrary parameters for export-specific functionality.</li>
</ul>

<dl> 
<dt><b>thaw(table[, format='csv'[, filename=None[, file_obj=None[, strict=False[, encoding='utf8'[, **kwargs]]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- The name of the table to load data into.</li> <li><b>format</b> -- Input format. By default, <i>csv</i> and <i>json</i> are supported.</li> <li><b>filename</b> -- Filename to read data from.</li> <li><b>file_obj</b> -- File-like object to read data from.</li> <li><b>strict</b> (<i>bool</i>) -- Whether to store values for columns that do not already exist on the table.</li> <li><b>encoding</b> (<i>str</i>) -- File encoding.</li> <li><b>kwargs</b> -- Arbitrary parameters for import-specific functionality.</li>
</ul>

<dl> 
<dt><b>connect()</b></dt> 
<dd>Open a connection to the underlying database. If a connection is not opened explicitly, one will be opened the first time a query is executed.</dd>
</dl>

<dl> 
<dt><b>close()</b></dt> 
<dd>Close the connection to the underlying database.</dd>
</dl>
<dl> 
<dt><b>class Table(dataset, name, model_class)</b></dt> 

</dl> <dl> 
<dt><b>Noindex</b></dt> 

</dl>
<p>Provides a high-level API for working with rows in a given table.</p> <dl> 
<dt><b>columns</b></dt> 
<dd>Return a list of columns in the given table.</dd>
</dl>

<dl> 
<dt><b>model_class</b></dt> 
<dd>A dynamically-created <b>Model</b> class.</dd>
</dl>

<dl> 
<dt><b>create_index(columns[, unique=False])</b></dt> 
<dd>Create an index on the given columns:</dd>
</dl> 
<pre># Create a unique index on the `username` column.
db['users'].create_index(['username'], unique=True)
</pre>

<dl> 
<dt><b>insert(**data)</b></dt> 
<dd>Insert the given data dictionary into the table, creating new columns as needed.</dd>
</dl>

<dl> 
<dt><b>update(columns=None, conjunction=None, **data)</b></dt> 
<dd>Update the table using the provided data. If one or more columns are specified in the <i>columns</i> parameter, then those columns' values in the <i>data</i> dictionary will be used to determine which rows to update.</dd>
</dl> 
<pre># Update all rows.
db['users'].update(favorite_orm='peewee')
# Only update Huey's record, setting his age to 3.
db['users'].update(name='Huey', age=3, columns=['name'])
</pre>

<dl> 
<dt><b>find(**query)</b></dt> 
<dd>Query the table for rows matching the specified equality conditions. If no query is specified, then all rows are returned.</dd>
</dl> 
<pre>peewee_users = db['users'].find(favorite_orm='peewee')
</pre>

<dl> 
<dt><b>find_one(**query)</b></dt> 
<dd>Return a single row matching the specified equality conditions. If no matching row is found then <b>None</b> will be returned.</dd>
</dl> 
<pre>huey = db['users'].find_one(name='Huey')
</pre>

<dl> 
<dt><b>all()</b></dt> 
<dd>Return all rows in the given table.</dd>
</dl>

<dl> 
<dt><b>delete(**query)</b></dt> 
<dd>Delete all rows matching the given equality conditions. If no query is provided, then all rows will be deleted.</dd>
</dl> 
<pre># Adios, Django!
db['users'].delete(favorite_orm='Django')
# Delete all the secret messages.
db['secret_messages'].delete()
</pre>

<dl> 
<dt><b>freeze([format='csv'[, filename=None[, file_obj=None[, **kwargs]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>format</b> -- Output format. By default, <i>csv</i> and <i>json</i> are supported.</li> <li><b>filename</b> -- Filename to write output to.</li> <li><b>file_obj</b> -- File-like object to write output to.</li> <li><b>kwargs</b> -- Arbitrary parameters for export-specific functionality.</li>
</ul>

<dl> 
<dt><b>thaw([format='csv'[, filename=None[, file_obj=None[, strict=False[, **kwargs]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>format</b> -- Input format. By default, <i>csv</i> and <i>json</i> are supported.</li> <li><b>filename</b> -- Filename to read data from.</li> <li><b>file_obj</b> -- File-like object to read data from.</li> <li><b>strict</b> (<i>bool</i>) -- Whether to store values for columns that do not already exist on the table.</li> <li><b>kwargs</b> -- Arbitrary parameters for import-specific functionality.</li>
</ul>
<h3>Fields</h3>
<p>These fields can be found in the <b>playhouse.fields</b> module.</p> <dl> 
<dt><b>class CompressedField([compression_level=6[, algorithm='zlib'[, **kwargs]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>compression_level</b> (<i>int</i>) -- A value from 0 to 9.</li> <li><b>algorithm</b> (<i>str</i>) -- Either <b>'zlib'</b> or <b>'bz2'</b>.</li>
</ul>
<p>Stores compressed data using the specified algorithm. This field extends <b>BlobField</b>, transparently storing a compressed representation of the data in the database.</p><dl> 
<dt><b>class PickleField</b></dt> 
<dd>Stores arbitrary Python data by transparently pickling and un-pickling data stored in the field. This field extends <b>BlobField</b>. If the <b>cPickle</b> module is available, it will be used.</dd>
</dl><h3>Hybrid Attributes</h3>
<p>Hybrid attributes encapsulate functionality that operates at both the Python <i>and</i> SQL levels. The idea for hybrid attributes comes from a feature of the same name in SQLAlchemy &lt;https://docs.sqlalchemy.org/en/14/orm/extensions/hybrid.html&gt;. Consider the following example:</p> 
<pre>class Interval(Model):
    start = IntegerField()
    end = IntegerField()
    @hybrid_property
    def length(self):
        return self.end - self.start
    @hybrid_method
    def contains(self, point):
        return (self.start &lt;= point) &amp; (point &lt; self.end)
</pre>
<p>The <i>hybrid attribute</i> gets its name from the fact that the <b>length</b> attribute will behave differently depending on whether it is accessed via the <b>Interval</b> class or an <b>Interval</b> instance.</p>
<p>If accessed via an instance, then it behaves just as you would expect.</p>
<p>If accessed via the <b>Interval.length</b> class attribute, however, the length calculation will be expressed as a SQL expression. For example:</p> 
<pre>query = Interval.select().where(Interval.length &gt; 5)
</pre>
<p>This query will be equivalent to the following SQL:</p> 
<pre>SELECT &quot;t1&quot;.&quot;id&quot;, &quot;t1&quot;.&quot;start&quot;, &quot;t1&quot;.&quot;end&quot;
FROM &quot;interval&quot; AS t1
WHERE ((&quot;t1&quot;.&quot;end&quot; - &quot;t1&quot;.&quot;start&quot;) &gt; 5)
</pre>
<p>The <b>playhouse.hybrid</b> module also contains a decorator for implementing hybrid methods which can accept parameters. As with hybrid properties, when accessed via a model instance, then the function executes normally as-written. When the hybrid method is called on the class, however, it will generate a SQL expression.</p>
<p>Example:</p> 
<pre>query = Interval.select().where(Interval.contains(2))
</pre>
<p>This query is equivalent to the following SQL:</p> 
<pre>SELECT &quot;t1&quot;.&quot;id&quot;, &quot;t1&quot;.&quot;start&quot;, &quot;t1&quot;.&quot;end&quot;
FROM &quot;interval&quot; AS t1
WHERE ((&quot;t1&quot;.&quot;start&quot; &lt;= 2) AND (2 &lt; &quot;t1&quot;.&quot;end&quot;))
</pre>
<p>There is an additional API for situations where the python implementation differs slightly from the SQL implementation. Let's add a <b>radius</b> method to the <b>Interval</b> model. Because this method calculates an absolute value, we will use the Python <b>abs()</b> function for the instance portion and the <b>fn.ABS()</b> SQL function for the class portion.</p> 
<pre>class Interval(Model):
    start = IntegerField()
    end = IntegerField()
    @hybrid_property
    def length(self):
        return self.end - self.start
    @hybrid_property
    def radius(self):
        return abs(self.length) / 2
    @radius.expression
    def radius(cls):
        return fn.ABS(cls.length) / 2
</pre>
<p>What is neat is that both the <b>radius</b> implementations refer to the <b>length</b> hybrid attribute! When accessed via an <b>Interval</b> instance, the radius calculation will be executed in Python. When invoked via an <b>Interval</b> class, we will get the appropriate SQL.</p>
<p>Example:</p> 
<pre>query = Interval.select().where(Interval.radius &lt; 3)
</pre>
<p>This query is equivalent to the following SQL:</p> 
<pre>SELECT &quot;t1&quot;.&quot;id&quot;, &quot;t1&quot;.&quot;start&quot;, &quot;t1&quot;.&quot;end&quot;
FROM &quot;interval&quot; AS t1
WHERE ((abs(&quot;t1&quot;.&quot;end&quot; - &quot;t1&quot;.&quot;start&quot;) / 2) &lt; 3)
</pre>
<p>Pretty neat, right? Thanks for the cool idea, SQLAlchemy!</p> <h3>Hybrid API</h3> <dl> 
<dt><b>class hybrid_method(func[, expr=None])</b></dt> 
<dd>Method decorator that allows the definition of a Python object method with both instance-level and class-level behavior. <p>Example:</p> </dd>
</dl> 
<pre>class Interval(Model):
    start = IntegerField()
    end = IntegerField()
    @hybrid_method
    def contains(self, point):
        return (self.start &lt;= point) &amp; (point &lt; self.end)
</pre>
<p>When called with an <b>Interval</b> instance, the <b>contains</b> method will behave as you would expect. When called as a classmethod, though, a SQL expression will be generated:</p> 
<pre>query = Interval.select().where(Interval.contains(2))
</pre>
<p>Would generate the following SQL:</p> 
<pre>SELECT &quot;t1&quot;.&quot;id&quot;, &quot;t1&quot;.&quot;start&quot;, &quot;t1&quot;.&quot;end&quot;
FROM &quot;interval&quot; AS t1
WHERE ((&quot;t1&quot;.&quot;start&quot; &lt;= 2) AND (2 &lt; &quot;t1&quot;.&quot;end&quot;))
</pre>

<dl> 
<dt><b>expression(expr)</b></dt> 
<dd>Method decorator for specifying the SQL-expression producing method.</dd>
</dl>
<dl> 
<dt><b>class hybrid_property(fget[, fset=None[, fdel=None[, expr=None]]])</b></dt> 
<dd>Method decorator that allows the definition of a Python object property with both instance-level and class-level behavior. <p>Examples:</p> </dd>
</dl> 
<pre>class Interval(Model):
    start = IntegerField()
    end = IntegerField()
    @hybrid_property
    def length(self):
        return self.end - self.start
    @hybrid_property
    def radius(self):
        return abs(self.length) / 2
    @radius.expression
    def radius(cls):
        return fn.ABS(cls.length) / 2
</pre>
<p>When accessed on an <b>Interval</b> instance, the <b>length</b> and <b>radius</b> properties will behave as you would expect. When accessed as class attributes, though, a SQL expression will be generated instead:</p> 
<pre>query = (Interval
         .select()
         .where(
             (Interval.length &gt; 6) &amp;
             (Interval.radius &gt;= 3)))
</pre>
<p>Would generate the following SQL:</p> 
<pre>SELECT &quot;t1&quot;.&quot;id&quot;, &quot;t1&quot;.&quot;start&quot;, &quot;t1&quot;.&quot;end&quot;
FROM &quot;interval&quot; AS t1
WHERE (
    ((&quot;t1&quot;.&quot;end&quot; - &quot;t1&quot;.&quot;start&quot;) &gt; 6) AND
    ((abs(&quot;t1&quot;.&quot;end&quot; - &quot;t1&quot;.&quot;start&quot;) / 2) &gt;= 3)
)
</pre>
<h3>Key/Value Store</h3>
<p>The <b>playhouse.kv</b> module contains the implementation of a persistent dictionary.</p> <dl> 
<dt><b>class KeyValue([key_field=None[, value_field=None[, ordered=False[, database=None[, table_name='keyvalue']]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>key_field</b> (<i>Field</i>) -- field to use for key. Defaults to <b>CharField</b>. <b>Must have</b> <b>primary_key=True</b>.</li> <li><b>value_field</b> (<i>Field</i>) -- field to use for value. Defaults to <b>PickleField</b>.</li> <li><b>ordered</b> (<i>bool</i>) -- data should be returned in key-sorted order.</li> <li><b>database</b> (<i>Database</i>) -- database where key/value data is stored. If not specified, an in-memory SQLite database will be used.</li> <li><b>table_name</b> (<i>str</i>) -- table name for data storage.</li>
</ul>
<p>Dictionary-like API for storing key/value data. Like dictionaries, supports the expected APIs, but also has the added capability of accepting expressions for getting, setting and deleting items.</p>
<p>Table is created automatically (if it doesn't exist) when the <b>KeyValue</b> is instantiated.</p>
<p>Uses efficient upsert implementation for setting and updating/overwriting key/value pairs.</p>
<p>Basic examples:</p> 
<pre># Create a key/value store, which uses an in-memory SQLite database
# for data storage.
KV = KeyValue()
# Set (or overwrite) the value for &quot;k1&quot;.
KV['k1'] = 'v1'
# Set (or update) multiple keys at once (uses an efficient upsert).
KV.update(k2='v2', k3='v3')
# Getting values works as you'd expect.
assert KV['k2'] == 'v2'
# We can also do this:
for value in KV[KV.key &gt; 'k1']:
    print(value)
# 'v2'
# 'v3'
# Update multiple values at once using expression:
KV[KV.key &gt; 'k1'] = 'vx'
# What's stored in the KV?
print(dict(KV))
# {'k1': 'v1', 'k2': 'vx', 'k3': 'vx'}
# Delete a single item.
del KV['k2']
# How many items are stored in the KV?
print(len(KV))
# 2
# Delete items that match the given condition.
del KV[KV.key &gt; 'k1']
</pre>

<dl> 
<dt><b>__contains__(expr)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>expr</b> -- a single key or an expression</dd> 
<dt><b>Returns</b></dt> 
<dd>Boolean whether key/expression exists.</dd>
</dl>
<p>Example:</p> 
<pre>&gt;&gt;&gt; kv = KeyValue()
&gt;&gt;&gt; kv.update(k1='v1', k2='v2')
&gt;&gt;&gt; 'k1' in kv
True
&gt;&gt;&gt; 'kx' in kv
False
&gt;&gt;&gt; (KV.key &lt; 'k2') in KV
True
&gt;&gt;&gt; (KV.key &gt; 'k2') in KV
False
</pre>

<dl> 
<dt><b>__len__()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>Count of items stored.</dd>
</dl>

<dl> 
<dt><b>__getitem__(expr)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>expr</b> -- a single key or an expression.</dd> 
<dt><b>Returns</b></dt> 
<dd>value(s) corresponding to key/expression.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>KeyError</b> if single key given and not found.</dd>
</dl>
<p>Examples:</p> 
<pre>&gt;&gt;&gt; KV = KeyValue()
&gt;&gt;&gt; KV.update(k1='v1', k2='v2', k3='v3')
&gt;&gt;&gt; KV['k1']
'v1'
&gt;&gt;&gt; KV['kx']
KeyError: &quot;kx&quot; not found
&gt;&gt;&gt; KV[KV.key &gt; 'k1']
['v2', 'v3']
&gt;&gt;&gt; KV[KV.key &lt; 'k1']
[]
</pre>

<dl> 
<dt><b>__setitem__(expr, value)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>expr</b> -- a single key or an expression.</li> <li><b>value</b> -- value to set for key(s)</li>
</ul>
<p>Set value for the given key. If <b>expr</b> is an expression, then any keys matching the expression will have their value updated.</p>
<p>Example:</p> 
<pre>&gt;&gt;&gt; KV = KeyValue()
&gt;&gt;&gt; KV.update(k1='v1', k2='v2', k3='v3')
&gt;&gt;&gt; KV['k1'] = 'v1-x'
&gt;&gt;&gt; print(KV['k1'])
'v1-x'
&gt;&gt;&gt; KV[KV.key &gt;= 'k2'] = 'v99'
&gt;&gt;&gt; dict(KV)
{'k1': 'v1-x', 'k2': 'v99', 'k3': 'v99'}
</pre>

<dl> 
<dt><b>__delitem__(expr)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>expr</b> -- a single key or an expression.</dd>
</dl>
<p>Delete the given key. If an expression is given, delete all keys that match the expression.</p>
<p>Example:</p> 
<pre>&gt;&gt;&gt; KV = KeyValue()
&gt;&gt;&gt; KV.update(k1=1, k2=2, k3=3)
&gt;&gt;&gt; del KV['k1']  # Deletes &quot;k1&quot;.
&gt;&gt;&gt; del KV['k1']
KeyError: &quot;k1&quot; does not exist
&gt;&gt;&gt; del KV[KV.key &gt; 'k2']  # Deletes &quot;k3&quot;.
&gt;&gt;&gt; del KV[KV.key &gt; 'k99']  # Nothing deleted, no keys match.
</pre>

<dl> 
<dt><b>keys()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>an iterable of all keys in the table.</dd>
</dl>

<dl> 
<dt><b>values()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>an iterable of all values in the table.</dd>
</dl>

<dl> 
<dt><b>items()</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>an iterable of all key/value pairs in the table.</dd>
</dl>

<dl> 
<dt><b>update([__data=None[, **mapping]])</b></dt> 
<dd>Efficiently bulk-insert or replace the given key/value pairs. <p>Example:</p> </dd>
</dl> 
<pre>&gt;&gt;&gt; KV = KeyValue()
&gt;&gt;&gt; KV.update(k1=1, k2=2)  # Sets 'k1'=1, 'k2'=2.
&gt;&gt;&gt; dict(KV)
{'k1': 1, 'k2': 2}
&gt;&gt;&gt; KV.update(k2=22, k3=3)  # Updates 'k2'-&gt;22, sets 'k3'=3.
&gt;&gt;&gt; dict(KV)
{'k1': 1, 'k2': 22, 'k3': 3}
&gt;&gt;&gt; KV.update({'k2': -2, 'k4': 4})  # Also can pass a dictionary.
&gt;&gt;&gt; dict(KV)
{'k1': 1, 'k2': -2, 'k3': 3, 'k4': 4}
</pre>

<dl> 
<dt><b>get(expr[, default=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>expr</b> -- a single key or an expression.</li> <li><b>default</b> -- default value if key not found.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>value of given key/expr or default if single key not found.</dd>
</dl>
<p>Get the value at the given key. If the key does not exist, the default value is returned, unless the key is an expression in which case an empty list will be returned.</p>

<dl> 
<dt><b>pop(expr[, default=Sentinel])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>expr</b> -- a single key or an expression.</li> <li><b>default</b> -- default value if key does not exist.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>value of given key/expr or default if single key not found.</dd>
</dl>
<p>Get value and delete the given key. If the key does not exist, the default value is returned, unless the key is an expression in which case an empty list is returned.</p>

<dl> 
<dt><b>clear()</b></dt> 
<dd>Remove all items from the key-value table.</dd>
</dl>
<h3>Shortcuts</h3>
<p>This module contains helper functions for expressing things that would otherwise be somewhat verbose or cumbersome using peewee's APIs. There are also helpers for serializing models to dictionaries and vice-versa.</p> <dl> 
<dt><b>model_to_dict(model[, recurse=True[, backrefs=False[, only=None[, exclude=None[, extra_attrs=None[, fields_from_query=None[, max_depth=None[, manytomany=False]]]]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>recurse</b> (<i>bool</i>) -- Whether foreign-keys should be recursed.</li> <li><b>backrefs</b> (<i>bool</i>) -- Whether lists of related objects should be recursed.</li> <li><b>only</b> -- A list (or set) of field instances which should be included in the result dictionary.</li> <li><b>exclude</b> -- A list (or set) of field instances which should be excluded from the result dictionary.</li> <li><b>extra_attrs</b> -- A list of attribute or method names on the instance which should be included in the dictionary.</li> <li><b>fields_from_query</b> (<i>Select</i>) -- The <b>SelectQuery</b> that created this model instance. Only the fields and values explicitly selected by the query will be serialized.</li> <li><b>max_depth</b> (<i>int</i>) -- Maximum depth when recursing.</li> <li><b>manytomany</b> (<i>bool</i>) -- Process many-to-many fields.</li>
</ul>
<p>Convert a model instance (and optionally any related instances) to a dictionary.</p>
<p>Examples:</p> 
<pre>&gt;&gt;&gt; user = User.create(username='charlie')
&gt;&gt;&gt; model_to_dict(user)
{'id': 1, 'username': 'charlie'}
&gt;&gt;&gt; model_to_dict(user, backrefs=True)
{'id': 1, 'tweets': [], 'username': 'charlie'}
&gt;&gt;&gt; t1 = Tweet.create(user=user, message='tweet-1')
&gt;&gt;&gt; t2 = Tweet.create(user=user, message='tweet-2')
&gt;&gt;&gt; model_to_dict(user, backrefs=True)
{
  'id': 1,
  'tweets': [
    {'id': 1, 'message': 'tweet-1'},
    {'id': 2, 'message': 'tweet-2'},
  ],
  'username': 'charlie'
}
&gt;&gt;&gt; model_to_dict(t1)
{
  'id': 1,
  'message': 'tweet-1',
  'user': {
    'id': 1,
    'username': 'charlie'
  }
}
&gt;&gt;&gt; model_to_dict(t2, recurse=False)
{'id': 1, 'message': 'tweet-2', 'user': 1}
</pre>
<p>The implementation of <b>model_to_dict</b> is fairly complex, owing to the various usages it attempts to support. If you have a special usage, I strongly advise that you do <b>not</b> attempt to shoe-horn some crazy combination of parameters into this function. Just write a simple function that accomplishes exactly what you're attempting to do.</p><dl> 
<dt><b>dict_to_model(model_class, data[, ignore_unknown=False])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>model_class</b> (<i>Model</i>) -- The model class to construct.</li> <li><b>data</b> (<i>dict</i>) -- A dictionary of data. Foreign keys can be included as nested dictionaries, and back-references as lists of dictionaries.</li> <li><b>ignore_unknown</b> (<i>bool</i>) -- Whether to allow unrecognized (non-field) attributes.</li>
</ul>
<p>Convert a dictionary of data to a model instance, creating related instances where appropriate.</p>
<p>Examples:</p> 
<pre>&gt;&gt;&gt; user_data = {'id': 1, 'username': 'charlie'}
&gt;&gt;&gt; user = dict_to_model(User, user_data)
&gt;&gt;&gt; user
&lt;__main__.User at 0x7fea8fa4d490&gt;
&gt;&gt;&gt; user.username
'charlie'
&gt;&gt;&gt; note_data = {'id': 2, 'text': 'note text', 'user': user_data}
&gt;&gt;&gt; note = dict_to_model(Note, note_data)
&gt;&gt;&gt; note.text
'note text'
&gt;&gt;&gt; note.user.username
'charlie'
&gt;&gt;&gt; user_with_notes = {
...     'id': 1,
...     'username': 'charlie',
...     'notes': [{'id': 1, 'text': 'note-1'}, {'id': 2, 'text': 'note-2'}]}
&gt;&gt;&gt; user = dict_to_model(User, user_with_notes)
&gt;&gt;&gt; user.notes[0].text
'note-1'
&gt;&gt;&gt; user.notes[0].user.username
'charlie'
</pre>
<dl> 
<dt><b>update_model_from_dict(instance, data[, ignore_unknown=False])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>instance</b> (<i>Model</i>) -- The model instance to update.</li> <li><b>data</b> (<i>dict</i>) -- A dictionary of data. Foreign keys can be included as nested dictionaries, and back-references as lists of dictionaries.</li> <li><b>ignore_unknown</b> (<i>bool</i>) -- Whether to allow unrecognized (non-field) attributes.</li>
</ul>
<p>Update a model instance with the given data dictionary.</p><dl> 
<dt><b>resolve_multimodel_query(query[, key='_model_identifier'])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>query</b> -- a compound select query.</li> <li><b>key</b> (<i>str</i>) -- key to use for storing model identifier</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an iteratable cursor that yields the proper model instance for each row selected in the compound select query.</dd>
</dl>
<p>Helper for resolving rows returned in a compound select query to the correct model instance type. For example, if you have a union of two different tables, this helper will resolve each row to the proper model when iterating over the query results.</p><dl> 
<dt><b>class ThreadSafeDatabaseMetadata</b></dt> 
<dd>Model <b>Metadata</b> implementation that provides thread-safe access to the <b>database</b> attribute, allowing applications to swap the database at run-time safely in a multi-threaded application. <p>Usage:</p> </dd>
</dl> 
<pre>from playhouse.shortcuts import ThreadSafeDatabaseMetadata
# Our multi-threaded application will sometimes swap out the primary
# for the read-replica at run-time.
primary = PostgresqlDatabase(...)
read_replica = PostgresqlDatabase(...)
class BaseModel(Model):
    class Meta:
        database = primary
        model_metadata_class = ThreadSafeDatabaseMetadata
</pre>
<h3>Signal support</h3>
<p>Models with hooks for signals (a-la django) are provided in <b>playhouse.signals</b>. To use the signals, you will need all of your project's models to be a subclass of <b>playhouse.signals.Model</b>, which overrides the necessary methods to provide support for the various signals.</p> 
<pre>from playhouse.signals import Model, post_save
class MyModel(Model):
    data = IntegerField()
@post_save(sender=MyModel)
def on_save_handler(model_class, instance, created):
    put_data_in_cache(instance.data)
</pre>
<p><b>Warning:</b></p> <p>For what I hope are obvious reasons, Peewee signals do not work when you use the <b>Model.insert()</b>, <b>Model.update()</b>, or <b>Model.delete()</b> methods. These methods generate queries that execute beyond the scope of the ORM, and the ORM does not know about which model instances might or might not be affected when the query executes.</p><p>Signals work by hooking into the higher-level peewee APIs like <b>Model.save()</b> and <b>Model.delete_instance()</b>, where the affected model instance is known ahead of time.</p>
<p>The following signals are provided:</p> <dl> 
<dt><b><b>pre_save</b></b></dt> 
<dd>Called immediately before an object is saved to the database. Provides an additional keyword argument <b>created</b>, indicating whether the model is being saved for the first time or updated.</dd> 
<dt><b><b>post_save</b></b></dt> 
<dd>Called immediately after an object is saved to the database. Provides an additional keyword argument <b>created</b>, indicating whether the model is being saved for the first time or updated.</dd> 
<dt><b><b>pre_delete</b></b></dt> 
<dd>Called immediately before an object is deleted from the database when <b>Model.delete_instance()</b> is used.</dd> 
<dt><b><b>post_delete</b></b></dt> 
<dd>Called immediately after an object is deleted from the database when <b>Model.delete_instance()</b> is used.</dd> 
<dt><b><b>pre_init</b></b></dt> 
<dd>Called when a model class is first instantiated</dd>
</dl><h3>Connecting handlers</h3>
<p>Whenever a signal is dispatched, it will call any handlers that have been registered. This allows totally separate code to respond to events like model save and delete.</p>
<p>The <b>Signal</b> class provides a <b>connect()</b> method, which takes a callback function and two optional parameters for &quot;sender&quot; and &quot;name&quot;. If specified, the &quot;sender&quot; parameter should be a single model class and allows your callback to only receive signals from that one model class. The &quot;name&quot; parameter is used as a convenient alias in the event you wish to unregister your signal handler.</p>
<p>Example usage:</p> 
<pre>from playhouse.signals import *
def post_save_handler(sender, instance, created):
    print('%s was just saved' % instance)
# our handler will only be called when we save instances of SomeModel
post_save.connect(post_save_handler, sender=SomeModel)
</pre>
<p>All signal handlers accept as their first two arguments <b>sender</b> and <b>instance</b>, where <b>sender</b> is the model class and <b>instance</b> is the actual model being acted upon.</p>
<p>If you'd like, you can also use a decorator to connect signal handlers. This is functionally equivalent to the above example:</p> 
<pre>@post_save(sender=SomeModel)
def post_save_handler(sender, instance, created):
    print('%s was just saved' % instance)
</pre>
<h3>Signal API</h3> <dl> 
<dt><b>class Signal</b></dt> 
<dd>Stores a list of receivers (callbacks) and calls them when the &quot;send&quot; method is invoked.</dd>
</dl> <dl> 
<dt><b>connect(receiver[, name=None[, sender=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>receiver</b> (<i>callable</i>) -- a callable that takes at least two parameters, a &quot;sender&quot;, which is the Model subclass that triggered the signal, and an &quot;instance&quot;, which is the actual model instance.</li> <li><b>name</b> (<i>string</i>) -- a short alias</li> <li><b>sender</b> (<i>Model</i>) -- if specified, only instances of this model class will trigger the receiver callback.</li>
</ul>
<p>Add the receiver to the internal list of receivers, which will be called whenever the signal is sent.</p> 
<pre>from playhouse.signals import post_save
from project.handlers import cache_buster
post_save.connect(cache_buster, name='project.cache_buster')
</pre>

<dl> 
<dt><b>disconnect([receiver=None[, name=None[, sender=None]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>receiver</b> (<i>callable</i>) -- the callback to disconnect</li> <li><b>name</b> (<i>string</i>) -- a short alias</li> <li><b>sender</b> (<i>Model</i>) -- disconnect model-specific handler.</li>
</ul>
<p>Disconnect the given receiver (or the receiver with the given name alias) so that it no longer is called. Either the receiver or the name must be provided.</p> 
<pre>post_save.disconnect(name='project.cache_buster')
</pre>

<dl> 
<dt><b>send(instance, *args, **kwargs)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>instance</b> -- a model instance</dd>
</dl>
<p>Iterates over the receivers and will call them in the order in which they were connected. If the receiver specified a sender, it will only be called if the instance is an instance of the sender.</p>
<h3>pwiz, a model generator</h3>
<p><b>pwiz</b> is a little script that ships with peewee and is capable of introspecting an existing database and generating model code suitable for interacting with the underlying data. If you have a database already, pwiz can give you a nice boost by generating skeleton code with correct column affinities and foreign keys.</p>
<p>If you install peewee using <b>setup.py install</b>, pwiz will be installed as a &quot;script&quot; and you can just run:</p> 
<pre>python -m pwiz -e postgresql -u postgres my_postgres_db
</pre>
<p>This will print a bunch of models to standard output. So you can do this:</p> 
<pre>python -m pwiz -e postgresql my_postgres_db &gt; mymodels.py
python # &lt;-- fire up an interactive shell
</pre>

<pre>&gt;&gt;&gt; from mymodels import Blog, Entry, Tag, Whatever
&gt;&gt;&gt; print([blog.name for blog in Blog.select()])
</pre>
<h3>Command-line options</h3>
<p>pwiz accepts the following command-line options:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td style="border-right-style: solid;">Meaning</td> <td>Example</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-h</td> <td style="border-right-style: solid;">show help</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-e</td> <td style="border-right-style: solid;">database backend</td> <td>-e mysql</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-H</td> <td style="border-right-style: solid;">host to connect to</td> <td>-H remote.db.server</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-p</td> <td style="border-right-style: solid;">port to connect on</td> <td>-p 9001</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-u</td> <td style="border-right-style: solid;">database user</td> <td>-u postgres</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-P</td> <td style="border-right-style: solid;">database password</td> <td>-P (will be prompted for password)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-s</td> <td style="border-right-style: solid;">schema</td> <td>-s public</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-t</td> <td style="border-right-style: solid;">tables to generate</td> <td>-t tweet,users,relationships</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-v</td> <td style="border-right-style: solid;">generate models for VIEWs</td> <td>(no argument)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">-i</td> <td style="border-right-style: solid;">add info metadata to generated file</td> <td>(no argument)</td> </tr> <tr> <td style="border-right-style: solid;">-o</td> <td style="border-right-style: solid;">table column order is preserved</td> <td>(no argument)</td> </tr>
</table>
<p>The following are valid parameters for the <b>engine</b> (<b>-e</b>):</p> <ul> <li>sqlite</li> <li>mysql</li> <li>postgresql</li>
</ul><p><b>Warning:</b></p> <p>If a password is required to access your database, you will be prompted to enter it using a secure prompt.</p><p><b>The password will be included in the output</b>. Specifically, at the top of the file a <b>Database</b> will be defined along with any required parameters -- including the password.</p>
<h3>pwiz examples</h3>
<p>Examples of introspecting various databases:</p> 
<pre># Introspect a Sqlite database.
python -m pwiz -e sqlite path/to/sqlite_database.db
# Introspect a MySQL database, logging in as root. You will be prompted
# for a password (&quot;-P&quot;).
python -m pwiz -e mysql -u root -P mysql_db_name
# Introspect a Postgresql database on a remote server.
python -m pwiz -e postgres -u postgres -H 10.1.0.3 pg_db_name
</pre>
<p>Full example:</p> 
<pre>$ sqlite3 example.db &lt;&lt; EOM
CREATE TABLE &quot;user&quot; (&quot;id&quot; INTEGER NOT NULL PRIMARY KEY, &quot;username&quot; TEXT NOT NULL);
CREATE TABLE &quot;tweet&quot; (
    &quot;id&quot; INTEGER NOT NULL PRIMARY KEY,
    &quot;content&quot; TEXT NOT NULL,
    &quot;timestamp&quot; DATETIME NOT NULL,
    &quot;user_id&quot; INTEGER NOT NULL,
    FOREIGN KEY (&quot;user_id&quot;) REFERENCES &quot;user&quot; (&quot;id&quot;));
CREATE UNIQUE INDEX &quot;user_username&quot; ON &quot;user&quot; (&quot;username&quot;);
EOM
$ python -m pwiz -e sqlite example.db
</pre>
<p>Produces the following output:</p> 
<pre>from peewee import *
database = SqliteDatabase('example.db', **{})
class UnknownField(object):
    def __init__(self, *_, **__): pass
class BaseModel(Model):
    class Meta:
        database = database
class User(BaseModel):
    username = TextField(unique=True)
    class Meta:
        table_name = 'user'
class Tweet(BaseModel):
    content = TextField()
    timestamp = DateTimeField()
    user = ForeignKeyField(column_name='user_id', field='id', model=User)
    class Meta:
        table_name = 'tweet'
</pre>
<p>Observations:</p> <ul> <li>The foreign-key <b>Tweet.user_id</b> is detected and mapped correctly.</li> <li>The <b>User.username</b> UNIQUE constraint is detected.</li> <li>Each model explicitly declares its table name, even in cases where it is not necessary (as Peewee would automatically translate the class name into the appropriate table name).</li> <li>All the parameters of the <b>ForeignKeyField</b> are explicitly declared, even though they follow the conventions Peewee uses by default.</li>
</ul><p><b>Note:</b></p> <p>The <b>UnknownField</b> is a placeholder that is used in the event your schema contains a column declaration that Peewee doesn't know how to map to a field class.</p><h3>Schema Migrations</h3>
<p>Peewee now supports schema migrations, with well-tested support for Postgresql, SQLite and MySQL. Unlike other schema migration tools, peewee's migrations do not handle introspection and database &quot;versioning&quot;. Rather, peewee provides a number of helper functions for generating and running schema-altering statements. This engine provides the basis on which a more sophisticated tool could some day be built.</p>
<p>Migrations can be written as simple python scripts and executed from the command-line. Since the migrations only depend on your applications <b>Database</b> object, it should be easy to manage changing your model definitions and maintaining a set of migration scripts without introducing dependencies.</p> <h3>Example usage</h3>
<p>Begin by importing the helpers from the <i>migrate</i> module:</p> 
<pre>from playhouse.migrate import *
</pre>
<p>Instantiate a <b>migrator</b>. The <b>SchemaMigrator</b> class is responsible for generating schema altering operations, which can then be run sequentially by the <b>migrate()</b> helper.</p> 
<pre># Postgres example:
my_db = PostgresqlDatabase(...)
migrator = PostgresqlMigrator(my_db)
# SQLite example:
my_db = SqliteDatabase('my_database.db')
migrator = SqliteMigrator(my_db)
</pre>
<p>Use <b>migrate()</b> to execute one or more operations:</p> 
<pre>title_field = CharField(default='')
status_field = IntegerField(null=True)
migrate(
    migrator.add_column('some_table', 'title', title_field),
    migrator.add_column('some_table', 'status', status_field),
    migrator.drop_column('some_table', 'old_column'),
)
</pre>
<p><b>Warning:</b></p> <p>Migrations are not run inside a transaction. If you wish the migration to run in a transaction you will need to wrap the call to <i>migrate</i> in a <b>atomic()</b> context-manager, e.g.</p> 
<pre>with my_db.atomic():
    migrate(...)
</pre>
<h3>Supported Operations</h3>
<p>Add new field(s) to an existing model:</p> 
<pre># Create your field instances. For non-null fields you must specify a
# default value.
pubdate_field = DateTimeField(null=True)
comment_field = TextField(default='')
# Run the migration, specifying the database table, field name and field.
migrate(
    migrator.add_column('comment_tbl', 'pub_date', pubdate_field),
    migrator.add_column('comment_tbl', 'comment', comment_field),
)
</pre>
<p><b>Note:</b></p> <p>Peewee follows the Django convention of, by default, appending <b>_id</b> to the column name for a given <b>ForeignKeyField</b>. When adding a foreign-key, you will want to ensure you give it the proper column name. For example, if I want to add a <b>user</b> foreign-key to a <b>Tweet</b> model:</p> 
<pre># Our desired model will look like this:
class Tweet(BaseModel):
    user = ForeignKeyField(User)  # I want to add this field.
    # ... other fields ...
# Migration code:
user = ForeignKeyField(User, field=User.id, null=True)
migrate(
    # Note that the column name given is &quot;user_id&quot;.
    migrator.add_column(Tweet._meta.table_name, 'user_id', user),
)
</pre>
<p>Renaming a field:</p> 
<pre># Specify the table, original name of the column, and its new name.
migrate(
    migrator.rename_column('story', 'pub_date', 'publish_date'),
    migrator.rename_column('story', 'mod_date', 'modified_date'),
)
</pre>
<p>Dropping a field:</p> 
<pre>migrate(
    migrator.drop_column('story', 'some_old_field'),
)
</pre>
<p>Making a field nullable or not nullable:</p> 
<pre># Note that when making a field not null that field must not have any
# NULL values present.
migrate(
    # Make `pub_date` allow NULL values.
    migrator.drop_not_null('story', 'pub_date'),
    # Prevent `modified_date` from containing NULL values.
    migrator.add_not_null('story', 'modified_date'),
)
</pre>
<p>Altering a field's data-type:</p> 
<pre># Change a VARCHAR(50) field to a TEXT field.
migrate(
    migrator.alter_column_type('person', 'email', TextField())
)
</pre>
<p>Renaming a table:</p> 
<pre>migrate(
    migrator.rename_table('story', 'stories_tbl'),
)
</pre>
<p>Adding an index:</p> 
<pre># Specify the table, column names, and whether the index should be
# UNIQUE or not.
migrate(
    # Create an index on the `pub_date` column.
    migrator.add_index('story', ('pub_date',), False),
    # Create a multi-column index on the `pub_date` and `status` fields.
    migrator.add_index('story', ('pub_date', 'status'), False),
    # Create a unique index on the category and title fields.
    migrator.add_index('story', ('category_id', 'title'), True),
)
</pre>
<p>Dropping an index:</p> 
<pre># Specify the index name.
migrate(migrator.drop_index('story', 'story_pub_date_status'))
</pre>
<p>Adding or dropping table constraints:</p> 
<pre># Add a CHECK() constraint to enforce the price cannot be negative.
migrate(migrator.add_constraint(
    'products',
    'price_check',
    Check('price &gt;= 0')))
# Remove the price check constraint.
migrate(migrator.drop_constraint('products', 'price_check'))
# Add a UNIQUE constraint on the first and last names.
migrate(migrator.add_unique('person', 'first_name', 'last_name'))
</pre>
<p>Adding or dropping a database-level default value for a column:</p> 
<pre># Add a default value for a status column.
migrate(migrator.add_column_default(
    'entries',
    'status',
    'draft'))
# Remove the default.
migrate(migrator.drop_column_default('entries', 'status'))
# Use a function for the default value (does not work with Sqlite):
migrate(migrator.add_column_default(
    'entries',
    'timestamp',
    fn.now()))
# Or alternatively (works with Sqlite):
migrate(migrator.add_column_default(
    'entries',
    'timestamp',
    'now()'))
</pre>
<p><b>Note:</b></p> <p>Postgres users may need to set the search-path when using a non-standard schema. This can be done as follows:</p> 
<pre>new_field = TextField(default='', null=False)
migrator = PostgresqlMigrator(db)
migrate(migrator.set_search_path('my_schema_name'),
        migrator.add_column('table', 'field_name', new_field))
</pre>
<h3>Migrations API</h3> <dl> 
<dt><b>migrate(*operations)</b></dt> 
<dd>Execute one or more schema altering operations. <p>Usage:</p> </dd>
</dl> 
<pre>migrate(
    migrator.add_column('some_table', 'new_column', CharField(default='')),
    migrator.create_index('some_table', ('new_column',)),
)
</pre>
<dl> 
<dt><b>class SchemaMigrator(database)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>database</b> -- a <b>Database</b> instance.</dd>
</dl>
<p>The <b>SchemaMigrator</b> is responsible for generating schema-altering statements.</p> <dl> 
<dt><b>add_column(table, column_name, field)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Name of the table to add column to.</li> <li><b>column_name</b> (<i>str</i>) -- Name of the new column.</li> <li><b>field</b> (<i>Field</i>) -- A <b>Field</b> instance.</li>
</ul>
<p>Add a new column to the provided table. The <b>field</b> provided will be used to generate the appropriate column definition.</p>
<p><b>Note:</b></p> <p>If the field is not nullable it must specify a default value.</p><p><b>Note:</b></p> <p>For non-null fields, the field will initially be added as a null field, then an <b>UPDATE</b> statement will be executed to populate the column with the default value. Finally, the column will be marked as not null.</p>
<dl> 
<dt><b>drop_column(table, column_name[, cascade=True])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Name of the table to drop column from.</li> <li><b>column_name</b> (<i>str</i>) -- Name of the column to drop.</li> <li><b>cascade</b> (<i>bool</i>) -- Whether the column should be dropped with <i>CASCADE</i>.</li>
</ul>

<dl> 
<dt><b>rename_column(table, old_name, new_name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Name of the table containing column to rename.</li> <li><b>old_name</b> (<i>str</i>) -- Current name of the column.</li> <li><b>new_name</b> (<i>str</i>) -- New name for the column.</li>
</ul>

<dl> 
<dt><b>add_not_null(table, column)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Name of table containing column.</li> <li><b>column</b> (<i>str</i>) -- Name of the column to make not nullable.</li>
</ul>

<dl> 
<dt><b>drop_not_null(table, column)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Name of table containing column.</li> <li><b>column</b> (<i>str</i>) -- Name of the column to make nullable.</li>
</ul>

<dl> 
<dt><b>add_column_default(table, column, default)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Name of table containing column.</li> <li><b>column</b> (<i>str</i>) -- Name of the column to add default to.</li> <li><b>default</b> -- New default value for column. See notes below.</li>
</ul>
<p>Peewee attempts to properly quote the default if it appears to be a string literal. Otherwise the default will be treated literally. Postgres and MySQL support specifying the default as a peewee expression, e.g. <b>fn.NOW()</b>, but Sqlite users will need to use <b>default='now()'</b> instead.</p>

<dl> 
<dt><b>drop_column_default(table, column)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Name of table containing column.</li> <li><b>column</b> (<i>str</i>) -- Name of the column to remove default from.</li>
</ul>

<dl> 
<dt><b>alter_column_type(table, column, field[, cast=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Name of the table.</li> <li><b>column_name</b> (<i>str</i>) -- Name of the column to modify.</li> <li><b>field</b> (<i>Field</i>) -- <b>Field</b> instance representing new data type.</li> <li><b>cast</b> -- (postgres-only) specify a cast expression if the data-types are incompatible, e.g. <b>column_name::int</b>. Can be provided as either a string or a <b>Cast</b> instance.</li>
</ul>
<p>Alter the data-type of a column. This method should be used with care, as using incompatible types may not be well-supported by your database.</p>

<dl> 
<dt><b>rename_table(old_name, new_name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>old_name</b> (<i>str</i>) -- Current name of the table.</li> <li><b>new_name</b> (<i>str</i>) -- New name for the table.</li>
</ul>

<dl> 
<dt><b>add_index(table, columns[, unique=False[, using=None]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Name of table on which to create the index.</li> <li><b>columns</b> (<i>list</i>) -- List of columns which should be indexed.</li> <li><b>unique</b> (<i>bool</i>) -- Whether the new index should specify a unique constraint.</li> <li><b>using</b> (<i>str</i>) -- Index type (where supported), e.g. GiST or GIN.</li>
</ul>

<dl> 
<dt><b>drop_index(table, index_name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Name of the table containing the index to be dropped.</li> <li><b>index_name</b> (<i>str</i>) -- Name of the index to be dropped.</li>
</ul>

<dl> 
<dt><b>add_constraint(table, name, constraint)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Table to add constraint to.</li> <li><b>name</b> (<i>str</i>) -- Name used to identify the constraint.</li> <li><b>constraint</b> -- either a <b>Check()</b> constraint or for adding an arbitrary constraint use <b>SQL</b>.</li>
</ul>

<dl> 
<dt><b>drop_constraint(table, name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Table to drop constraint from.</li> <li><b>name</b> (<i>str</i>) -- Name of constraint to drop.</li>
</ul>

<dl> 
<dt><b>add_unique(table, *column_names)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>table</b> (<i>str</i>) -- Table to add constraint to.</li> <li><b>column_names</b> (<i>str</i>) -- One or more columns for UNIQUE constraint.</li>
</ul>
<dl> 
<dt><b>class PostgresqlMigrator(database)</b></dt> 
<dd>Generate migrations for Postgresql databases.</dd>
</dl> <dl> 
<dt><b>set_search_path(schema_name)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>schema_name</b> (<i>str</i>) -- Schema to use.</dd>
</dl>
<p>Set the search path (schema) for the subsequent operations.</p>
<dl> 
<dt><b>class SqliteMigrator(database)</b></dt> 
<dd>Generate migrations for SQLite databases. <p>SQLite has limited support for <b>ALTER TABLE</b> queries, so the following operations are currently not supported for SQLite:</p> </dd>
</dl> <ul> <li><b>add_constraint</b></li> <li><b>drop_constraint</b></li> <li><b>add_unique</b></li>
</ul>
<dl> 
<dt><b>class MySQLMigrator(database)</b></dt> 
<dd>Generate migrations for MySQL databases.</dd>
</dl><h3>Reflection</h3>
<p>The reflection module contains helpers for introspecting existing databases. This module is used internally by several other modules in the playhouse, including DataSet and pwiz, a model generator.</p> <dl> 
<dt><b>generate_models(database[, schema=None[, **options]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> (<i>Database</i>) -- database instance to introspect.</li> <li><b>schema</b> (<i>str</i>) -- optional schema to introspect.</li> <li><b>options</b> -- arbitrary options, see <b>Introspector.generate_models()</b> for details.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a <b>dict</b> mapping table names to model classes.</dd>
</dl>
<p>Generate models for the tables in the given database. For an example of how to use this function, see the section Using Peewee Interactively.</p>
<p>Example:</p> 
<pre>&gt;&gt;&gt; from peewee import *
&gt;&gt;&gt; from playhouse.reflection import generate_models
&gt;&gt;&gt; db = PostgresqlDatabase('my_app')
&gt;&gt;&gt; models = generate_models(db)
&gt;&gt;&gt; list(models.keys())
['account', 'customer', 'order', 'orderitem', 'product']
&gt;&gt;&gt; globals().update(models)  # Inject models into namespace.
&gt;&gt;&gt; for cust in customer.select():  # Query using generated model.
...     print(cust.name)
...
Huey Kitty
Mickey Dog
</pre>
<dl> 
<dt><b>print_model(model)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>model</b> (<i>Model</i>) -- model class to print</dd> 
<dt><b>Returns</b></dt> 
<dd>no return value</dd>
</dl>
<p>Print a user-friendly description of a model class, useful for debugging or interactive use. Currently this prints the table name, and all fields along with their data-types. The Using Peewee Interactively section contains an example.</p>
<p>Example output:</p> 
<pre>&gt;&gt;&gt; from playhouse.reflection import print_model
&gt;&gt;&gt; print_model(User)
user
  id AUTO PK
  email TEXT
  name TEXT
  dob DATE
index(es)
  email UNIQUE
&gt;&gt;&gt; print_model(Tweet)
tweet
  id AUTO PK
  user INT FK: User.id
  title TEXT
  content TEXT
  timestamp DATETIME
  is_published BOOL
index(es)
  user_id
  is_published, timestamp
</pre>
<dl> 
<dt><b>print_table_sql(model)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>model</b> (<i>Model</i>) -- model to print</dd> 
<dt><b>Returns</b></dt> 
<dd>no return value</dd>
</dl>
<p>Prints the SQL <b>CREATE TABLE</b> for the given model class, which may be useful for debugging or interactive use. See the Using Peewee Interactively section for example usage. Note that indexes and constraints are not included in the output of this function.</p>
<p>Example output:</p> 
<pre>&gt;&gt;&gt; from playhouse.reflection import print_table_sql
&gt;&gt;&gt; print_table_sql(User)
CREATE TABLE IF NOT EXISTS &quot;user&quot; (
  &quot;id&quot; INTEGER NOT NULL PRIMARY KEY,
  &quot;email&quot; TEXT NOT NULL,
  &quot;name&quot; TEXT NOT NULL,
  &quot;dob&quot; DATE NOT NULL
)
&gt;&gt;&gt; print_table_sql(Tweet)
CREATE TABLE IF NOT EXISTS &quot;tweet&quot; (
  &quot;id&quot; INTEGER NOT NULL PRIMARY KEY,
  &quot;user_id&quot; INTEGER NOT NULL,
  &quot;title&quot; TEXT NOT NULL,
  &quot;content&quot; TEXT NOT NULL,
  &quot;timestamp&quot; DATETIME NOT NULL,
  &quot;is_published&quot; INTEGER NOT NULL,
  FOREIGN KEY (&quot;user_id&quot;) REFERENCES &quot;user&quot; (&quot;id&quot;)
)
</pre>
<dl> 
<dt><b>class Introspector(metadata[, schema=None])</b></dt> 
<dd>Metadata can be extracted from a database by instantiating an <b>Introspector</b>. Rather than instantiating this class directly, it is recommended to use the factory method <b>from_database()</b>.</dd>
</dl> <dl> 
<dt><b>classmethod from_database(database[, schema=None])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> -- a <b>Database</b> instance.</li> <li><b>schema</b> (<i>str</i>) -- an optional schema (supported by some databases).</li>
</ul>
<p>Creates an <b>Introspector</b> instance suitable for use with the given database.</p>
<p>Usage:</p> 
<pre>db = SqliteDatabase('my_app.db')
introspector = Introspector.from_database(db)
models = introspector.generate_models()
# User and Tweet (assumed to exist in the database) are
# peewee Model classes generated from the database schema.
User = models['user']
Tweet = models['tweet']
</pre>

<dl> 
<dt><b>generate_models([skip_invalid=False[, table_names=None[, literal_column_names=False[, bare_fields=False[, include_views=False]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>skip_invalid</b> (<i>bool</i>) -- Skip tables whose names are invalid python identifiers.</li> <li><b>table_names</b> (<i>list</i>) -- List of table names to generate. If unspecified, models are generated for all tables.</li> <li><b>literal_column_names</b> (<i>bool</i>) -- Use column-names as-is. By default, column names are &quot;python-ized&quot;, i.e. mixed-case becomes lower-case.</li> <li><b>bare_fields</b> -- <b>SQLite-only</b>. Do not specify data-types for introspected columns.</li> <li><b>include_views</b> -- generate models for VIEWs as well.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A dictionary mapping table-names to model classes.</dd>
</dl>
<p>Introspect the database, reading in the tables, columns, and foreign key constraints, then generate a dictionary mapping each database table to a dynamically-generated <b>Model</b> class.</p>
<h3>Database URL</h3>
<p>This module contains a helper function to generate a database connection from a URL connection string.</p> <dl> 
<dt><b>connect(url[, unquote_password=False[, unquote_user=False[, **connect_params]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>url</b> -- the URL for the database, see examples below.</li> <li><b>unquote_password</b> (<i>bool</i>) -- unquote special characters in the password.</li> <li><b>unquote_user</b> (<i>bool</i>) -- unquote special characters in the user.</li> <li><b>connect_params</b> -- additional parameters to pass to the Database.</li>
</ul>
<p>Create a <b>Database</b> instance from the given connection URL.</p>
<p>Examples:</p> <ul> <li><i>sqlite:///my_database.db</i> will create a <b>SqliteDatabase</b> instance for the file <b>my_database.db</b> in the current directory.</li> <li><i>sqlite:///:memory:</i> will create an in-memory <b>SqliteDatabase</b> instance.</li> <li><i>postgresql://postgres:my_password@localhost:5432/my_database</i> will create a <b>PostgresqlDatabase</b> instance. A username and password are provided, as well as the host and port to connect to.</li> <li><i>mysql://user:passwd@ip:port/my_db</i> will create a <b>MySQLDatabase</b> instance for the local MySQL database <i>my_db</i>.</li> <li><i>mysql+pool://user:passwd@ip:port/my_db?max_connections=20&amp;stale_timeout=300</i> will create a <b>PooledMySQLDatabase</b> instance for the local MySQL database <i>my_db</i> with max_connections set to 20 and a stale_timeout setting of 300 seconds.</li>
</ul>
<p>Supported schemes:</p> <ul> <li><b>apsw</b>: <b>APSWDatabase</b></li> <li><b>cockroachdb</b>: <b>CockroachDatabase</b></li> <li><b>cockroachdb+pool</b>: <b>PooledCockroachDatabase</b></li> <li><b>mysql</b>: <b>MySQLDatabase</b></li> <li><b>mysql+pool</b>: <b>PooledMySQLDatabase</b></li> <li><b>postgres</b>: <b>PostgresqlDatabase</b></li> <li><b>postgres+pool</b>: <b>PooledPostgresqlDatabase</b></li> <li><b>postgresext</b>: <b>PostgresqlExtDatabase</b></li> <li><b>postgresext+pool</b>: <b>PooledPostgresqlExtDatabase</b></li> <li><b>psycopg3</b>: <b>Psycopg3Database</b></li> <li><b>psycopg3+pool</b>: <b>PooledPsycopg3Database</b></li> <li><b>sqlite</b>: <b>SqliteDatabase</b></li> <li><b>sqliteext</b>: <b>SqliteExtDatabase</b></li> <li><b>sqlite+pool</b>: <b>PooledSqliteDatabase</b></li> <li><b>sqliteext+pool</b>: <b>PooledSqliteExtDatabase</b></li>
</ul>
<p>Usage:</p> 
<pre>import os
from playhouse.db_url import connect
# Connect to the database URL defined in the environment, falling
# back to a local Sqlite database if no database URL is specified.
db = connect(os.environ.get('DATABASE') or 'sqlite:///default.db')
</pre>
<dl> 
<dt><b>parse(url[, unquote_password=False[, unquote_user=False]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>url</b> -- the URL for the database, see <b>connect()</b> above for examples.</li> <li><b>unquote_password</b> (<i>bool</i>) -- unquote special characters in the password.</li> <li><b>unquote_user</b> (<i>bool</i>) -- unquote special characters in the user.</li>
</ul>
<p>Parse the information in the given URL into a dictionary containing <b>database</b>, <b>host</b>, <b>port</b>, <b>user</b> and/or <b>password</b>. Additional connection arguments can be passed in the URL query string.</p>
<p>If you are using a custom database class, you can use the <b>parse()</b> function to extract information from a URL which can then be passed in to your database object.</p><dl> 
<dt><b>register_database(db_class, *names)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>db_class</b> -- A subclass of <b>Database</b>.</li> <li><b>names</b> -- A list of names to use as the scheme in the URL, e.g. 'sqlite' or 'firebird'</li>
</ul>
<p>Register additional database class under the specified names. This function can be used to extend the <b>connect()</b> function to support additional schemes. Suppose you have a custom database class for <b>Firebird</b> named <b>FirebirdDatabase</b>.</p> 
<pre>from playhouse.db_url import connect, register_database
register_database(FirebirdDatabase, 'firebird')
db = connect('firebird://my-firebird-db')
</pre>
<h3>Connection pool</h3>
<p>The <b>pool</b> module contains a number of <b>Database</b> classes that provide connection pooling for PostgreSQL, MySQL and SQLite databases. The pool works by overriding the methods on the <b>Database</b> class that open and close connections to the backend. The pool can specify a timeout after which connections are recycled, as well as an upper bound on the number of open connections.</p>
<p>In a multi-threaded application, up to <i>max_connections</i> will be opened. Each thread (or, if using gevent, greenlet) will have its own connection.</p>
<p>In a single-threaded application, only one connection will be created. It will be continually recycled until either it exceeds the stale timeout or is closed explicitly (using <i>.manual_close()</i>).</p>
<p><b>By default, all your application needs to do is ensure that connections are</b> <b>closed when you are finished with them, and they will be returned to the</b> <b>pool</b>. For web applications, this typically means that at the beginning of a request, you will open a connection, and when you return a response, you will close the connection.</p>
<p>Simple Postgres pool example code:</p> 
<pre># Use the special postgresql extensions.
from playhouse.pool import PooledPostgresqlExtDatabase
db = PooledPostgresqlExtDatabase(
    'my_app',
    max_connections=32,
    stale_timeout=300,  # 5 minutes.
    user='postgres')
class BaseModel(Model):
    class Meta:
        database = db
</pre>
<p>That's it! If you would like finer-grained control over the pool of connections, check out the Connection Management section.</p> <h3>Pool APIs</h3> <dl> 
<dt><b>class PooledDatabase(database[, max_connections=20[, stale_timeout=None[, timeout=None[, **kwargs]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>database</b> (<i>str</i>) -- The name of the database or database file.</li> <li><b>max_connections</b> (<i>int</i>) -- Maximum number of connections. Provide <b>None</b> for unlimited.</li> <li><b>stale_timeout</b> (<i>int</i>) -- Number of seconds to allow connections to be used.</li> <li><b>timeout</b> (<i>int</i>) -- Number of seconds to block when pool is full. By default peewee does not block when the pool is full but simply throws an exception. To block indefinitely set this value to <b>0</b>.</li> <li><b>kwargs</b> -- Arbitrary keyword arguments passed to database class.</li>
</ul>
<p>Mixin class intended to be used with a subclass of <b>Database</b>.</p>
<p><b>Note:</b></p> <p>Connections will not be closed exactly when they exceed their <i>stale_timeout</i>. Instead, stale connections are only closed when a new connection is requested.</p><p><b>Note:</b></p> <p>If the number of open connections exceeds <i>max_connections</i>, a <i>ValueError</i> will be raised.</p>
<dl> 
<dt><b>manual_close()</b></dt> 
<dd>Close the currently-open connection without returning it to the pool.</dd>
</dl>

<dl> 
<dt><b>close_idle()</b></dt> 
<dd>Close all idle connections. This does not include any connections that are currently in-use -- only those that were previously created but have since been returned back to the pool.</dd>
</dl>

<dl> 
<dt><b>close_stale([age=600])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>age</b> (<i>int</i>) -- Age at which a connection should be considered stale.</dd> 
<dt><b>Returns</b></dt> 
<dd>Number of connections closed.</dd>
</dl>
<p>Close connections which are in-use but exceed the given age. <b>Use</b> <b>caution when calling this method!</b></p>

<dl> 
<dt><b>close_all()</b></dt> 
<dd>Close all connections. This includes any connections that may be in use at the time. <b>Use caution when calling this method!</b></dd>
</dl>
<dl> 
<dt><b>class PooledPostgresqlDatabase</b></dt> 
<dd>Subclass of <b>PostgresqlDatabase</b> that mixes in the <b>PooledDatabase</b> helper.</dd>
</dl><dl> 
<dt><b>class PooledPostgresqlExtDatabase</b></dt> 
<dd>Subclass of <b>PostgresqlExtDatabase</b> that mixes in the <b>PooledDatabase</b> helper. The <b>PostgresqlExtDatabase</b> is a part of the Postgresql Extensions module and provides support for many Postgres-specific features.</dd>
</dl><dl> 
<dt><b>class PooledMySQLDatabase</b></dt> 
<dd>Subclass of <b>MySQLDatabase</b> that mixes in the <b>PooledDatabase</b> helper.</dd>
</dl><dl> 
<dt><b>class PooledSqliteDatabase</b></dt> 
<dd>Persistent connections for SQLite apps.</dd>
</dl><dl> 
<dt><b>class PooledSqliteExtDatabase</b></dt> 
<dd>Persistent connections for SQLite apps, using the SQLite Extensions advanced database driver <b>SqliteExtDatabase</b>.</dd>
</dl><h3>Test Utils</h3>
<p>Contains utilities helpful when testing peewee projects.</p> <dl> 
<dt><b>class count_queries([only_select=False])</b></dt> 
<dd>Context manager that will count the number of queries executed within the context.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>only_select</b> (<i>bool</i>) -- Only count <i>SELECT</i> queries.</dd>
</dl>
 
<pre>with count_queries() as counter:
    huey = User.get(User.username == 'huey')
    huey_tweets = [tweet.message for tweet in huey.tweets]
assert counter.count == 2
</pre>

<dl> 
<dt><b>count</b></dt> 
<dd>The number of queries executed.</dd>
</dl>

<dl> 
<dt><b>get_queries()</b></dt> 
<dd>Return a list of 2-tuples consisting of the SQL query and a list of parameters.</dd>
</dl>
<dl> 
<dt><b>assert_query_count(expected[, only_select=False])</b></dt> 
<dd>Function or method decorator that will raise an <b>AssertionError</b> if the number of queries executed in the decorated function does not equal the expected number.</dd>
</dl> 
<pre>class TestMyApp(unittest.TestCase):
    @assert_query_count(1)
    def test_get_popular_blogs(self):
        popular_blogs = Blog.get_popular()
        self.assertEqual(
            [blog.title for blog in popular_blogs],
            [&quot;Peewee's Playhouse!&quot;, &quot;All About Huey&quot;, &quot;Mickey's Adventures&quot;])
</pre>
<p>This function can also be used as a context manager:</p> 
<pre>class TestMyApp(unittest.TestCase):
    def test_expensive_operation(self):
        with assert_query_count(1):
            perform_expensive_operation()
</pre>
<h3>Flask Utils</h3>
<p>The <b>playhouse.flask_utils</b> module contains several helpers for integrating peewee with the Flask &lt;http://flask.pocoo.org/&gt; web framework.</p> <h3>Database Wrapper</h3>
<p>The <b>FlaskDB</b> class is a wrapper for configuring and referencing a Peewee database from within a Flask application. Don't let its name fool you: it is <b>not the same thing as a peewee database</b>. <b>FlaskDB</b> is designed to remove the following boilerplate from your flask app:</p> <ul> <li>Dynamically create a Peewee database instance based on app config data.</li> <li>Create a base class from which all your application's models will descend.</li> <li>Register hooks at the start and end of a request to handle opening and closing a database connection.</li>
</ul><p>Basic usage:</p> 
<pre>import datetime
from flask import Flask
from peewee import *
from playhouse.flask_utils import FlaskDB
DATABASE = 'postgresql://postgres:password@localhost:5432/my_database'
# If we want to exclude particular views from the automatic connection
# management, we list them this way:
FLASKDB_EXCLUDED_ROUTES = ('logout',)
app = Flask(__name__)
app.config.from_object(__name__)
db_wrapper = FlaskDB(app)
class User(db_wrapper.Model):
    username = CharField(unique=True)
class Tweet(db_wrapper.Model):
    user = ForeignKeyField(User, backref='tweets')
    content = TextField()
    timestamp = DateTimeField(default=datetime.datetime.now)
</pre>
<p>The above code example will create and instantiate a peewee <b>PostgresqlDatabase</b> specified by the given database URL. Request hooks will be configured to establish a connection when a request is received, and automatically close the connection when the response is sent. Lastly, the <b>FlaskDB</b> class exposes a <b>FlaskDB.Model</b> property which can be used as a base for your application's models.</p>
<p>Here is how you can access the wrapped Peewee database instance that is configured for you by the <b>FlaskDB</b> wrapper:</p> 
<pre># Obtain a reference to the Peewee database instance.
peewee_db = db_wrapper.database
@app.route('/transfer-funds/', methods=['POST'])
def transfer_funds():
    with peewee_db.atomic():
        # ...
    return jsonify({'transfer-id': xid})
</pre>
<p><b>Note:</b></p> <p>The actual peewee database can be accessed using the <b>FlaskDB.database</b> attribute.</p><p>Here is another way to configure a Peewee database using <b>FlaskDB</b>:</p> 
<pre>app = Flask(__name__)
db_wrapper = FlaskDB(app, 'sqlite:///my_app.db')
</pre>
<p>While the above examples show using a database URL, for more advanced usages you can specify a dictionary of configuration options, or simply pass in a peewee <b>Database</b> instance:</p> 
<pre>DATABASE = {
    'name': 'my_app_db',
    'engine': 'playhouse.pool.PooledPostgresqlDatabase',
    'user': 'postgres',
    'max_connections': 32,
    'stale_timeout': 600,
}
app = Flask(__name__)
app.config.from_object(__name__)
wrapper = FlaskDB(app)
pooled_postgres_db = wrapper.database
</pre>
<p>Using a peewee <b>Database</b> object:</p> 
<pre>peewee_db = PostgresqlExtDatabase('my_app')
app = Flask(__name__)
db_wrapper = FlaskDB(app, peewee_db)
</pre>
<h3>Database with Application Factory</h3>
<p>If you prefer to use the application factory pattern &lt;https://flask.palletsprojects.com/en/1.1.x/patterns/appfactories/&gt;, the <b>FlaskDB</b> class implements an <b>init_app()</b> method.</p>
<p>Using as a factory:</p> 
<pre>db_wrapper = FlaskDB()
# Even though the database is not yet initialized, you can still use the
# `Model` property to create model classes.
class User(db_wrapper.Model):
    username = CharField(unique=True)
def create_app():
    app = Flask(__name__)
    app.config['DATABASE'] = 'sqlite:////home/code/apps/my-database.db'
    db_wrapper.init_app(app)
    return app
</pre>
<h3>Query utilities</h3>
<p>The <b>flask_utils</b> module provides several helpers for managing queries in your web app. Some common patterns include:</p> <dl> 
<dt><b>get_object_or_404(query_or_model, *query)</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>query_or_model</b> -- Either a <b>Model</b> class or a pre-filtered <b>SelectQuery</b>.</li> <li><b>query</b> -- An arbitrarily complex peewee expression.</li>
</ul>
<p>Retrieve the object matching the given query, or return a 404 not found response. A common use-case might be a detail page for a weblog. You want to either retrieve the post matching the given URL, or return a 404.</p>
<p>Example:</p> 
<pre>@app.route('/blog/&lt;slug&gt;/')
def post_detail(slug):
    public_posts = Post.select().where(Post.published == True)
    post = get_object_or_404(public_posts, (Post.slug == slug))
    return render_template('post_detail.html', post=post)
</pre>
<dl> 
<dt><b>object_list(template_name, query[, context_variable='object_list'[, paginate_by=20[, page_var='page'[, check_bounds=True[, **kwargs]]]]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>template_name</b> -- The name of the template to render.</li> <li><b>query</b> -- A <b>SelectQuery</b> instance to paginate.</li> <li><b>context_variable</b> -- The context variable name to use for the paginated object list.</li> <li><b>paginate_by</b> -- Number of objects per-page.</li> <li><b>page_var</b> -- The name of the <b>GET</b> argument which contains the page.</li> <li><b>check_bounds</b> -- Whether to check that the given page is a valid page. If <b>check_bounds</b> is <b>True</b> and an invalid page is specified, then a 404 will be returned.</li> <li><b>kwargs</b> -- Arbitrary key/value pairs to pass into the template context.</li>
</ul>
<p>Retrieve a paginated list of objects specified by the given query. The paginated object list will be dropped into the context using the given <b>context_variable</b>, as well as metadata about the current page and total number of pages, and finally any arbitrary context data passed as keyword-arguments.</p>
<p>The page is specified using the <b>page</b> <b>GET</b> argument, e.g. <b>/my-object-list/?page=3</b> would return the third page of objects.</p>
<p>Example:</p> 
<pre>@app.route('/blog/')
def post_index():
    public_posts = (Post
                    .select()
                    .where(Post.published == True)
                    .order_by(Post.timestamp.desc()))
    return object_list(
        'post_index.html',
        query=public_posts,
        context_variable='post_list',
        paginate_by=10)
</pre>
<p>The template will have the following context:</p> <ul> <li><b>post_list</b>, which contains a list of up to 10 posts.</li> <li><b>page</b>, which contains the current page based on the value of the <b>page</b> <b>GET</b> parameter.</li> <li><b>pagination</b>, a <b>PaginatedQuery</b> instance.</li>
</ul>
<dl> 
<dt><b>class PaginatedQuery(query_or_model, paginate_by[, page_var='page'[, check_bounds=False]])</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>query_or_model</b> -- Either a <b>Model</b> or a <b>SelectQuery</b> instance containing the collection of records you wish to paginate.</li> <li><b>paginate_by</b> -- Number of objects per-page.</li> <li><b>page_var</b> -- The name of the <b>GET</b> argument which contains the page.</li> <li><b>check_bounds</b> -- Whether to check that the given page is a valid page. If <b>check_bounds</b> is <b>True</b> and an invalid page is specified, then a 404 will be returned.</li>
</ul>
<p>Helper class to perform pagination based on <b>GET</b> arguments.</p> <dl> 
<dt><b>get_page()</b></dt> 
<dd>Return the currently selected page, as indicated by the value of the <b>page_var</b> <b>GET</b> parameter. If no page is explicitly selected, then this method will return 1, indicating the first page.</dd>
</dl>

<dl> 
<dt><b>get_page_count()</b></dt> 
<dd>Return the total number of possible pages.</dd>
</dl>

<dl> 
<dt><b>get_object_list()</b></dt> 
<dd>Using the value of <b>get_page()</b>, return the page of objects requested by the user. The return value is a <b>SelectQuery</b> with the appropriate <b>LIMIT</b> and <b>OFFSET</b> clauses. <p>If <b>check_bounds</b> was set to <b>True</b> and the requested page contains no objects, then a 404 will be raised.</p> </dd>
</dl>
<h3>Query Examples</h3>
<p>These query examples are taken from the site PostgreSQL Exercises &lt;https://pgexercises.com/&gt;. A sample data-set can be found on the getting started page &lt;https://pgexercises.com/gettingstarted.html&gt;.</p>
<p>Here is a visual representation of the schema used in these examples: [image]</p> <h3>Model Definitions</h3>
<p>To begin working with the data, we'll define the model classes that correspond to the tables in the diagram.</p>
<p><b>Note:</b></p> <p>In some cases we explicitly specify column names for a particular field. This is so our models are compatible with the database schema used for the postgres exercises.</p>
<pre>from functools import partial
from peewee import *
db = PostgresqlDatabase('peewee_test')
class BaseModel(Model):
    class Meta:
        database = db
class Member(BaseModel):
    memid = AutoField()  # Auto-incrementing primary key.
    surname = CharField()
    firstname = CharField()
    address = CharField(max_length=300)
    zipcode = IntegerField()
    telephone = CharField()
    recommendedby = ForeignKeyField('self', backref='recommended',
                                    column_name='recommendedby', null=True)
    joindate = DateTimeField()
    class Meta:
        table_name = 'members'
# Conveniently declare decimal fields suitable for storing currency.
MoneyField = partial(DecimalField, decimal_places=2)
class Facility(BaseModel):
    facid = AutoField()
    name = CharField()
    membercost = MoneyField()
    guestcost = MoneyField()
    initialoutlay = MoneyField()
    monthlymaintenance = MoneyField()
    class Meta:
        table_name = 'facilities'
class Booking(BaseModel):
    bookid = AutoField()
    facility = ForeignKeyField(Facility, column_name='facid')
    member = ForeignKeyField(Member, column_name='memid')
    starttime = DateTimeField()
    slots = IntegerField()
    class Meta:
        table_name = 'bookings'
</pre>
<h3>Schema Creation</h3>
<p>If you downloaded the SQL file from the PostgreSQL Exercises site, then you can load the data into a PostgreSQL database using the following commands:</p> 
<pre>createdb peewee_test
psql -U postgres -f clubdata.sql -d peewee_test -x -q
</pre>
<p>To create the schema using Peewee, without loading the sample data, you can run the following:</p> 
<pre># Assumes you have created the database &quot;peewee_test&quot; already.
db.create_tables([Member, Facility, Booking])
</pre>
<h3>Basic Exercises</h3>
<p>This category deals with the basics of SQL. It covers select and where clauses, case expressions, unions, and a few other odds and ends.</p> <h3>Retrieve everything</h3>
<p>Retrieve all information from facilities table.</p> 
<pre>SELECT * FROM facilities
</pre>

<pre># By default, when no fields are explicitly passed to select(), all fields
# will be selected.
query = Facility.select()
</pre>
<h3>Retrieve specific columns from a table</h3>
<p>Retrieve names of facilities and cost to members.</p> 
<pre>SELECT name, membercost FROM facilities;
</pre>

<pre>query = Facility.select(Facility.name, Facility.membercost)
# To iterate:
for facility in query:
    print(facility.name)
</pre>
<h3>Control which rows are retrieved</h3>
<p>Retrieve list of facilities that have a cost to members.</p> 
<pre>SELECT * FROM facilities WHERE membercost &gt; 0
</pre>

<pre>query = Facility.select().where(Facility.membercost &gt; 0)
</pre>
<h3>Control which rows are retrieved - part 2</h3>
<p>Retrieve list of facilities that have a cost to members, and that fee is less than 1/50th of the monthly maintenance cost. Return id, name, cost and monthly-maintenance.</p> 
<pre>SELECT facid, name, membercost, monthlymaintenance
FROM facilities
WHERE membercost &gt; 0 AND membercost &lt; (monthlymaintenance / 50)
</pre>

<pre>query = (Facility
         .select(Facility.facid, Facility.name, Facility.membercost,
                 Facility.monthlymaintenance)
         .where(
             (Facility.membercost &gt; 0) &amp;
             (Facility.membercost &lt; (Facility.monthlymaintenance / 50))))
</pre>
<h3>Basic string searches</h3>
<p>How can you produce a list of all facilities with the word 'Tennis' in their name?</p> 
<pre>SELECT * FROM facilities WHERE name ILIKE '%tennis%';
</pre>

<pre>query = Facility.select().where(Facility.name.contains('tennis'))
# OR use the exponent operator. Note: you must include wildcards here:
query = Facility.select().where(Facility.name ** '%tennis%')
</pre>
<h3>Matching against multiple possible values</h3>
<p>How can you retrieve the details of facilities with ID 1 and 5? Try to do it without using the OR operator.</p> 
<pre>SELECT * FROM facilities WHERE facid IN (1, 5);
</pre>

<pre>query = Facility.select().where(Facility.facid.in_([1, 5]))
# OR:
query = Facility.select().where((Facility.facid == 1) |
                                (Facility.facid == 5))
</pre>
<h3>Classify results into buckets</h3>
<p>How can you produce a list of facilities, with each labelled as 'cheap' or 'expensive' depending on if their monthly maintenance cost is more than $100? Return the name and monthly maintenance of the facilities in question.</p> 
<pre>SELECT name,
CASE WHEN monthlymaintenance &gt; 100 THEN 'expensive' ELSE 'cheap' END
FROM facilities;
</pre>

<pre>cost = Case(None, [(Facility.monthlymaintenance &gt; 100, 'expensive')], 'cheap')
query = Facility.select(Facility.name, cost.alias('cost'))
</pre>
<p><b>Note:</b></p> <p>See documentation <b>Case</b> for more examples.</p><h3>Working with dates</h3>
<p>How can you produce a list of members who joined after the start of September 2012? Return the memid, surname, firstname, and joindate of the members in question.</p> 
<pre>SELECT memid, surname, firstname, joindate FROM members
WHERE joindate &gt;= '2012-09-01';
</pre>

<pre>query = (Member
         .select(Member.memid, Member.surname, Member.firstname, Member.joindate)
         .where(Member.joindate &gt;= datetime.date(2012, 9, 1)))
</pre>
<h3>Removing duplicates, and ordering results</h3>
<p>How can you produce an ordered list of the first 10 surnames in the members table? The list must not contain duplicates.</p> 
<pre>SELECT DISTINCT surname FROM members ORDER BY surname LIMIT 10;
</pre>

<pre>query = (Member
         .select(Member.surname)
         .order_by(Member.surname)
         .limit(10)
         .distinct())
</pre>
<h3>Combining results from multiple queries</h3>
<p>You, for some reason, want a combined list of all surnames and all facility names.</p> 
<pre>SELECT surname FROM members UNION SELECT name FROM facilities;
</pre>

<pre>lhs = Member.select(Member.surname)
rhs = Facility.select(Facility.name)
query = lhs | rhs
</pre>
<p>Queries can be composed using the following operators:</p> <ul> <li><b>|</b> - <b>UNION</b></li> <li><b>+</b> - <b>UNION ALL</b></li> <li><b>&amp;</b> - <b>INTERSECT</b></li> <li><b>-</b> - <b>EXCEPT</b></li>
</ul><h3>Simple aggregation</h3>
<p>You'd like to get the signup date of your last member. How can you retrieve this information?</p> 
<pre>SELECT MAX(join_date) FROM members;
</pre>

<pre>query = Member.select(fn.MAX(Member.joindate))
# To conveniently obtain a single scalar value, use &quot;scalar()&quot;:
# max_join_date = query.scalar()
</pre>
<h3>More aggregation</h3>
<p>You'd like to get the first and last name of the last member(s) who signed up - not just the date.</p> 
<pre>SELECT firstname, surname, joindate FROM members
WHERE joindate = (SELECT MAX(joindate) FROM members);
</pre>

<pre># Use &quot;alias()&quot; to reference the same table multiple times in a query.
MemberAlias = Member.alias()
subq = MemberAlias.select(fn.MAX(MemberAlias.joindate))
query = (Member
         .select(Member.firstname, Member.surname, Member.joindate)
         .where(Member.joindate == subq))
</pre>
<h3>Joins and Subqueries</h3>
<p>This category deals primarily with a foundational concept in relational database systems: joining. Joining allows you to combine related information from multiple tables to answer a question. This isn't just beneficial for ease of querying: a lack of join capability encourages denormalisation of data, which increases the complexity of keeping your data internally consistent.</p>
<p>This topic covers inner, outer, and self joins, as well as spending a little time on subqueries (queries within queries).</p> <h3>Retrieve the start times of members' bookings</h3>
<p>How can you produce a list of the start times for bookings by members named 'David Farrell'?</p> 
<pre>SELECT starttime FROM bookings
INNER JOIN members ON (bookings.memid = members.memid)
WHERE surname = 'Farrell' AND firstname = 'David';
</pre>

<pre>query = (Booking
         .select(Booking.starttime)
         .join(Member)
         .where((Member.surname == 'Farrell') &amp;
                (Member.firstname == 'David')))
</pre>
<h3>Work out the start times of bookings for tennis courts</h3>
<p>How can you produce a list of the start times for bookings for tennis courts, for the date '2012-09-21'? Return a list of start time and facility name pairings, ordered by the time.</p> 
<pre>SELECT starttime, name
FROM bookings
INNER JOIN facilities ON (bookings.facid = facilities.facid)
WHERE date_trunc('day', starttime) = '2012-09-21':: date
  AND name ILIKE 'tennis%'
ORDER BY starttime, name;
</pre>

<pre>query = (Booking
         .select(Booking.starttime, Facility.name)
         .join(Facility)
         .where(
             (fn.date_trunc('day', Booking.starttime) == datetime.date(2012, 9, 21)) &amp;
             Facility.name.startswith('Tennis'))
         .order_by(Booking.starttime, Facility.name))
# To retrieve the joined facility's name when iterating:
for booking in query:
    print(booking.starttime, booking.facility.name)
</pre>
<h3>Produce a list of all members who have recommended another member</h3>
<p>How can you output a list of all members who have recommended another member? Ensure that there are no duplicates in the list, and that results are ordered by (surname, firstname).</p> 
<pre>SELECT DISTINCT m.firstname, m.surname
FROM members AS m2
INNER JOIN members AS m ON (m.memid = m2.recommendedby)
ORDER BY m.surname, m.firstname;
</pre>

<pre>MA = Member.alias()
query = (Member
         .select(Member.firstname, Member.surname)
         .join(MA, on=(MA.recommendedby == Member.memid))
         .order_by(Member.surname, Member.firstname))
</pre>
<h3>Produce a list of all members, along with their recommender</h3>
<p>How can you output a list of all members, including the individual who recommended them (if any)? Ensure that results are ordered by (surname, firstname).</p> 
<pre>SELECT m.firstname, m.surname, r.firstname, r.surname
FROM members AS m
LEFT OUTER JOIN members AS r ON (m.recommendedby = r.memid)
ORDER BY m.surname, m.firstname
</pre>

<pre>MA = Member.alias()
query = (Member
         .select(Member.firstname, Member.surname, MA.firstname, MA.surname)
         .join(MA, JOIN.LEFT_OUTER, on=(Member.recommendedby == MA.memid))
         .order_by(Member.surname, Member.firstname))
# To display the recommender's name when iterating:
for m in query:
    print(m.firstname, m.surname)
    if m.recommendedby:
        print('  ', m.recommendedby.firstname, m.recommendedby.surname)
</pre>
<h3>Produce a list of all members who have used a tennis court</h3>
<p>How can you produce a list of all members who have used a tennis court? Include in your output the name of the court, and the name of the member formatted as a single column. Ensure no duplicate data, and order by the member name.</p> 
<pre>SELECT DISTINCT m.firstname || ' ' || m.surname AS member, f.name AS facility
FROM members AS m
INNER JOIN bookings AS b ON (m.memid = b.memid)
INNER JOIN facilities AS f ON (b.facid = f.facid)
WHERE f.name LIKE 'Tennis%'
ORDER BY member, facility;
</pre>

<pre>fullname = Member.firstname + ' ' + Member.surname
query = (Member
         .select(fullname.alias('member'), Facility.name.alias('facility'))
         .join(Booking)
         .join(Facility)
         .where(Facility.name.startswith('Tennis'))
         .order_by(fullname, Facility.name)
         .distinct())
</pre>
<h3>Produce a list of costly bookings</h3>
<p>How can you produce a list of bookings on the day of 2012-09-14 which will cost the member (or guest) more than $30? Remember that guests have different costs to members (the listed costs are per half-hour 'slot'), and the guest user is always ID 0. Include in your output the name of the facility, the name of the member formatted as a single column, and the cost. Order by descending cost, and do not use any subqueries.</p> 
<pre>SELECT m.firstname || ' ' || m.surname AS member,
       f.name AS facility,
       (CASE WHEN m.memid = 0 THEN f.guestcost * b.slots
        ELSE f.membercost * b.slots END) AS cost
FROM members AS m
INNER JOIN bookings AS b ON (m.memid = b.memid)
INNER JOIN facilities AS f ON (b.facid = f.facid)
WHERE (date_trunc('day', b.starttime) = '2012-09-14') AND
 ((m.memid = 0 AND b.slots * f.guestcost &gt; 30) OR
  (m.memid &gt; 0 AND b.slots * f.membercost &gt; 30))
ORDER BY cost DESC;
</pre>

<pre>cost = Case(Member.memid, (
    (0, Booking.slots * Facility.guestcost),
), (Booking.slots * Facility.membercost))
fullname = Member.firstname + ' ' + Member.surname
query = (Member
         .select(fullname.alias('member'), Facility.name.alias('facility'),
                 cost.alias('cost'))
         .join(Booking)
         .join(Facility)
         .where(
             (fn.date_trunc('day', Booking.starttime) == datetime.date(2012, 9, 14)) &amp;
             (cost &gt; 30))
         .order_by(SQL('cost').desc()))
# To iterate over the results, it might be easiest to use namedtuples:
for row in query.namedtuples():
    print(row.member, row.facility, row.cost)
</pre>
<h3>Produce a list of all members, along with their recommender, using no joins.</h3>
<p>How can you output a list of all members, including the individual who recommended them (if any), without using any joins? Ensure that there are no duplicates in the list, and that each firstname + surname pairing is formatted as a column and ordered.</p> 
<pre>SELECT DISTINCT m.firstname || ' ' || m.surname AS member,
   (SELECT r.firstname || ' ' || r.surname
    FROM cd.members AS r
    WHERE m.recommendedby = r.memid) AS recommended
FROM members AS m ORDER BY member;
</pre>

<pre>MA = Member.alias()
subq = (MA
        .select(MA.firstname + ' ' + MA.surname)
        .where(Member.recommendedby == MA.memid))
query = (Member
         .select(fullname.alias('member'), subq.alias('recommended'))
         .order_by(fullname))
</pre>
<h3>Produce a list of costly bookings, using a subquery</h3>
<p>The &quot;Produce a list of costly bookings&quot; exercise contained some messy logic: we had to calculate the booking cost in both the WHERE clause and the CASE statement. Try to simplify this calculation using subqueries.</p> 
<pre>SELECT member, facility, cost from (
  SELECT
  m.firstname || ' ' || m.surname as member,
  f.name as facility,
  CASE WHEN m.memid = 0 THEN b.slots * f.guestcost
  ELSE b.slots * f.membercost END AS cost
  FROM members AS m
  INNER JOIN bookings AS b ON m.memid = b.memid
  INNER JOIN facilities AS f ON b.facid = f.facid
  WHERE date_trunc('day', b.starttime) = '2012-09-14'
) as bookings
WHERE cost &gt; 30
ORDER BY cost DESC;
</pre>

<pre>cost = Case(Member.memid, (
    (0, Booking.slots * Facility.guestcost),
), (Booking.slots * Facility.membercost))
iq = (Member
      .select(fullname.alias('member'), Facility.name.alias('facility'),
              cost.alias('cost'))
      .join(Booking)
      .join(Facility)
      .where(fn.date_trunc('day', Booking.starttime) == datetime.date(2012, 9, 14)))
query = (Member
         .select(iq.c.member, iq.c.facility, iq.c.cost)
         .from_(iq)
         .where(iq.c.cost &gt; 30)
         .order_by(SQL('cost').desc()))
# To iterate, try using dicts:
for row in query.dicts():
    print(row['member'], row['facility'], row['cost'])
</pre>
<h3>Modifying Data</h3>
<p>Querying data is all well and good, but at some point you're probably going to want to put data into your database! This section deals with inserting, updating, and deleting information. Operations that alter your data like this are collectively known as Data Manipulation Language, or DML.</p>
<p>In previous sections, we returned to you the results of the query you've performed. Since modifications like the ones we're making in this section don't return any query results, we instead show you the updated content of the table you're supposed to be working on.</p> <h3>Insert some data into a table</h3>
<p>The club is adding a new facility - a spa. We need to add it into the facilities table. Use the following values: facid: 9, Name: 'Spa', membercost: 20, guestcost: 30, initialoutlay: 100000, monthlymaintenance: 800</p> 
<pre>INSERT INTO &quot;facilities&quot; (&quot;facid&quot;, &quot;name&quot;, &quot;membercost&quot;, &quot;guestcost&quot;,
&quot;initialoutlay&quot;, &quot;monthlymaintenance&quot;) VALUES (9, 'Spa', 20, 30, 100000, 800)
</pre>

<pre>res = Facility.insert({
    Facility.facid: 9,
    Facility.name: 'Spa',
    Facility.membercost: 20,
    Facility.guestcost: 30,
    Facility.initialoutlay: 100000,
    Facility.monthlymaintenance: 800}).execute()
# OR:
res = (Facility
       .insert(facid=9, name='Spa', membercost=20, guestcost=30,
               initialoutlay=100000, monthlymaintenance=800)
       .execute())
</pre>
<h3>Insert multiple rows of data into a table</h3>
<p>In the previous exercise, you learned how to add a facility. Now you're going to add multiple facilities in one command. Use the following values:</p>
<p>facid: 9, Name: 'Spa', membercost: 20, guestcost: 30, initialoutlay: 100000, monthlymaintenance: 800.</p>
<p>facid: 10, Name: 'Squash Court 2', membercost: 3.5, guestcost: 17.5, initialoutlay: 5000, monthlymaintenance: 80.</p> 
<pre>-- see above --
</pre>

<pre>data = [
    {'facid': 9, 'name': 'Spa', 'membercost': 20, 'guestcost': 30,
     'initialoutlay': 100000, 'monthlymaintenance': 800},
    {'facid': 10, 'name': 'Squash Court 2', 'membercost': 3.5,
     'guestcost': 17.5, 'initialoutlay': 5000, 'monthlymaintenance': 80}]
res = Facility.insert_many(data).execute()
</pre>
<h3>Insert calculated data into a table</h3>
<p>Let's try adding the spa to the facilities table again. This time, though, we want to automatically generate the value for the next facid, rather than specifying it as a constant. Use the following values for everything else: Name: 'Spa', membercost: 20, guestcost: 30, initialoutlay: 100000, monthlymaintenance: 800.</p> 
<pre>INSERT INTO &quot;facilities&quot; (&quot;facid&quot;, &quot;name&quot;, &quot;membercost&quot;, &quot;guestcost&quot;,
  &quot;initialoutlay&quot;, &quot;monthlymaintenance&quot;)
SELECT (SELECT (MAX(&quot;facid&quot;) + 1) FROM &quot;facilities&quot;) AS _,
        'Spa', 20, 30, 100000, 800;
</pre>

<pre>maxq = Facility.select(fn.MAX(Facility.facid) + 1)
subq = Select(columns=(maxq, 'Spa', 20, 30, 100000, 800))
res = Facility.insert_from(subq, Facility._meta.sorted_fields).execute()
</pre>
<h3>Update some existing data</h3>
<p>We made a mistake when entering the data for the second tennis court. The initial outlay was 10000 rather than 8000: you need to alter the data to fix the error.</p> 
<pre>UPDATE facilities SET initialoutlay = 10000 WHERE name = 'Tennis Court 2';
</pre>

<pre>res = (Facility
       .update({Facility.initialoutlay: 10000})
       .where(Facility.name == 'Tennis Court 2')
       .execute())
# OR:
res = (Facility
       .update(initialoutlay=10000)
       .where(Facility.name == 'Tennis Court 2')
       .execute())
</pre>
<h3>Update multiple rows and columns at the same time</h3>
<p>We want to increase the price of the tennis courts for both members and guests. Update the costs to be 6 for members, and 30 for guests.</p> 
<pre>UPDATE facilities SET membercost=6, guestcost=30 WHERE name ILIKE 'Tennis%';
</pre>

<pre>nrows = (Facility
         .update(membercost=6, guestcost=30)
         .where(Facility.name.startswith('Tennis'))
         .execute())
</pre>
<h3>Update a row based on the contents of another row</h3>
<p>We want to alter the price of the second tennis court so that it costs 10% more than the first one. Try to do this without using constant values for the prices, so that we can reuse the statement if we want to.</p> 
<pre>UPDATE facilities SET
membercost = (SELECT membercost * 1.1 FROM facilities WHERE facid = 0),
guestcost = (SELECT guestcost * 1.1 FROM facilities WHERE facid = 0)
WHERE facid = 1;
-- OR --
WITH new_prices (nmc, ngc) AS (
  SELECT membercost * 1.1, guestcost * 1.1
  FROM facilities WHERE name = 'Tennis Court 1')
UPDATE facilities
SET membercost = new_prices.nmc, guestcost = new_prices.ngc
FROM new_prices
WHERE name = 'Tennis Court 2'
</pre>

<pre>sq1 = Facility.select(Facility.membercost * 1.1).where(Facility.facid == 0)
sq2 = Facility.select(Facility.guestcost * 1.1).where(Facility.facid == 0)
res = (Facility
       .update(membercost=sq1, guestcost=sq2)
       .where(Facility.facid == 1)
       .execute())
# OR:
cte = (Facility
       .select(Facility.membercost * 1.1, Facility.guestcost * 1.1)
       .where(Facility.name == 'Tennis Court 1')
       .cte('new_prices', columns=('nmc', 'ngc')))
res = (Facility
       .update(membercost=SQL('new_prices.nmc'), guestcost=SQL('new_prices.ngc'))
       .with_cte(cte)
       .from_(cte)
       .where(Facility.name == 'Tennis Court 2')
       .execute())
</pre>
<h3>Delete all bookings</h3>
<p>As part of a clearout of our database, we want to delete all bookings from the bookings table.</p> 
<pre>DELETE FROM bookings;
</pre>

<pre>nrows = Booking.delete().execute()
</pre>
<h3>Delete a member from the cd.members table</h3>
<p>We want to remove member 37, who has never made a booking, from our database.</p> 
<pre>DELETE FROM members WHERE memid = 37;
</pre>

<pre>nrows = Member.delete().where(Member.memid == 37).execute()
</pre>
<h3>Delete based on a subquery</h3>
<p>How can we make that more general, to delete all members who have never made a booking?</p> 
<pre>DELETE FROM members WHERE NOT EXISTS (
  SELECT * FROM bookings WHERE bookings.memid = members.memid);
</pre>

<pre>subq = Booking.select().where(Booking.member == Member.memid)
nrows = Member.delete().where(~fn.EXISTS(subq)).execute()
</pre>
<h3>Aggregation</h3>
<p>Aggregation is one of those capabilities that really make you appreciate the power of relational database systems. It allows you to move beyond merely persisting your data, into the realm of asking truly interesting questions that can be used to inform decision making. This category covers aggregation at length, making use of standard grouping as well as more recent window functions.</p> <h3>Count the number of facilities</h3>
<p>For our first foray into aggregates, we're going to stick to something simple. We want to know how many facilities exist - simply produce a total count.</p> 
<pre>SELECT COUNT(facid) FROM facilities;
</pre>

<pre>query = Facility.select(fn.COUNT(Facility.facid))
count = query.scalar()
# OR:
count = Facility.select().count()
</pre>
<h3>Count the number of expensive facilities</h3>
<p>Produce a count of the number of facilities that have a cost to guests of 10 or more.</p> 
<pre>SELECT COUNT(facid) FROM facilities WHERE guestcost &gt;= 10
</pre>

<pre>query = Facility.select(fn.COUNT(Facility.facid)).where(Facility.guestcost &gt;= 10)
count = query.scalar()
# OR:
# count = Facility.select().where(Facility.guestcost &gt;= 10).count()
</pre>
<h3>Count the number of recommendations each member makes.</h3>
<p>Produce a count of the number of recommendations each member has made. Order by member ID.</p> 
<pre>SELECT recommendedby, COUNT(memid) FROM members
WHERE recommendedby IS NOT NULL
GROUP BY recommendedby
ORDER BY recommendedby
</pre>

<pre>query = (Member
         .select(Member.recommendedby, fn.COUNT(Member.memid))
         .where(Member.recommendedby.is_null(False))
         .group_by(Member.recommendedby)
         .order_by(Member.recommendedby))
</pre>
<h3>List the total slots booked per facility</h3>
<p>Produce a list of the total number of slots booked per facility. For now, just produce an output table consisting of facility id and slots, sorted by facility id.</p> 
<pre>SELECT facid, SUM(slots) FROM bookings GROUP BY facid ORDER BY facid;
</pre>

<pre>query = (Booking
         .select(Booking.facid, fn.SUM(Booking.slots))
         .group_by(Booking.facid)
         .order_by(Booking.facid))
</pre>
<h3>List the total slots booked per facility in a given month</h3>
<p>Produce a list of the total number of slots booked per facility in the month of September 2012. Produce an output table consisting of facility id and slots, sorted by the number of slots.</p> 
<pre>SELECT facid, SUM(slots)
FROM bookings
WHERE (date_trunc('month', starttime) = '2012-09-01'::dates)
GROUP BY facid
ORDER BY SUM(slots)
</pre>

<pre>query = (Booking
         .select(Booking.facility, fn.SUM(Booking.slots))
         .where(fn.date_trunc('month', Booking.starttime) == datetime.date(2012, 9, 1))
         .group_by(Booking.facility)
         .order_by(fn.SUM(Booking.slots)))
</pre>
<h3>List the total slots booked per facility per month</h3>
<p>Produce a list of the total number of slots booked per facility per month in the year of 2012. Produce an output table consisting of facility id and slots, sorted by the id and month.</p> 
<pre>SELECT facid, date_part('month', starttime), SUM(slots)
FROM bookings
WHERE date_part('year', starttime) = 2012
GROUP BY facid, date_part('month', starttime)
ORDER BY facid, date_part('month', starttime)
</pre>

<pre>month = fn.date_part('month', Booking.starttime)
query = (Booking
         .select(Booking.facility, month, fn.SUM(Booking.slots))
         .where(fn.date_part('year', Booking.starttime) == 2012)
         .group_by(Booking.facility, month)
         .order_by(Booking.facility, month))
</pre>
<h3>Find the count of members who have made at least one booking</h3>
<p>Find the total number of members who have made at least one booking.</p> 
<pre>SELECT COUNT(DISTINCT memid) FROM bookings
-- OR --
SELECT COUNT(1) FROM (SELECT DISTINCT memid FROM bookings) AS _
</pre>

<pre>query = Booking.select(fn.COUNT(Booking.member.distinct()))
# OR:
query = Booking.select(Booking.member).distinct()
count = query.count()  # count() wraps in SELECT COUNT(1) FROM (...)
</pre>
<h3>List facilities with more than 1000 slots booked</h3>
<p>Produce a list of facilities with more than 1000 slots booked. Produce an output table consisting of facility id and hours, sorted by facility id.</p> 
<pre>SELECT facid, SUM(slots) FROM bookings
GROUP BY facid
HAVING SUM(slots) &gt; 1000
ORDER BY facid;
</pre>

<pre>query = (Booking
         .select(Booking.facility, fn.SUM(Booking.slots))
         .group_by(Booking.facility)
         .having(fn.SUM(Booking.slots) &gt; 1000)
         .order_by(Booking.facility))
</pre>
<h3>Find the total revenue of each facility</h3>
<p>Produce a list of facilities along with their total revenue. The output table should consist of facility name and revenue, sorted by revenue. Remember that there's a different cost for guests and members!</p> 
<pre>SELECT f.name, SUM(b.slots * (
CASE WHEN b.memid = 0 THEN f.guestcost ELSE f.membercost END)) AS revenue
FROM bookings AS b
INNER JOIN facilities AS f ON b.facid = f.facid
GROUP BY f.name
ORDER BY revenue;
</pre>

<pre>revenue = fn.SUM(Booking.slots * Case(None, (
    (Booking.member == 0, Facility.guestcost),
), Facility.membercost))
query = (Facility
         .select(Facility.name, revenue.alias('revenue'))
         .join(Booking)
         .group_by(Facility.name)
         .order_by(SQL('revenue')))
</pre>
<h3>Find facilities with a total revenue less than 1000</h3>
<p>Produce a list of facilities with a total revenue less than 1000. Produce an output table consisting of facility name and revenue, sorted by revenue. Remember that there's a different cost for guests and members!</p> 
<pre>SELECT f.name, SUM(b.slots * (
CASE WHEN b.memid = 0 THEN f.guestcost ELSE f.membercost END)) AS revenue
FROM bookings AS b
INNER JOIN facilities AS f ON b.facid = f.facid
GROUP BY f.name
HAVING SUM(b.slots * ...) &lt; 1000
ORDER BY revenue;
</pre>

<pre># Same definition as previous example.
revenue = fn.SUM(Booking.slots * Case(None, (
    (Booking.member == 0, Facility.guestcost),
), Facility.membercost))
query = (Facility
         .select(Facility.name, revenue.alias('revenue'))
         .join(Booking)
         .group_by(Facility.name)
         .having(revenue &lt; 1000)
         .order_by(SQL('revenue')))
</pre>
<h3>Output the facility id that has the highest number of slots booked</h3>
<p>Output the facility id that has the highest number of slots booked.</p> 
<pre>SELECT facid, SUM(slots) FROM bookings
GROUP BY facid
ORDER BY SUM(slots) DESC
LIMIT 1
</pre>

<pre>query = (Booking
         .select(Booking.facility, fn.SUM(Booking.slots))
         .group_by(Booking.facility)
         .order_by(fn.SUM(Booking.slots).desc())
         .limit(1))
# Retrieve multiple scalar values by calling scalar() with as_tuple=True.
facid, nslots = query.scalar(as_tuple=True)
</pre>
<h3>List the total slots booked per facility per month, part 2</h3>
<p>Produce a list of the total number of slots booked per facility per month in the year of 2012. In this version, include output rows containing totals for all months per facility, and a total for all months for all facilities. The output table should consist of facility id, month and slots, sorted by the id and month. When calculating the aggregated values for all months and all facids, return null values in the month and facid columns.</p>
<p>Postgres ONLY.</p> 
<pre>SELECT facid, date_part('month', starttime), SUM(slots)
FROM booking
WHERE date_part('year', starttime) = 2012
GROUP BY ROLLUP(facid, date_part('month', starttime))
ORDER BY facid, date_part('month', starttime)
</pre>

<pre>month = fn.date_part('month', Booking.starttime)
query = (Booking
         .select(Booking.facility,
                 month.alias('month'),
                 fn.SUM(Booking.slots))
         .where(fn.date_part('year', Booking.starttime) == 2012)
         .group_by(fn.ROLLUP(Booking.facility, month))
         .order_by(Booking.facility, month))
</pre>
<h3>List the total hours booked per named facility</h3>
<p>Produce a list of the total number of hours booked per facility, remembering that a slot lasts half an hour. The output table should consist of the facility id, name, and hours booked, sorted by facility id.</p> 
<pre>SELECT f.facid, f.name, SUM(b.slots) * .5
FROM facilities AS f
INNER JOIN bookings AS b ON (f.facid = b.facid)
GROUP BY f.facid, f.name
ORDER BY f.facid
</pre>

<pre>query = (Facility
         .select(Facility.facid, Facility.name, fn.SUM(Booking.slots) * .5)
         .join(Booking)
         .group_by(Facility.facid, Facility.name)
         .order_by(Facility.facid))
</pre>
<h3>List each member's first booking after September 1st 2012</h3>
<p>Produce a list of each member name, id, and their first booking after September 1st 2012. Order by member ID.</p> 
<pre>SELECT m.surname, m.firstname, m.memid, min(b.starttime) as starttime
FROM members AS m
INNER JOIN bookings AS b ON b.memid = m.memid
WHERE starttime &gt;= '2012-09-01'
GROUP BY m.surname, m.firstname, m.memid
ORDER BY m.memid;
</pre>

<pre>query = (Member
         .select(Member.surname, Member.firstname, Member.memid,
                 fn.MIN(Booking.starttime).alias('starttime'))
         .join(Booking)
         .where(Booking.starttime &gt;= datetime.date(2012, 9, 1))
         .group_by(Member.surname, Member.firstname, Member.memid)
         .order_by(Member.memid))
</pre>
<h3>Produce a list of member names, with each row containing the total member count</h3>
<p>Produce a list of member names, with each row containing the total member count. Order by join date.</p>
<p>Postgres ONLY (as written).</p> 
<pre>SELECT COUNT(*) OVER(), firstname, surname
FROM members ORDER BY joindate
</pre>

<pre>query = (Member
         .select(fn.COUNT(Member.memid).over(), Member.firstname,
                 Member.surname)
         .order_by(Member.joindate))
</pre>
<h3>Produce a numbered list of members</h3>
<p>Produce a monotonically increasing numbered list of members, ordered by their date of joining. Remember that member IDs are not guaranteed to be sequential.</p>
<p>Postgres ONLY (as written).</p> 
<pre>SELECT row_number() OVER (ORDER BY joindate), firstname, surname
FROM members ORDER BY joindate;
</pre>

<pre>query = (Member
         .select(fn.row_number().over(order_by=[Member.joindate]),
                 Member.firstname, Member.surname)
         .order_by(Member.joindate))
</pre>
<h3>Output the facility id that has the highest number of slots booked, again</h3>
<p>Output the facility id that has the highest number of slots booked. Ensure that in the event of a tie, all tieing results get output.</p>
<p>Postgres ONLY (as written).</p> 
<pre>SELECT facid, total FROM (
  SELECT facid, SUM(slots) AS total,
         rank() OVER (order by SUM(slots) DESC) AS rank
  FROM bookings
  GROUP BY facid
) AS ranked WHERE rank = 1
</pre>

<pre>rank = fn.rank().over(order_by=[fn.SUM(Booking.slots).desc()])
subq = (Booking
        .select(Booking.facility, fn.SUM(Booking.slots).alias('total'),
                rank.alias('rank'))
        .group_by(Booking.facility))
# Here we use a plain Select() to create our query.
query = (Select(columns=[subq.c.facid, subq.c.total])
         .from_(subq)
         .where(subq.c.rank == 1)
         .bind(db))  # We must bind() it to the database.
# To iterate over the query results:
for facid, total in query.tuples():
    print(facid, total)
</pre>
<h3>Rank members by (rounded) hours used</h3>
<p>Produce a list of members, along with the number of hours they've booked in facilities, rounded to the nearest ten hours. Rank them by this rounded figure, producing output of first name, surname, rounded hours, rank. Sort by rank, surname, and first name.</p>
<p>Postgres ONLY (as written).</p> 
<pre>SELECT firstname, surname,
((SUM(bks.slots)+10)/20)*10 as hours,
rank() over (order by ((sum(bks.slots)+10)/20)*10 desc) as rank
FROM members AS mems
INNER JOIN bookings AS bks ON mems.memid = bks.memid
GROUP BY mems.memid
ORDER BY rank, surname, firstname;
</pre>

<pre>hours = ((fn.SUM(Booking.slots) + 10) / 20) * 10
query = (Member
         .select(Member.firstname, Member.surname, hours.alias('hours'),
                 fn.rank().over(order_by=[hours.desc()]).alias('rank'))
         .join(Booking)
         .group_by(Member.memid)
         .order_by(SQL('rank'), Member.surname, Member.firstname))
</pre>
<h3>Find the top three revenue generating facilities</h3>
<p>Produce a list of the top three revenue generating facilities (including ties). Output facility name and rank, sorted by rank and facility name.</p>
<p>Postgres ONLY (as written).</p> 
<pre>SELECT name, rank FROM (
    SELECT f.name, RANK() OVER (ORDER BY SUM(
        CASE WHEN memid = 0 THEN slots * f.guestcost
        ELSE slots * f.membercost END) DESC) AS rank
    FROM bookings
    INNER JOIN facilities AS f ON bookings.facid = f.facid
    GROUP BY f.name) AS subq
WHERE rank &lt;= 3
ORDER BY rank;
</pre>

<pre>total_cost = fn.SUM(Case(None, (
    (Booking.member == 0, Booking.slots * Facility.guestcost),
), (Booking.slots * Facility.membercost)))
subq = (Facility
        .select(Facility.name,
                fn.RANK().over(order_by=[total_cost.desc()]).alias('rank'))
        .join(Booking)
        .group_by(Facility.name))
query = (Select(columns=[subq.c.name, subq.c.rank])
         .from_(subq)
         .where(subq.c.rank &lt;= 3)
         .order_by(subq.c.rank)
         .bind(db))  # Here again we used plain Select, and call bind().
</pre>
<h3>Classify facilities by value</h3>
<p>Classify facilities into equally sized groups of high, average, and low based on their revenue. Order by classification and facility name.</p>
<p>Postgres ONLY (as written).</p> 
<pre>SELECT name,
  CASE class WHEN 1 THEN 'high' WHEN 2 THEN 'average' ELSE 'low' END
FROM (
  SELECT f.name, ntile(3) OVER (ORDER BY SUM(
    CASE WHEN memid = 0 THEN slots * f.guestcost ELSE slots * f.membercost
    END) DESC) AS class
  FROM bookings INNER JOIN facilities AS f ON bookings.facid = f.facid
  GROUP BY f.name
) AS subq
ORDER BY class, name;
</pre>

<pre>cost = fn.SUM(Case(None, (
    (Booking.member == 0, Booking.slots * Facility.guestcost),
), (Booking.slots * Facility.membercost)))
subq = (Facility
        .select(Facility.name,
                fn.NTILE(3).over(order_by=[cost.desc()]).alias('klass'))
        .join(Booking)
        .group_by(Facility.name))
klass_case = Case(subq.c.klass, [(1, 'high'), (2, 'average')], 'low')
query = (Select(columns=[subq.c.name, klass_case])
         .from_(subq)
         .order_by(subq.c.klass, subq.c.name)
         .bind(db))
</pre>
<h3>Recursion</h3>
<p>Common Table Expressions allow us to, effectively, create our own temporary tables for the duration of a query - they're largely a convenience to help us make more readable SQL. Using the WITH RECURSIVE modifier, however, it's possible for us to create recursive queries. This is enormously advantageous for working with tree and graph-structured data - imagine retrieving all of the relations of a graph node to a given depth, for example.</p> <h3>Find the upward recommendation chain for member ID 27</h3>
<p>Find the upward recommendation chain for member ID 27: that is, the member who recommended them, and the member who recommended that member, and so on. Return member ID, first name, and surname. Order by descending member id.</p> 
<pre>WITH RECURSIVE recommenders(recommender) as (
  SELECT recommendedby FROM members WHERE memid = 27
  UNION ALL
  SELECT mems.recommendedby
  FROM recommenders recs
  INNER JOIN members AS mems ON mems.memid = recs.recommender
)
SELECT recs.recommender, mems.firstname, mems.surname
FROM recommenders AS recs
INNER JOIN members AS mems ON recs.recommender = mems.memid
ORDER By memid DESC;
</pre>

<pre># Base-case of recursive CTE. Get member recommender where memid=27.
base = (Member
        .select(Member.recommendedby)
        .where(Member.memid == 27)
        .cte('recommenders', recursive=True, columns=('recommender',)))
# Recursive term of CTE. Get recommender of previous recommender.
MA = Member.alias()
recursive = (MA
             .select(MA.recommendedby)
             .join(base, on=(MA.memid == base.c.recommender)))
# Combine the base-case with the recursive term.
cte = base.union_all(recursive)
# Select from the recursive CTE, joining on member to get name info.
query = (cte
         .select_from(cte.c.recommender, Member.firstname, Member.surname)
         .join(Member, on=(cte.c.recommender == Member.memid))
         .order_by(Member.memid.desc()))
</pre>
<h3>Query Builder</h3>
<p>Peewee's high-level <b>Model</b> and <b>Field</b> APIs are built upon lower-level <b>Table</b> and <b>Column</b> counterparts. While these lower-level APIs are not documented in as much detail as their high-level counterparts, this document will present an overview with examples that should hopefully allow you to experiment.</p>
<p>We'll use the following schema:</p> 
<pre>CREATE TABLE &quot;person&quot; (
    &quot;id&quot; INTEGER NOT NULL PRIMARY KEY,
    &quot;first&quot; TEXT NOT NULL,
    &quot;last&quot; TEXT NOT NULL);
CREATE TABLE &quot;note&quot; (
    &quot;id&quot; INTEGER NOT NULL PRIMARY KEY,
    &quot;person_id&quot; INTEGER NOT NULL,
    &quot;content&quot; TEXT NOT NULL,
    &quot;timestamp&quot; DATETIME NOT NULL,
    FOREIGN KEY (&quot;person_id&quot;) REFERENCES &quot;person&quot; (&quot;id&quot;));
CREATE TABLE &quot;reminder&quot; (
    &quot;id&quot; INTEGER NOT NULL PRIMARY KEY,
    &quot;note_id&quot; INTEGER NOT NULL,
    &quot;alarm&quot; DATETIME NOT NULL,
    FOREIGN KEY (&quot;note_id&quot;) REFERENCES &quot;note&quot; (&quot;id&quot;));
</pre>
<h3>Declaring tables</h3>
<p>There are two ways we can declare <b>Table</b> objects for working with these tables:</p> 
<pre># Explicitly declare columns
Person = Table('person', ('id', 'first', 'last'))
Note = Table('note', ('id', 'person_id', 'content', 'timestamp'))
# Do not declare columns, they will be accessed using magic &quot;.c&quot; attribute
Reminder = Table('reminder')
</pre>
<p>Typically we will want to <b>bind()</b> our tables to a database. This saves us having to pass the database explicitly every time we wish to execute a query on the table:</p> 
<pre>db = SqliteDatabase('my_app.db')
Person = Person.bind(db)
Note = Note.bind(db)
Reminder = Reminder.bind(db)
</pre>
<h3>Select queries</h3>
<p>To select the first three notes and print their content, we can write:</p> 
<pre>query = Note.select().order_by(Note.timestamp).limit(3)
for note_dict in query:
    print(note_dict['content'])
</pre>
<p><b>Note:</b></p> <p>By default, rows will be returned as dictionaries. You can use the <b>tuples()</b>, <b>namedtuples()</b> or <b>objects()</b> methods to specify a different container for the row data, if you wish.</p><p>Because we didn't specify any columns, all the columns we defined in the note's <b>Table</b> constructor will be selected. This won't work for Reminder, as we didn't specify any columns at all.</p>
<p>To select all notes published in 2018 along with the name of the creator, we will use <b>join()</b>. We'll also request that rows be returned as <i>namedtuple</i> objects:</p> 
<pre>query = (Note
         .select(Note.content, Note.timestamp, Person.first, Person.last)
         .join(Person, on=(Note.person_id == Person.id))
         .where(Note.timestamp &gt;= datetime.date(2018, 1, 1))
         .order_by(Note.timestamp)
         .namedtuples())
for row in query:
    print(row.timestamp, '-', row.content, '-', row.first, row.last)
</pre>
<p>Let's query for the most prolific people, that is, get the people who have created the most notes. This introduces calling a SQL function (COUNT), which is accomplished using the <b>fn</b> object:</p> 
<pre>name = Person.first.concat(' ').concat(Person.last)
query = (Person
         .select(name.alias('name'), fn.COUNT(Note.id).alias('count'))
         .join(Note, JOIN.LEFT_OUTER, on=(Note.person_id == Person.id))
         .group_by(name)
         .order_by(fn.COUNT(Note.id).desc()))
for row in query:
    print(row['name'], row['count'])
</pre>
<p>There are a couple things to note in the above query:</p> <ul> <li>We store an expression in a variable (<b>name</b>), then use it in the query.</li> <li>We call SQL functions using <b>fn.&lt;function&gt;(...)</b> passing arguments as if it were a normal Python function.</li> <li>The <b>alias()</b> method is used to specify the name used for a column or calculation.</li>
</ul><p>As a more complex example, we'll generate a list of all people and the contents and timestamp of their most recently-published note. To do this, we will end up using the Note table twice in different contexts within the same query, which will require us to use a table alias.</p> 
<pre># Start with the query that calculates the timestamp of the most recent
# note for each person.
NA = Note.alias('na')
max_note = (NA
            .select(NA.person_id, fn.MAX(NA.timestamp).alias('max_ts'))
            .group_by(NA.person_id)
            .alias('max_note'))
# Now we'll select from the note table, joining on both the subquery and
# on the person table to construct the result set.
query = (Note
         .select(Note.content, Note.timestamp, Person.first, Person.last)
         .join(max_note, on=((max_note.c.person_id == Note.person_id) &amp;
                             (max_note.c.max_ts == Note.timestamp)))
         .join(Person, on=(Note.person_id == Person.id))
         .order_by(Person.first, Person.last))
for row in query.namedtuples():
    print(row.first, row.last, ':', row.timestamp, '-', row.content)
</pre>
<p>In the join predicate for the join on the <i>max_note</i> subquery, we can reference columns in the subquery using the magical &quot;.c&quot; attribute. So, <i>max_note.c.max_ts</i> is translated into &quot;the max_ts column value from the max_note subquery&quot;.</p>
<p>We can also use the &quot;.c&quot; magic attribute to access columns on tables that do not explicitly define their columns, like we did with the Reminder table. Here's a simple query to get all reminders for today, along with their associated note content:</p> 
<pre>today = datetime.date.today()
tomorrow = today + datetime.timedelta(days=1)
query = (Reminder
         .select(Reminder.c.alarm, Note.content)
         .join(Note, on=(Reminder.c.note_id == Note.id))
         .where(Reminder.c.alarm.between(today, tomorrow))
         .order_by(Reminder.c.alarm))
for row in query:
    print(row['alarm'], row['content'])
</pre>
<p><b>Note:</b></p> <p>The &quot;.c&quot; attribute will not work on tables that explicitly define their columns, to prevent confusion.</p><h3>Insert queries</h3>
<p>Inserting data is straightforward. We can specify data to <b>insert()</b> in two different ways (in both cases, the ID of the new row is returned):</p> 
<pre># Using keyword arguments:
zaizee_id = Person.insert(first='zaizee', last='cat').execute()
# Using column: value mappings:
Note.insert({
    Note.person_id: zaizee_id,
    Note.content: 'meeeeowwww',
    Note.timestamp: datetime.datetime.now()}).execute()
</pre>
<p>It is easy to bulk-insert data, just pass in either:</p> <ul> <li>A list of dictionaries (all must have the same keys/columns).</li> <li>A list of tuples, if the columns are specified explicitly.</li>
</ul><p>Examples:</p> 
<pre>people = [
    {'first': 'Bob', 'last': 'Foo'},
    {'first': 'Herb', 'last': 'Bar'},
    {'first': 'Nuggie', 'last': 'Bar'}]
# Inserting multiple rows returns the ID of the last-inserted row.
last_id = Person.insert(people).execute()
# We can also specify row tuples, so long as we tell Peewee which
# columns the tuple values correspond to:
people = [
    ('Bob', 'Foo'),
    ('Herb', 'Bar'),
    ('Nuggie', 'Bar')]
Person.insert(people, columns=[Person.first, Person.last]).execute()
</pre>
<h3>Update queries</h3>
<p><b>update()</b> queries accept either keyword arguments or a dictionary mapping column to value, just like <b>insert()</b>.</p>
<p>Examples:</p> 
<pre># &quot;Bob&quot; changed his last name from &quot;Foo&quot; to &quot;Baze&quot;.
nrows = (Person
         .update(last='Baze')
         .where((Person.first == 'Bob') &amp;
                (Person.last == 'Foo'))
         .execute())
# Use dictionary mapping column to value.
nrows = (Person
         .update({Person.last: 'Baze'})
         .where((Person.first == 'Bob') &amp;
                (Person.last == 'Foo'))
         .execute())
</pre>
<p>You can also use expressions as the value to perform an atomic update. Imagine we have a <i>PageView</i> table and we need to atomically increment the page-view count for some URL:</p> 
<pre># Do an atomic update:
(PageView
 .update({PageView.count: PageView.count + 1})
 .where(PageView.url == some_url)
 .execute())
</pre>
<h3>Delete queries</h3>
<p><b>delete()</b> queries are simplest of all, as they do not accept any arguments:</p> 
<pre># Delete all notes created before 2018, returning number deleted.
n = Note.delete().where(Note.timestamp &lt; datetime.date(2018, 1, 1)).execute()
</pre>
<p>Because DELETE (and UPDATE) queries do not support joins, we can use subqueries to delete rows based on values in related tables. For example, here is how you would delete all notes by anyone whose last name is &quot;Foo&quot;:</p> 
<pre># Get the id of all people whose last name is &quot;Foo&quot;.
foo_people = Person.select(Person.id).where(Person.last == 'Foo')
# Delete all notes by any person whose ID is in the previous query.
Note.delete().where(Note.person_id.in_(foo_people)).execute()
</pre>
<h3>Query Objects</h3>
<p>One of the fundamental limitations of the abstractions provided by Peewee 2.x was the absence of a class that represented a structured query with no relation to a given model class.</p>
<p>An example of this might be computing aggregate values over a subquery. For example, the <b>count()</b> method, which returns the count of rows in an arbitrary query, is implemented by wrapping the query:</p> 
<pre>SELECT COUNT(1) FROM (...)
</pre>
<p>To accomplish this with Peewee, the implementation is written in this way:</p> 
<pre>def count(query):
    # Select([source1, ... sourcen], [column1, ...columnn])
    wrapped = Select(from_list=[query], columns=[fn.COUNT(SQL('1'))])
    curs = wrapped.tuples().execute(db)
    return curs[0][0]  # Return first column from first row of result.
</pre>
<p>We can actually express this more concisely using the <b>scalar()</b> method, which is suitable for returning values from aggregate queries:</p> 
<pre>def count(query):
    wrapped = Select(from_list=[query], columns=[fn.COUNT(SQL('1'))])
    return wrapped.scalar(db)
</pre>
<p>The Query Examples document has a more complex example, in which we write a query for a facility with the highest number of available slots booked:</p>
<p>The SQL we wish to express is:</p> 
<pre>SELECT facid, total FROM (
  SELECT facid, SUM(slots) AS total,
         rank() OVER (order by SUM(slots) DESC) AS rank
  FROM bookings
  GROUP BY facid
) AS ranked
WHERE rank = 1
</pre>
<p>We can express this fairly elegantly by using a plain <b>Select</b> for the outer query:</p> 
<pre># Store rank expression in variable for readability.
rank_expr = fn.rank().over(order_by=[fn.SUM(Booking.slots).desc()])
subq = (Booking
        .select(Booking.facility, fn.SUM(Booking.slots).alias('total'),
                rank_expr.alias('rank'))
        .group_by(Booking.facility))
# Use a plain &quot;Select&quot; to create outer query.
query = (Select(columns=[subq.c.facid, subq.c.total])
         .from_(subq)
         .where(subq.c.rank == 1)
         .tuples())
# Iterate over the resulting facility ID(s) and total(s):
for facid, total in query.execute(db):
    print(facid, total)
</pre>
<p>For another example, let's create a recursive common table expression to calculate the first 10 fibonacci numbers:</p> 
<pre>base = Select(columns=(
    Value(1).alias('n'),
    Value(0).alias('fib_n'),
    Value(1).alias('next_fib_n'))).cte('fibonacci', recursive=True)
n = (base.c.n + 1).alias('n')
recursive_term = Select(columns=(
    n,
    base.c.next_fib_n,
    base.c.fib_n + base.c.next_fib_n)).from_(base).where(n &lt; 10)
fibonacci = base.union_all(recursive_term)
query = fibonacci.select_from(fibonacci.c.n, fibonacci.c.fib_n)
results = list(query.execute(db))
# Generates the following result list:
[{'fib_n': 0, 'n': 1},
 {'fib_n': 1, 'n': 2},
 {'fib_n': 1, 'n': 3},
 {'fib_n': 2, 'n': 4},
 {'fib_n': 3, 'n': 5},
 {'fib_n': 5, 'n': 6},
 {'fib_n': 8, 'n': 7},
 {'fib_n': 13, 'n': 8},
 {'fib_n': 21, 'n': 9},
 {'fib_n': 34, 'n': 10}]
</pre>
<h3>More</h3>
<p>For a description of the various classes used to describe a SQL AST, see the query builder API documentation.</p>
<p>If you're interested in learning more, you can also check out the project source code &lt;https://github.com/coleifer/peewee&gt;.</p> <h3>Hacks</h3>
<p>Collected hacks using peewee. Have a cool hack you'd like to share? Open an issue on GitHub &lt;https://github.com/coleifer/peewee/issues/new&gt; or contact me &lt;https://charlesleifer.com/contact/&gt;.</p> <h3>Optimistic Locking</h3>
<p>Optimistic locking is useful in situations where you might ordinarily use a <i>SELECT FOR UPDATE</i> (or in SQLite, <i>BEGIN IMMEDIATE</i>). For example, you might fetch a user record from the database, make some modifications, then save the modified user record. Typically this scenario would require us to lock the user record for the duration of the transaction, from the moment we select it, to the moment we save our changes.</p>
<p>In optimistic locking, on the other hand, we do <i>not</i> acquire any lock and instead rely on an internal <i>version</i> column in the row we're modifying. At read time, we see what version the row is currently at, and on save, we ensure that the update takes place only if the version is the same as the one we initially read. If the version is higher, then some other process must have snuck in and changed the row -- to save our modified version could result in the loss of important changes.</p>
<p>It's quite simple to implement optimistic locking in Peewee, here is a base class that you can use as a starting point:</p> 
<pre>from peewee import *
class ConflictDetectedException(Exception): pass
class BaseVersionedModel(Model):
    version = IntegerField(default=1, index=True)
    def save_optimistic(self):
        if not self.id:
            # This is a new record, so the default logic is to perform an
            # INSERT. Ideally your model would also have a unique
            # constraint that made it impossible for two INSERTs to happen
            # at the same time.
            return self.save()
        # Update any data that has changed and bump the version counter.
        field_data = dict(self.__data__)
        current_version = field_data.pop('version', 1)
        self._populate_unsaved_relations(field_data)
        field_data = self._prune_fields(field_data, self.dirty_fields)
        if not field_data:
            raise ValueError('No changes have been made.')
        ModelClass = type(self)
        field_data['version'] = ModelClass.version + 1  # Atomic increment.
        query = ModelClass.update(**field_data).where(
            (ModelClass.version == current_version) &amp;
            (ModelClass.id == self.id))
        if query.execute() == 0:
            # No rows were updated, indicating another process has saved
            # a new version. How you handle this situation is up to you,
            # but for simplicity I'm just raising an exception.
            raise ConflictDetectedException()
        else:
            # Increment local version to match what is now in the db.
            self.version += 1
            return True
</pre>
<p>Here's an example of how this works. Let's assume we have the following model definition. Note that there's a unique constraint on the username -- this is important as it provides a way to prevent double-inserts.</p> 
<pre>class User(BaseVersionedModel):
    username = CharField(unique=True)
    favorite_animal = CharField()
</pre>
<p>Example:</p> 
<pre>&gt;&gt;&gt; u = User(username='charlie', favorite_animal='cat')
&gt;&gt;&gt; u.save_optimistic()
True
&gt;&gt;&gt; u.version
1
&gt;&gt;&gt; u.save_optimistic()
Traceback (most recent call last):
  File &quot;&lt;stdin&gt;&quot;, line 1, in &lt;module&gt;
  File &quot;x.py&quot;, line 18, in save_optimistic
    raise ValueError('No changes have been made.')
ValueError: No changes have been made.
&gt;&gt;&gt; u.favorite_animal = 'kitten'
&gt;&gt;&gt; u.save_optimistic()
True
# Simulate a separate thread coming in and updating the model.
&gt;&gt;&gt; u2 = User.get(User.username == 'charlie')
&gt;&gt;&gt; u2.favorite_animal = 'macaw'
&gt;&gt;&gt; u2.save_optimistic()
True
# Now, attempt to change and re-save the original instance:
&gt;&gt;&gt; u.favorite_animal = 'little parrot'
&gt;&gt;&gt; u.save_optimistic()
Traceback (most recent call last):
  File &quot;&lt;stdin&gt;&quot;, line 1, in &lt;module&gt;
  File &quot;x.py&quot;, line 30, in save_optimistic
    raise ConflictDetectedException()
ConflictDetectedException: current version is out of sync
</pre>
<h3>Top object per group</h3>
<p>These examples describe several ways to query the single top item per group. For a thorough discuss of various techniques, check out my blog post Querying the top item by group with Peewee ORM &lt;https://charlesleifer.com/blog/techniques-for-querying-lists-of-objects-and-determining-the-top-related-item/&gt;. If you are interested in the more general problem of querying the top <i>N</i> items, see the section below Top N objects per group.</p>
<p>In these examples we will use the <i>User</i> and <i>Tweet</i> models to find each user and their most-recent tweet.</p>
<p>The most efficient method I found in my testing uses the <b>MAX()</b> aggregate function.</p>
<p>We will perform the aggregation in a non-correlated subquery, so we can be confident this method will be performant. The idea is that we will select the posts, grouped by their author, whose timestamp is equal to the max observed timestamp for that user.</p> 
<pre># When referencing a table multiple times, we'll call Model.alias() to create
# a secondary reference to the table.
TweetAlias = Tweet.alias()
# Create a subquery that will calculate the maximum Tweet created_date for each
# user.
subquery = (TweetAlias
            .select(
                TweetAlias.user,
                fn.MAX(TweetAlias.created_date).alias('max_ts'))
            .group_by(TweetAlias.user)
            .alias('tweet_max_subquery'))
# Query for tweets and join using the subquery to match the tweet's user
# and created_date.
query = (Tweet
         .select(Tweet, User)
         .join(User)
         .switch(Tweet)
         .join(subquery, on=(
             (Tweet.created_date == subquery.c.max_ts) &amp;
             (Tweet.user == subquery.c.user_id))))
</pre>
<p>SQLite and MySQL are a bit more lax and permit grouping by a subset of the columns that are selected. This means we can do away with the subquery and express it quite concisely:</p> 
<pre>query = (Tweet
         .select(Tweet, User)
         .join(User)
         .group_by(Tweet.user)
         .having(Tweet.created_date == fn.MAX(Tweet.created_date)))
</pre>
<h3>Top N objects per group</h3>
<p>These examples describe several ways to query the top <i>N</i> items per group reasonably efficiently. For a thorough discussion of various techniques, check out my blog post Querying the top N objects per group with Peewee ORM &lt;https://charlesleifer.com/blog/querying-the-top-n-objects-per-group-with-peewee-orm/&gt;.</p>
<p>In these examples we will use the <i>User</i> and <i>Tweet</i> models to find each user and their three most-recent tweets.</p> <h3>Postgres lateral joins</h3>
<p>Lateral joins &lt;http://blog.heapanalytics.com/postgresqls-powerful-new-join-type-lateral/&gt; are a neat Postgres feature that allow reasonably efficient correlated subqueries. They are often described as SQL <b>for each</b> loops.</p>
<p>The desired SQL is:</p> 
<pre>SELECT * FROM
  (SELECT id, username FROM user) AS uq
   LEFT JOIN LATERAL
  (SELECT message, created_date
   FROM tweet
   WHERE (user_id = uq.id)
   ORDER BY created_date DESC LIMIT 3)
  AS pq ON true
</pre>
<p>To accomplish this with peewee is quite straightforward:</p> 
<pre>subq = (Tweet
        .select(Tweet.message, Tweet.created_date)
        .where(Tweet.user == User.id)
        .order_by(Tweet.created_date.desc())
        .limit(3))
query = (User
         .select(User, subq.c.content, subq.c.created_date)
         .join(subq, JOIN.LEFT_LATERAL)
         .order_by(User.username, subq.c.created_date.desc()))
# We queried from the &quot;perspective&quot; of user, so the rows are User instances
# with the addition of a &quot;content&quot; and &quot;created_date&quot; attribute for each of
# the (up-to) 3 most-recent tweets for each user.
for row in query:
    print(row.username, row.content, row.created_date)
</pre>
<p>To implement an equivalent query from the &quot;perspective&quot; of the Tweet model, we can instead write:</p> 
<pre># subq is the same as the above example.
subq = (Tweet
        .select(Tweet.message, Tweet.created_date)
        .where(Tweet.user == User.id)
        .order_by(Tweet.created_date.desc())
        .limit(3))
query = (Tweet
         .select(User.username, subq.c.content, subq.c.created_date)
         .from_(User)
         .join(subq, JOIN.LEFT_LATERAL)
         .order_by(User.username, subq.c.created_date.desc()))
# Each row is a &quot;tweet&quot; instance with an additional &quot;username&quot; attribute.
# This will print the (up-to) 3 most-recent tweets from each user.
for tweet in query:
    print(tweet.username, tweet.content, tweet.created_date)
</pre>
<h3>Window functions</h3>
<p>Window functions &lt;http://www.postgresql.org/docs/9.1/static/tutorial-window.html&gt;, which are supported by peewee, provide scalable, efficient performance.</p>
<p>The desired SQL is:</p> 
<pre>SELECT subq.message, subq.username
FROM (
    SELECT
        t2.message,
        t3.username,
        RANK() OVER (
            PARTITION BY t2.user_id
            ORDER BY t2.created_date DESC
        ) AS rnk
    FROM tweet AS t2
    INNER JOIN user AS t3 ON (t2.user_id = t3.id)
) AS subq
WHERE (subq.rnk &lt;= 3)
</pre>
<p>To accomplish this with peewee, we will wrap the ranked Tweets in an outer query that performs the filtering.</p> 
<pre>TweetAlias = Tweet.alias()
# The subquery will select the relevant data from the Tweet and
# User table, as well as ranking the tweets by user from newest
# to oldest.
subquery = (TweetAlias
            .select(
                TweetAlias.message,
                User.username,
                fn.RANK().over(
                    partition_by=[TweetAlias.user],
                    order_by=[TweetAlias.created_date.desc()]).alias('rnk'))
            .join(User, on=(TweetAlias.user == User.id))
            .alias('subq'))
# Since we can't filter on the rank, we are wrapping it in a query
# and performing the filtering in the outer query.
query = (Tweet
         .select(subquery.c.message, subquery.c.username)
         .from_(subquery)
         .where(subquery.c.rnk &lt;= 3))
</pre>
<h3>Other methods</h3>
<p>If you're not using Postgres, then unfortunately you're left with options that exhibit less-than-ideal performance. For a more complete overview of common methods, check out this blog post &lt;https://charlesleifer.com/blog/querying-the-top-n-objects-per-group-with-peewee-orm/&gt;. Below I will summarize the approaches and the corresponding SQL.</p>
<p>Using <b>COUNT</b>, we can get all tweets where there exist less than <i>N</i> tweets with more recent timestamps:</p> 
<pre>TweetAlias = Tweet.alias()
# Create a correlated subquery that calculates the number of
# tweets with a higher (newer) timestamp than the tweet we're
# looking at in the outer query.
subquery = (TweetAlias
            .select(fn.COUNT(TweetAlias.id))
            .where(
                (TweetAlias.created_date &gt;= Tweet.created_date) &amp;
                (TweetAlias.user == Tweet.user)))
# Wrap the subquery and filter on the count.
query = (Tweet
         .select(Tweet, User)
         .join(User)
         .where(subquery &lt;= 3))
</pre>
<p>We can achieve similar results by doing a self-join and performing the filtering in the <b>HAVING</b> clause:</p> 
<pre>TweetAlias = Tweet.alias()
# Use a self-join and join predicates to count the number of
# newer tweets.
query = (Tweet
         .select(Tweet.id, Tweet.message, Tweet.user, User.username)
         .join(User)
         .switch(Tweet)
         .join(TweetAlias, on=(
             (TweetAlias.user == Tweet.user) &amp;
             (TweetAlias.created_date &gt;= Tweet.created_date)))
         .group_by(Tweet.id, Tweet.content, Tweet.user, User.username)
         .having(fn.COUNT(Tweet.id) &lt;= 3))
</pre>
<p>The last example uses a <b>LIMIT</b> clause in a correlated subquery.</p> 
<pre>TweetAlias = Tweet.alias()
# The subquery here will calculate, for the user who created the
# tweet in the outer loop, the three newest tweets. The expression
# will evaluate to `True` if the outer-loop tweet is in the set of
# tweets represented by the inner query.
query = (Tweet
         .select(Tweet, User)
         .join(User)
         .where(Tweet.id &lt;&lt; (
             TweetAlias
             .select(TweetAlias.id)
             .where(TweetAlias.user == Tweet.user)
             .order_by(TweetAlias.created_date.desc())
             .limit(3))))
</pre>
<h3>Writing custom functions with SQLite</h3>
<p>SQLite is very easy to extend with custom functions written in Python, that are then callable from your SQL statements. By using the <b>SqliteExtDatabase</b> and the <b>func()</b> decorator, you can very easily define your own functions.</p>
<p>Here is an example function that generates a hashed version of a user-supplied password. We can also use this to implement <b>login</b> functionality for matching a user and password.</p> 
<pre>from hashlib import sha1
from random import random
from playhouse.sqlite_ext import SqliteExtDatabase
db = SqliteExtDatabase('my-blog.db')
def get_hexdigest(salt, raw_password):
    data = salt + raw_password
    return sha1(data.encode('utf8')).hexdigest()
@db.func()
def make_password(raw_password):
    salt = get_hexdigest(str(random()), str(random()))[:5]
    hsh = get_hexdigest(salt, raw_password)
    return '%s$%s' % (salt, hsh)
@db.func()
def check_password(raw_password, enc_password):
    salt, hsh = enc_password.split('$', 1)
    return hsh == get_hexdigest(salt, raw_password)
</pre>
<p>Here is how you can use the function to add a new user, storing a hashed password:</p> 
<pre>query = User.insert(
    username='charlie',
    password=fn.make_password('testing')).execute()
</pre>
<p>If we retrieve the user from the database, the password that's stored is hashed and salted:</p> 
<pre>&gt;&gt;&gt; user = User.get(User.username == 'charlie')
&gt;&gt;&gt; print(user.password)
b76fa$88be1adcde66a1ac16054bc17c8a297523170949
</pre>
<p>To implement <b>login</b>-type functionality, you could write something like this:</p> 
<pre>def login(username, password):
    try:
        return (User
                .select()
                .where(
                    (User.username == username) &amp;
                    (fn.check_password(password, User.password) == True))
                .get())
    except User.DoesNotExist:
        # Incorrect username and/or password.
        return False
</pre>
<h3>Date math</h3>
<p>Each of the databases supported by Peewee implement their own set of functions and semantics for date/time arithmetic.</p>
<p>This section will provide a short scenario and example code demonstrating how you might utilize Peewee to do dynamic date manipulation in SQL.</p>
<p>Scenario: we need to run certain tasks every <i>X</i> seconds, and both the task intervals and the task themselves are defined in the database. We need to write some code that will tell us which tasks we should run at a given time:</p> 
<pre>class Schedule(Model):
    interval = IntegerField()  # Run this schedule every X seconds.
class Task(Model):
    schedule = ForeignKeyField(Schedule, backref='tasks')
    command = TextField()  # Run this command.
    last_run = DateTimeField()  # When was this run last?
</pre>
<p>Our logic will essentially boil down to:</p> 
<pre># e.g., if the task was last run at 12:00:05, and the associated interval
# is 10 seconds, the next occurrence should be 12:00:15. So we check
# whether the current time (now) is 12:00:15 or later.
now &gt;= task.last_run + schedule.interval
</pre>
<p>So we can write the following code:</p> 
<pre>next_occurrence = something  # ??? how do we define this ???
# We can express the current time as a Python datetime value, or we could
# alternatively use the appropriate SQL function/name.
now = Value(datetime.datetime.now())  # Or SQL('current_timestamp'), e.g.
query = (Task
         .select(Task, Schedule)
         .join(Schedule)
         .where(now &gt;= next_occurrence))
</pre>
<p>For Postgresql we will multiple a static 1-second interval to calculate the offsets dynamically:</p> 
<pre>second = SQL(&quot;INTERVAL '1 second'&quot;)
next_occurrence = Task.last_run + (Schedule.interval * second)
</pre>
<p>For MySQL we can reference the schedule's interval directly:</p> 
<pre>from peewee import NodeList  # Needed to construct sql entity.
interval = NodeList((SQL('INTERVAL'), Schedule.interval, SQL('SECOND')))
next_occurrence = fn.date_add(Task.last_run, interval)
</pre>
<p>For SQLite, things are slightly tricky because SQLite does not have a dedicated datetime type. So for SQLite, we convert to a unix timestamp, add the schedule seconds, then convert back to a comparable datetime representation:</p> 
<pre>next_ts = fn.strftime('%s', Task.last_run) + Schedule.interval
next_occurrence = fn.datetime(next_ts, 'unixepoch')
</pre>
<h3>Changes in 3.0</h3>
<p>This document describes changes to be aware of when switching from 2.x to 3.x.</p> <h3>Backwards-incompatible</h3>
<p>I tried to keep changes backwards-compatible as much as possible. In some places, APIs that have changed will trigger a <b>DeprecationWarning</b>.</p> <h3>Database</h3> <ul> <li><b>get_conn()</b> has changed to <b>Database.connection()</b></li> <li><b>get_cursor()</b> has changed to <b>Database.cursor()</b></li> <li><b>execution_context()</b> is replaced by simply using the database instance as a context-manager.</li> <li>For a connection context <i>without</i> a transaction, use <b>Database.connection_context()</b>.</li> <li><b>Database.create_tables()</b> and <b>Database.drop_tables()</b>, as well as <b>Model.create_table()</b> and <b>Model.drop_table()</b> all default to <b>safe=True</b> (<b>create_table</b> will create if not exists, <b>drop_table</b> will drop if exists).</li> <li><b>connect_kwargs</b> attribute has been renamed to <b>connect_params</b></li> <li>initialization parameter for custom field-type definitions has changed from <b>fields</b> to <b>field_types</b>.</li>
</ul><h3>Model Meta options</h3> <ul> <li><b>db_table</b> has changed to <b>table_name</b></li> <li><b>db_table_func</b> has changed to <b>table_function</b></li> <li><b>order_by</b> has been removed (used for specifying a default ordering to be applied to SELECT queries).</li> <li><b>validate_backrefs</b> has been removed. Back-references are no longer validated.</li>
</ul><h3>Models</h3> <ul> <li><b>BaseModel</b> has been renamed to <b>ModelBase</b></li> <li>Accessing raw model data is now done using <b>__data__</b> instead of <b>_data</b></li> <li>The <b>_prepare_instance()</b> Model method has been removed.</li> <li>The <b>sqlall()</b> method, which output the DDL statements to generate a model and its associated indexes, has been removed.</li>
</ul><h3>Fields</h3> <ul> <li><b>db_column</b> has changed to <b>column_name</b></li> <li><b>db_field</b> class attribute changed to <b>field_type</b> (used if you are implementing custom field subclasses)</li> <li><b>model_class</b> attribute has changed to <b>model</b></li> <li><b>PrimaryKeyField</b> has been renamed to <b>AutoField</b></li> <li><b>ForeignKeyField</b> constructor has the following changes:</li>
</ul> <ul> <li><b>rel_model</b> has changed to <b>model</b></li> <li><b>to_field</b> has changed to <b>field</b></li> <li><b>related_name</b> has changed to <b>backref</b></li>
</ul>
<ul> <li><b>ManyToManyField</b> is now included in the main <b>peewee.py</b> module</li> <li>Removed the extension fields <b>PasswordField</b>, <b>PickledField</b> and <b>AESEncryptedField</b>.</li>
</ul><h3>Querying</h3>
<p><b>JOIN_INNER</b>, <b>JOIN_LEFT_OUTER</b>, etc are now <b>JOIN.INNER</b>, <b>JOIN.LEFT_OUTER</b>, etc.</p>
<p>The C extension that contained implementations of the query result wrappers has been removed.</p>
<p>Additionally, <b>Select.aggregate_rows()</b> has been removed. This helper was used to de-duplicate left-join queries to give the appearance of efficiency when iterating a model and its relations. In practice, the complexity of the code and its somewhat limited usefulness convinced me to scrap it. You can instead use <b>prefetch()</b> to achieve the same result.</p> <ul> <li><b>Select</b> query attribute <b>_select</b> has changed to <b>_returning</b></li> <li>The <b>naive()</b> method is now <b>objects()</b>, which defaults to using the model class as the constructor, but accepts any callable to use as an alternate constructor.</li> <li>The <b>annotate()</b> query method is no longer supported.</li>
</ul><p>The <b>Case()</b> helper has moved from the <b>playhouse.shortcuts</b> module into the main peewee module.</p>
<p>The <b>cast()</b> method is no longer a function, but instead is a method on all column-like objects.</p>
<p>The <b>InsertQuery.return_id_list()</b> method has been replaced by a more general pattern of using <b>_WriteQuery.returning()</b>.</p>
<p>The <b>InsertQuery.upsert()</b> method has been replaced by the more general and flexible <b>Insert.on_conflict()</b> method.</p>
<p>When using <b>prefetch()</b>, the collected instances will be stored in the same attribute as the foreign-key's <b>backref</b>. Previously, you would access joined instances using <b>(backref)_prefetch</b>.</p>
<p>The <b>SQL</b> object, used to create a composable a SQL string, now expects the second parameter to be a list/tuple of parameters.</p> <h3>Removed Extensions</h3>
<p>The following extensions are no longer included in the <b>playhouse</b>:</p> <ul> <li><b>berkeleydb</b></li> <li><b>csv_utils</b></li> <li><b>djpeewee</b></li> <li><b>gfk</b></li> <li><b>kv</b></li> <li><b>pskel</b></li> <li><b>read_slave</b></li>
</ul><h3>SQLite Extension</h3>
<p>The SQLite extension module's <b>VirtualModel</b> class accepts slightly different <b>Meta</b> options:</p> <ul> <li><b>arguments</b> - used to specify arbitrary arguments appended after any columns being defined on the virtual table. Should be a list of strings.</li> <li><b>extension_module</b> (unchanged)</li> <li><b>options</b> (replaces <b>extension_options</b>) - arbitrary options for the virtual table that appear after columns and <b>arguments</b>.</li> <li><b>prefix_arguments</b> - a list of strings that should appear before any arguments or columns in the virtual table declaration.</li>
</ul><p>So, when declaring a model for a virtual table, it will be constructed roughly like this:</p> 
<pre>CREATE VIRTUAL TABLE &quot;table name&quot; USING extension_module (
    prefix arguments,
    field definitions,
    arguments,
    options)
</pre>
<h3>Postgresql Extension</h3>
<p>The <i>PostgresqlExtDatabase</i> no longer registers the <i>hstore</i> extension by default. To use the <i>hstore</i> extension in 3.0 and onwards, pass <i>register_hstore=True</i> when initializing the database object.</p> <h3>Signals Extension</h3>
<p>The <b>post_init</b> signal has been removed.</p> <h3>New stuff</h3>
<p>The query-builder has been rewritten from the ground-up to be more flexible and powerful. There is now a generic, lower-level API for constructing queries.</p> <h3>SQLite</h3>
<p>Many SQLite-specific features have been moved from the <b>playhouse.sqlite_ext</b> module into <b>peewee</b>, such as:</p> <ul> <li>User-defined functions, aggregates, collations, and table-functions.</li> <li>Loading extensions.</li> <li>Specifying pragmas.</li>
</ul><p>See the &quot;Using SQLite&quot; section and &quot;SQLite extensions&quot; documents for more details.</p> <h3>SQLite Extension</h3>
<p>The virtual-table implementation from sqlite-vtfunc &lt;https://github.com/coleifer/sqlite-vtfunc&gt; has been folded into the peewee codebase.</p> <ul> <li>Support for SQLite online backup API.</li> <li>Murmurhash implementation has been corrected.</li> <li>Couple small quirks in the BM25 ranking code have been addressed.</li> <li>Numerous user-defined functions for hashing and ranking are now included.</li> <li><b>BloomFilter</b> implementation.</li> <li>Incremental <b>Blob</b> I/O support.</li> <li>Support for update, commit and rollback hooks.</li> <li><b>LSMTable</b> implementation to support the lsm1 extension.</li>
</ul><h2>NOTE</h2>
<p>If you find any bugs, odd behavior, or have an idea for a new feature please don't hesitate to open an issue &lt;https://github.com/coleifer/peewee/issues?state=open&gt; on GitHub or contact me &lt;https://charlesleifer.com/contact/&gt;.</p> <ul> <li>Index</li> <li>Module Index</li> <li>Search Page</li>
</ul><h2>Author</h2>
<p>charles leifer</p> <h2>Copyright</h2>
<p>charles leifer</p>
