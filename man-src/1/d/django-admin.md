---

title: "django-admin(1)"
name: "django-admin"
section: "1"
letter: "d"
url: "/docs/linux/man/1-django-admin/"
description: "django-admin – Utility script for the Django web framework"
---

<p>django-admin – Utility script for the Django web framework</p>
<p><b>django-admin</b> is Django's command-line utility for administrative tasks. This document outlines all it can do.</p>
<p>In addition, <b>manage.py</b> is automatically created in each Django project. It does the same thing as <b>django-admin</b> but also sets the <i>DJANGO_SETTINGS_MODULE</i> environment variable so that it points to your project's <b>settings.py</b> file.</p>
<p>The <b>django-admin</b> script should be on your system path if you installed Django via <b>pip</b>. If it's not in your path, ensure you have your virtual environment activated.</p>
<p>Generally, when working on a single Django project, it's easier to use <b>manage.py</b> than <b>django-admin</b>. If you need to switch between multiple Django settings files, use <b>django-admin</b> with <i>DJANGO_SETTINGS_MODULE</i> or the <i>--settings</i> command line option.</p>
<p>The command-line examples throughout this document use <b>django-admin</b> to be consistent, but any example can use <b>manage.py</b> or <b>python -m django</b> just as well.</p> <h2>USAGE</h2> 
<pre>$ django-admin &lt;command&gt; [options]
$ manage.py &lt;command&gt; [options]
$ python -m django &lt;command&gt; [options]
</pre>
<p><b>command</b> should be one of the commands listed in this document. <b>options</b>, which is optional, should be zero or more of the options available for the given command.</p> <h3>Getting runtime help</h3> <dl> 
<dt><b>django-admin help</b></dt> 

</dl><p>Run <b>django-admin help</b> to display usage information and a list of the commands provided by each application.</p>
<p>Run <b>django-admin help --commands</b> to display a list of all available commands.</p>
<p>Run <b>django-admin help &lt;command&gt;</b> to display a description of the given command and a list of its available options.</p> <h3>App names</h3>
<p>Many commands take a list of &quot;app names.&quot; An &quot;app name&quot; is the basename of the package containing your models. For example, if your <i>INSTALLED_APPS</i> contains the string <b>'mysite.blog'</b>, the app name is <b>blog</b>.</p> <h3>Determining the version</h3> <dl> 
<dt><b>django-admin version</b></dt> 

</dl><p>Run <b>django-admin version</b> to display the current Django version.</p>
<p>The output follows the schema described in <i>PEP 440</i>:</p> 
<pre>1.4.dev17026
1.4a1
1.4
</pre>
<h3>Displaying debug output</h3>
<p>Use <i>--verbosity</i>, where it is supported, to specify the amount of notification and debug information that <b>django-admin</b> prints to the console.</p> <h2>AVAILABLE COMMANDS</h2> <h3><b>check</b></h3> <dl> 
<dt><b>django-admin check [app_label [app_label ...]]</b></dt> 

</dl><p>Uses the <i>system check framework</i> to inspect the entire Django project for common problems.</p>
<p>By default, all apps will be checked. You can check a subset of apps by providing a list of app labels as arguments:</p> 
<pre>django-admin check auth admin myapp
</pre>
<dl> 
<dt><b>--tag TAGS, -t TAGS</b></dt> 

</dl><p>The system check framework performs many different types of checks that are <i>categorized with tags</i>. You can use these tags to restrict the checks performed to just those in a particular category. For example, to perform only models and compatibility checks, run:</p> 
<pre>django-admin check --tag models --tag compatibility
</pre>
<dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database to run checks requiring database access:</p> 
<pre>django-admin check --database default --database other
</pre>
<p>By default, these checks will not be run.</p> <dl> 
<dt><b>--list-tags</b></dt> 

</dl><p>Lists all available tags.</p> <dl> 
<dt><b>--deploy</b></dt> 

</dl><p>Activates some additional checks that are only relevant in a deployment setting.</p>
<p>You can use this option in your local development environment, but since your local development settings module may not have many of your production settings, you will probably want to point the <b>check</b> command at a different settings module, either by setting the <i>DJANGO_SETTINGS_MODULE</i> environment variable, or by passing the <b>--settings</b> option:</p> 
<pre>django-admin check --deploy --settings=production_settings
</pre>
<p>Or you could run it directly on a production or staging deployment to verify that the correct settings are in use (omitting <b>--settings</b>). You could even make it part of your integration test suite.</p> <dl> 
<dt><b>--fail-level {CRITICAL,ERROR,WARNING,INFO,DEBUG}</b></dt> 

</dl><p>Specifies the message level that will cause the command to exit with a non-zero status. Default is <b>ERROR</b>.</p> <h3><b>compilemessages</b></h3> <dl> 
<dt><b>django-admin compilemessages</b></dt> 

</dl><p>Compiles <b>.po</b> files created by <i>makemessages</i> to <b>.mo</b> files for use with the built-in gettext support. See <i>Internationalization and localization</i>.</p> <dl> 
<dt><b>--locale LOCALE, -l LOCALE</b></dt> 

</dl><p>Specifies the locale(s) to process. If not provided, all locales are processed.</p> <dl> 
<dt><b>--exclude EXCLUDE, -x EXCLUDE</b></dt> 

</dl><p>Specifies the locale(s) to exclude from processing. If not provided, no locales are excluded.</p> <dl> 
<dt><b>--use-fuzzy, -f</b></dt> 

</dl><p>Includes <i>fuzzy translations</i> into compiled files.</p>
<p>Example usage:</p> 
<pre>django-admin compilemessages --locale=pt_BR
django-admin compilemessages --locale=pt_BR --locale=fr -f
django-admin compilemessages -l pt_BR
django-admin compilemessages -l pt_BR -l fr --use-fuzzy
django-admin compilemessages --exclude=pt_BR
django-admin compilemessages --exclude=pt_BR --exclude=fr
django-admin compilemessages -x pt_BR
django-admin compilemessages -x pt_BR -x fr
</pre>
<dl> 
<dt><b>--ignore PATTERN, -i PATTERN</b></dt> 

</dl><p>Ignores directories matching the given <i>glob</i>-style pattern. Use multiple times to ignore more.</p>
<p>Example usage:</p> 
<pre>django-admin compilemessages --ignore=cache --ignore=outdated/*/locale
</pre>
<h3><b>createcachetable</b></h3> <dl> 
<dt><b>django-admin createcachetable</b></dt> 

</dl><p>Creates the cache tables for use with the database cache backend using the information from your settings file. See <i>Django's cache framework</i> for more information.</p> <dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database in which the cache table(s) will be created. Defaults to <b>default</b>.</p> <dl> 
<dt><b>--dry-run</b></dt> 

</dl><p>Prints the SQL that would be run without actually running it, so you can customize it or use the migrations framework.</p> <h3><b>dbshell</b></h3> <dl> 
<dt><b>django-admin dbshell</b></dt> 

</dl><p>Runs the command-line client for the database engine specified in your <i>ENGINE</i> setting, with the connection parameters specified in your <i>USER</i>, <i>PASSWORD</i>, etc., settings.</p> <ul> <li>For PostgreSQL, this runs the <b>psql</b> command-line client.</li> <li>For MySQL, this runs the <b>mysql</b> command-line client.</li> <li>For SQLite, this runs the <b>sqlite3</b> command-line client.</li> <li>For Oracle, this runs the <b>sqlplus</b> command-line client.</li>
</ul><p>This command assumes the programs are on your <b>PATH</b> so that a call to the program name (<b>psql</b>, <b>mysql</b>, <b>sqlite3</b>, <b>sqlplus</b>) will find the program in the right place. There's no way to specify the location of the program manually.</p> <dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database onto which to open a shell. Defaults to <b>default</b>.</p> <dl> 
<dt><b>-- ARGUMENTS</b></dt> 

</dl><p>Any arguments following a <b>--</b> divider will be passed on to the underlying command-line client. For example, with PostgreSQL you can use the <b>psql</b> command's <b>-c</b> flag to execute a raw SQL query directly:</p> 
<pre>$ django-admin dbshell -- -c 'select current_user'
 current_user
--------------
 postgres
(1 row)
</pre>
<p>On MySQL/MariaDB, you can do this with the <b>mysql</b> command's <b>-e</b> flag:</p> 
<pre>$ django-admin dbshell -- -e &quot;select user()&quot;
+----------------------+
| user()               |
+----------------------+
| djangonaut@localhost |
+----------------------+
</pre>
<p><b>NOTE:</b></p> <p>Be aware that not all options set in the <i>OPTIONS</i> part of your database configuration in <i>DATABASES</i> are passed to the command-line client, e.g. <b>'isolation_level'</b>.</p><h3><b>diffsettings</b></h3> <dl> 
<dt><b>django-admin diffsettings</b></dt> 

</dl><p>Displays differences between the current settings file and Django's default settings (or another settings file specified by <i>--default</i>).</p>
<p>Settings that don't appear in the defaults are followed by <b>&quot;###&quot;</b>. For example, the default settings don't define <i>ROOT_URLCONF</i>, so <i>ROOT_URLCONF</i> is followed by <b>&quot;###&quot;</b> in the output of <b>diffsettings</b>.</p> <dl> 
<dt><b>--all</b></dt> 

</dl><p>Displays all settings, even if they have Django's default value. Such settings are prefixed by <b>&quot;###&quot;</b>.</p> <dl> 
<dt><b>--default MODULE</b></dt> 

</dl><p>The settings module to compare the current settings against. Leave empty to compare against Django's default settings.</p> <dl> 
<dt><b>--output {hash,unified}</b></dt> 

</dl><p>Specifies the output format. Available values are <b>hash</b> and <b>unified</b>. <b>hash</b> is the default mode that displays the output that's described above. <b>unified</b> displays the output similar to <b>diff -u</b>. Default settings are prefixed with a minus sign, followed by the changed setting prefixed with a plus sign.</p> <h3><b>dumpdata</b></h3> <dl> 
<dt><b>django-admin dumpdata [app_label[.ModelName] [app_label[.ModelName] ...]]</b></dt> 

</dl><p>Outputs to standard output all data in the database associated with the named application(s).</p>
<p>If no application name is provided, all installed applications will be dumped.</p>
<p>The output of <b>dumpdata</b> can be used as input for <i>loaddata</i>.</p>
<p>When result of <b>dumpdata</b> is saved as a file, it can serve as a <i>fixture</i> for <i>tests</i> or as an <i>initial data</i>.</p>
<p>Note that <b>dumpdata</b> uses the default manager on the model for selecting the records to dump. If you're using a <i>custom manager</i> as the default manager and it filters some of the available records, not all of the objects will be dumped.</p> <dl> 
<dt><b>--all, -a</b></dt> 

</dl><p>Uses Django's base manager, dumping records which might otherwise be filtered or modified by a custom manager.</p> <dl> 
<dt><b>--format FORMAT</b></dt> 

</dl><p>Specifies the serialization format of the output. Defaults to JSON. Supported formats are listed in <i>Serialization formats</i>.</p> <dl> 
<dt><b>--indent INDENT</b></dt> 

</dl><p>Specifies the number of indentation spaces to use in the output. Defaults to <b>None</b> which displays all data on single line.</p> <dl> 
<dt><b>--exclude EXCLUDE, -e EXCLUDE</b></dt> 

</dl><p>Prevents specific applications or models (specified in the form of <b>app_label.ModelName</b>) from being dumped. If you specify a model name, then only that model will be excluded, rather than the entire application. You can also mix application names and model names.</p>
<p>If you want to exclude multiple applications, pass <b>--exclude</b> more than once:</p> 
<pre>django-admin dumpdata --exclude=auth --exclude=contenttypes
</pre>
<dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database from which data will be dumped. Defaults to <b>default</b>.</p> <dl> 
<dt><b>--natural-foreign</b></dt> 

</dl><p>Uses the <b>natural_key()</b> model method to serialize any foreign key and many-to-many relationship to objects of the type that defines the method. If you're dumping <b>contrib.auth</b> <b>Permission</b> objects or <b>contrib.contenttypes</b> <b>ContentType</b> objects, you should probably use this flag. See the <i>natural keys</i> documentation for more details on this and the next option.</p> <dl> 
<dt><b>--natural-primary</b></dt> 

</dl><p>Omits the primary key in the serialized data of this object since it can be calculated during deserialization.</p> <dl> 
<dt><b>--pks PRIMARY_KEYS</b></dt> 

</dl><p>Outputs only the objects specified by a comma separated list of primary keys. This is only available when dumping one model. By default, all the records of the model are output.</p> <dl> 
<dt><b>--output OUTPUT, -o OUTPUT</b></dt> 

</dl><p>Specifies a file to write the serialized data to. By default, the data goes to standard output.</p>
<p>When this option is set and <b>--verbosity</b> is greater than 0 (the default), a progress bar is shown in the terminal.</p> <h3>Fixtures compression</h3>
<p>The output file can be compressed with one of the <b>bz2</b>, <b>gz</b>, <b>lzma</b>, or <b>xz</b> formats by ending the filename with the corresponding extension. For example, to output the data as a compressed JSON file:</p> 
<pre>django-admin dumpdata -o mydata.json.gz
</pre>
<h3><b>flush</b></h3> <dl> 
<dt><b>django-admin flush</b></dt> 

</dl><p>Removes all data from the database and re-executes any post-synchronization handlers. The table of which migrations have been applied is not cleared.</p>
<p>If you would rather start from an empty database and rerun all migrations, you should drop and recreate the database and then run <i>migrate</i> instead.</p> <dl> 
<dt><b>--noinput, --no-input</b></dt> 

</dl><p>Suppresses all user prompts.</p> <dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database to flush. Defaults to <b>default</b>.</p> <h3><b>inspectdb</b></h3> <dl> 
<dt><b>django-admin inspectdb [table [table ...]]</b></dt> 

</dl><p>Introspects the database tables in the database pointed-to by the <i>NAME</i> setting and outputs a Django model module (a <b>models.py</b> file) to standard output.</p>
<p>You may choose what tables or views to inspect by passing their names as arguments. If no arguments are provided, models are created for views only if the <i>--include-views</i> option is used. Models for partition tables are created on PostgreSQL if the <i>--include-partitions</i> option is used.</p>
<p>Use this if you have a legacy database with which you'd like to use Django. The script will inspect the database and create a model for each table within it.</p>
<p>As you might expect, the created models will have an attribute for every field in the table. Note that <b>inspectdb</b> has a few special cases in its field-name output:</p> <ul> <li>If <b>inspectdb</b> cannot map a column's type to a model field type, it'll use <b>TextField</b> and will insert the Python comment <b>'This field type is a guess.'</b> next to the field in the generated model. The recognized fields may depend on apps listed in <i>INSTALLED_APPS</i>. For example, <i>django.contrib.postgres</i> adds recognition for several PostgreSQL-specific field types.</li> <li>If the database column name is a Python reserved word (such as <b>'pass'</b>, <b>'class'</b> or <b>'for'</b>), <b>inspectdb</b> will append <b>'_field'</b> to the attribute name. For example, if a table has a column <b>'for'</b>, the generated model will have a field <b>'for_field'</b>, with the <b>db_column</b> attribute set to <b>'for'</b>. <b>inspectdb</b> will insert the Python comment <b>'Field renamed because it was a Python reserved word.'</b> next to the field.</li>
</ul><p>This feature is meant as a shortcut, not as definitive model generation. After you run it, you'll want to look over the generated models yourself to make customizations. In particular, you'll need to rearrange models' order, so that models that refer to other models are ordered properly.</p>
<p>Django doesn't create database defaults when a <i>default</i> is specified on a model field. Similarly, database defaults aren't translated to model field defaults or detected in any fashion by <b>inspectdb</b>.</p>
<p>By default, <b>inspectdb</b> creates unmanaged models. That is, <b>managed = False</b> in the model's <b>Meta</b> class tells Django not to manage each table's creation, modification, and deletion. If you do want to allow Django to manage the table's lifecycle, you'll need to change the <i>managed</i> option to <b>True</b> (or remove it because <b>True</b> is its default value).</p> <h3>Database-specific notes</h3> <h3>Oracle</h3> <dl> 
<dt>•</dt> 
<dd>Models are created for materialized views if <i>--include-views</i> is used.</dd>
</dl><h3>PostgreSQL</h3> <ul> <li>Models are created for foreign tables.</li> <li>Models are created for materialized views if <i>--include-views</i> is used.</li> <li>Models are created for partition tables if <i>--include-partitions</i> is used.</li>
</ul><dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database to introspect. Defaults to <b>default</b>.</p> <dl> 
<dt><b>--include-partitions</b></dt> 

</dl><p>If this option is provided, models are also created for partitions.</p>
<p>Only support for PostgreSQL is implemented.</p> <dl> 
<dt><b>--include-views</b></dt> 

</dl><p>If this option is provided, models are also created for database views.</p> <h3><b>loaddata</b></h3> <dl> 
<dt><b>django-admin loaddata fixture [fixture ...]</b></dt> 

</dl><p>Searches for and loads the contents of the named <i>fixture</i> into the database.</p> <dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database into which the data will be loaded. Defaults to <b>default</b>.</p> <dl> 
<dt><b>--ignorenonexistent, -i</b></dt> 

</dl><p>Ignores fields and models that may have been removed since the fixture was originally generated.</p> <dl> 
<dt><b>--app APP_LABEL</b></dt> 

</dl><p>Specifies a single app to look for fixtures in rather than looking in all apps.</p> <dl> 
<dt><b>--format FORMAT</b></dt> 

</dl><p>Specifies the <i>serialization format</i> (e.g., <b>json</b> or <b>xml</b>) for fixtures <i>read from stdin</i>.</p> <dl> 
<dt><b>--exclude EXCLUDE, -e EXCLUDE</b></dt> 

</dl><p>Excludes loading the fixtures from the given applications and/or models (in the form of <b>app_label</b> or <b>app_label.ModelName</b>). Use the option multiple times to exclude more than one app or model.</p> <h3>Loading fixtures from <b>stdin</b></h3>
<p>You can use a dash as the fixture name to load input from <b>sys.stdin</b>. For example:</p> 
<pre>django-admin loaddata --format=json -
</pre>
<p>When reading from <b>stdin</b>, the <i>--format</i> option is required to specify the <i>serialization format</i> of the input (e.g., <b>json</b> or <b>xml</b>).</p>
<p>Loading from <b>stdin</b> is useful with standard input and output redirections. For example:</p> 
<pre>django-admin dumpdata --format=json --database=test app_label.ModelName | django-admin loaddata --format=json --database=prod -
</pre>
<p>The <i>dumpdata</i> command can be used to generate input for <b>loaddata</b>.</p>
<p><b>SEE ALSO:</b></p> <p>For more detail about fixtures see the <i>Fixtures</i> topic.</p><h3><b>makemessages</b></h3> <dl> 
<dt><b>django-admin makemessages</b></dt> 

</dl><p>Runs over the entire source tree of the current directory and pulls out all strings marked for translation. It creates (or updates) a message file in the conf/locale (in the Django tree) or locale (for project and application) directory. After making changes to the messages files you need to compile them with <i>compilemessages</i> for use with the builtin gettext support. See the <i>i18n documentation</i> for details.</p>
<p>This command doesn't require configured settings. However, when settings aren't configured, the command can't ignore the <i>MEDIA_ROOT</i> and <i>STATIC_ROOT</i> directories or include <i>LOCALE_PATHS</i>.</p> <dl> 
<dt><b>--all, -a</b></dt> 

</dl><p>Updates the message files for all available languages.</p> <dl> 
<dt><b>--extension EXTENSIONS, -e EXTENSIONS</b></dt> 

</dl><p>Specifies a list of file extensions to examine (default: <b>html</b>, <b>txt</b>, <b>py</b> or <b>js</b> if <i>--domain</i> is <b>djangojs</b>).</p>
<p>Example usage:</p> 
<pre>django-admin makemessages --locale=de --extension xhtml
</pre>
<p>Separate multiple extensions with commas or use <b>-e</b> or <b>--extension</b> multiple times:</p> 
<pre>django-admin makemessages --locale=de --extension=html,txt --extension xml
</pre>
<dl> 
<dt><b>--locale LOCALE, -l LOCALE</b></dt> 

</dl><p>Specifies the locale(s) to process.</p> <dl> 
<dt><b>--exclude EXCLUDE, -x EXCLUDE</b></dt> 

</dl><p>Specifies the locale(s) to exclude from processing. If not provided, no locales are excluded.</p>
<p>Example usage:</p> 
<pre>django-admin makemessages --locale=pt_BR
django-admin makemessages --locale=pt_BR --locale=fr
django-admin makemessages -l pt_BR
django-admin makemessages -l pt_BR -l fr
django-admin makemessages --exclude=pt_BR
django-admin makemessages --exclude=pt_BR --exclude=fr
django-admin makemessages -x pt_BR
django-admin makemessages -x pt_BR -x fr
</pre>
<dl> 
<dt><b>--domain DOMAIN, -d DOMAIN</b></dt> 

</dl><p>Specifies the domain of the messages files. Supported options are:</p> <ul> <li><b>django</b> for all <b>*.py</b>, <b>*.html</b> and <b>*.txt</b> files (default)</li> <li><b>djangojs</b> for <b>*.js</b> files</li>
</ul><dl> 
<dt><b>--symlinks, -s</b></dt> 

</dl><p>Follows symlinks to directories when looking for new translation strings.</p>
<p>Example usage:</p> 
<pre>django-admin makemessages --locale=de --symlinks
</pre>
<dl> 
<dt><b>--ignore PATTERN, -i PATTERN</b></dt> 

</dl><p>Ignores files or directories matching the given <i>glob</i>-style pattern. Use multiple times to ignore more.</p>
<p>These patterns are used by default: <b>'CVS'</b>, <b>'.*'</b>, <b>'*~'</b>, <b>'*.pyc'</b>.</p>
<p>Example usage:</p> 
<pre>django-admin makemessages --locale=en_US --ignore=apps/* --ignore=secret/*.html
</pre>
<dl> 
<dt><b>--no-default-ignore</b></dt> 

</dl><p>Disables the default values of <b>--ignore</b>.</p> <dl> 
<dt><b>--no-wrap</b></dt> 

</dl><p>Disables breaking long message lines into several lines in language files.</p> <dl> 
<dt><b>--no-location</b></dt> 

</dl><p>Suppresses writing '<b>#: filename:line</b>’ comment lines in language files. Using this option makes it harder for technically skilled translators to understand each message's context.</p> <dl> 
<dt><b>--add-location [{full,file,never}]</b></dt> 

</dl><p>Controls <b>#: filename:line</b> comment lines in language files. If the option is:</p> <ul> <li><b>full</b> (the default if not given): the lines include both file name and line number.</li> <li><b>file</b>: the line number is omitted.</li> <li><b>never</b>: the lines are suppressed (same as <i>--no-location</i>).</li>
</ul><p>Requires <b>gettext</b> 0.19 or newer.</p> <dl> 
<dt><b>--no-obsolete</b></dt> 

</dl><p>Removes obsolete message strings from the <b>.po</b> files.</p> <dl> 
<dt><b>--keep-pot</b></dt> 

</dl><p>Prevents deleting the temporary <b>.pot</b> files generated before creating the <b>.po</b> file. This is useful for debugging errors which may prevent the final language files from being created.</p>
<p><b>SEE ALSO:</b></p> <p>See <i>Customizing the makemessages command</i> for instructions on how to customize the keywords that <i>makemessages</i> passes to <b>xgettext</b>.</p><h3><b>makemigrations</b></h3> <dl> 
<dt><b>django-admin makemigrations [app_label [app_label ...]]</b></dt> 

</dl><p>Creates new migrations based on the changes detected to your models. Migrations, their relationship with apps and more are covered in depth in <i>the migrations documentation</i>.</p>
<p>Providing one or more app names as arguments will limit the migrations created to the app(s) specified and any dependencies needed (the table at the other end of a <b>ForeignKey</b>, for example).</p>
<p>To add migrations to an app that doesn't have a <b>migrations</b> directory, run <b>makemigrations</b> with the app's <b>app_label</b>.</p> <dl> 
<dt><b>--noinput, --no-input</b></dt> 

</dl><p>Suppresses all user prompts. If a suppressed prompt cannot be resolved automatically, the command will exit with error code 3.</p> <dl> 
<dt><b>--empty</b></dt> 

</dl><p>Outputs an empty migration for the specified apps, for manual editing. This is for advanced users and should not be used unless you are familiar with the migration format, migration operations, and the dependencies between your migrations.</p> <dl> 
<dt><b>--dry-run</b></dt> 

</dl><p>Shows what migrations would be made without actually writing any migrations files to disk. Using this option along with <b>--verbosity 3</b> will also show the complete migrations files that would be written.</p> <dl> 
<dt><b>--merge</b></dt> 

</dl><p>Enables fixing of migration conflicts.</p> <dl> 
<dt><b>--name NAME, -n NAME</b></dt> 

</dl><p>Allows naming the generated migration(s) instead of using a generated name. The name must be a valid Python <i>identifier</i>.</p> <dl> 
<dt><b>--no-header</b></dt> 

</dl><p>Generate migration files without Django version and timestamp header.</p> <dl> 
<dt><b>--check</b></dt> 

</dl><p>Makes <b>makemigrations</b> exit with a non-zero status when model changes without migrations are detected. Implies <b>--dry-run</b>.</p> <dl> 
<dt><b>--scriptable</b></dt> 

</dl><p>Diverts log output and input prompts to <b>stderr</b>, writing only paths of generated migration files to <b>stdout</b>.</p> <dl> 
<dt><b>--update</b></dt> 

</dl><p>Merges model changes into the latest migration and optimize the resulting operations.</p>
<p>The updated migration will have a generated name. In order to preserve the previous name, set it using <b>--name</b>.</p> <h3><b>migrate</b></h3> <dl> 
<dt><b>django-admin migrate [app_label] [migration_name]</b></dt> 

</dl><p>Synchronizes the database state with the current set of models and migrations. Migrations, their relationship with apps and more are covered in depth in <i>the migrations documentation</i>.</p>
<p>The behavior of this command changes depending on the arguments provided:</p> <ul> <li>No arguments: All apps have all of their migrations run.</li> <li><b>&lt;app_label&gt;</b>: The specified app has its migrations run, up to the most recent migration. This may involve running other apps' migrations too, due to dependencies.</li> <li><b>&lt;app_label&gt; &lt;migrationname&gt;</b>: Brings the database schema to a state where the named migration is applied, but no later migrations in the same app are applied. This may involve unapplying migrations if you have previously migrated past the named migration. You can use a prefix of the migration name, e.g. <b>0001</b>, as long as it's unique for the given app name. Use the name <b>zero</b> to migrate all the way back i.e. to revert all applied migrations for an app.</li>
</ul><p><b>WARNING:</b></p> <p>When unapplying migrations, all dependent migrations will also be unapplied, regardless of <b>&lt;app_label&gt;</b>. You can use <b>--plan</b> to check which migrations will be unapplied.</p><dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database to migrate. Defaults to <b>default</b>.</p> <dl> 
<dt><b>--fake</b></dt> 

</dl><p>Marks the migrations up to the target one (following the rules above) as applied, but without actually running the SQL to change your database schema.</p>
<p>This is intended for advanced users to manipulate the current migration state directly if they're manually applying changes; be warned that using <b>--fake</b> runs the risk of putting the migration state table into a state where manual recovery will be needed to make migrations run correctly.</p> <dl> 
<dt><b>--fake-initial</b></dt> 

</dl><p>Allows Django to skip an app's initial migration if all database tables with the names of all models created by all <i>CreateModel</i> operations in that migration already exist. This option is intended for use when first running migrations against a database that preexisted the use of migrations. This option does not, however, check for matching database schema beyond matching table names and so is only safe to use if you are confident that your existing schema matches what is recorded in your initial migration.</p> <dl> 
<dt><b>--plan</b></dt> 

</dl><p>Shows the migration operations that will be performed for the given <b>migrate</b> command.</p> <dl> 
<dt><b>--run-syncdb</b></dt> 

</dl><p>Allows creating tables for apps without migrations. While this isn't recommended, the migrations framework is sometimes too slow on large projects with hundreds of models.</p> <dl> 
<dt><b>--noinput, --no-input</b></dt> 

</dl><p>Suppresses all user prompts. An example prompt is asking about removing stale content types.</p> <dl> 
<dt><b>--check</b></dt> 

</dl><p>Makes <b>migrate</b> exit with a non-zero status when unapplied migrations are detected.</p> <dl> 
<dt><b>--prune</b></dt> 

</dl><p>Deletes nonexistent migrations from the <b>django_migrations</b> table. This is useful when migration files replaced by a squashed migration have been removed. See <i>Squashing migrations</i> for more details.</p> <h3><b>optimizemigration</b></h3> <dl> 
<dt><b>django-admin optimizemigration app_label migration_name</b></dt> 

</dl><p>Optimizes the operations for the named migration and overrides the existing file. If the migration contains functions that must be manually copied, the command creates a new migration file suffixed with <b>_optimized</b> that is meant to replace the named migration.</p> <dl> 
<dt><b>--check</b></dt> 

</dl><p>Makes <b>optimizemigration</b> exit with a non-zero status when a migration can be optimized.</p> <h3><b>runserver</b></h3> <dl> 
<dt><b>django-admin runserver [addrport]</b></dt> 

</dl><p>Starts a lightweight development web server on the local machine. By default, the server runs on port 8000 on the IP address <b>127.0.0.1</b>. You can pass in an IP address and port number explicitly.</p>
<p>If you run this script as a user with normal privileges (recommended), you might not have access to start a port on a low port number. Low port numbers are reserved for the superuser (root).</p>
<p>This server uses the WSGI application object specified by the <i>WSGI_APPLICATION</i> setting.</p>
<p><b>WARNING:</b></p> <p>DO NOT USE THIS SERVER IN A PRODUCTION SETTING.</p><p>This lightweight development server has not gone through security audits or performance tests, hence is unsuitable for production. Making this server able to handle a production environment is outside the scope of Django.</p>
<p>The development server automatically reloads Python code for each request, as needed. You don't need to restart the server for code changes to take effect. However, some actions like adding files don't trigger a restart, so you'll have to restart the server in these cases.</p>
<p>If you're using Linux or MacOS and install both <i>pywatchman</i> and the <i>Watchman</i> service, kernel signals will be used to autoreload the server (rather than polling file modification timestamps each second). This offers better performance on large projects, reduced response time after code changes, more robust change detection, and a reduction in power usage. Django supports <b>pywatchman</b> 1.2.0 and higher.</p> <dl> 
<dt>Large directories with many files may cause performance issues</dt> 
<dd> <p>When using Watchman with a project that includes large non-Python directories like <b>node_modules</b>, it's advisable to ignore this directory for optimal performance. See the <i>watchman documentation</i> for information on how to do this.</p> </dd>
</dl>
<dl> 
<dt>Watchman timeout</dt> 

</dl> <dl> 
<dt><b>DJANGO_WATCHMAN_TIMEOUT</b></dt> 

</dl>
<p>The default timeout of <b>Watchman</b> client is 5 seconds. You can change it by setting the <i>DJANGO_WATCHMAN_TIMEOUT</i> environment variable.</p>
<p>When you start the server, and each time you change Python code while the server is running, the system check framework will check your entire Django project for some common errors (see the <i>check</i> command). If any errors are found, they will be printed to standard output. You can use the <b>--skip-checks</b> option to skip running system checks.</p>
<p>You can run as many concurrent servers as you want, as long as they're on separate ports by executing <b>django-admin runserver</b> more than once.</p>
<p>Note that the default IP address, <b>127.0.0.1</b>, is not accessible from other machines on your network. To make your development server viewable to other machines on the network, use its own IP address (e.g. <b>192.168.2.1</b>), <b>0</b> (shortcut for <b>0.0.0.0</b>), <b>0.0.0.0</b>, or <b>::</b> (with IPv6 enabled).</p>
<p>You can provide an IPv6 address surrounded by brackets (e.g. <b>[200a::1]:8000</b>). This will automatically enable IPv6 support.</p>
<p>A hostname containing ASCII-only characters can also be used.</p>
<p>If the <i>staticfiles</i> contrib app is enabled (default in new projects) the <i>runserver</i> command will be overridden with its own <i>runserver</i> command.</p>
<p>Logging of each request and response of the server is sent to the <i>django.server</i> logger.</p> <dl> 
<dt><b>--noreload</b></dt> 

</dl><p>Disables the auto-reloader. This means any Python code changes you make while the server is running will <i>not</i> take effect if the particular Python modules have already been loaded into memory.</p> <dl> 
<dt><b>--nothreading</b></dt> 

</dl><p>Disables use of threading in the development server. The server is multithreaded by default.</p> <dl> 
<dt><b>--ipv6, -6</b></dt> 

</dl><p>Uses IPv6 for the development server. This changes the default IP address from <b>127.0.0.1</b> to <b>::1</b>.</p> <dl> 
<dt><b>DJANGO_RUNSERVER_HIDE_WARNING</b></dt> 

</dl>

<p>By default, a warning is printed to the console that <b>runserver</b> is not suitable for production:</p> 
<pre>WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/|version|/howto/deployment/
</pre>
<p>Set this environment variable to <b>&quot;true&quot;</b> to hide this warning.</p> <h3>Examples of using different ports and addresses</h3>
<p>Port 8000 on IP address <b>127.0.0.1</b>:</p> 
<pre>django-admin runserver
</pre>
<p>Port 8000 on IP address <b>1.2.3.4</b>:</p> 
<pre>django-admin runserver 1.2.3.4:8000
</pre>
<p>Port 7000 on IP address <b>127.0.0.1</b>:</p> 
<pre>django-admin runserver 7000
</pre>
<p>Port 7000 on IP address <b>1.2.3.4</b>:</p> 
<pre>django-admin runserver 1.2.3.4:7000
</pre>
<p>Port 8000 on IPv6 address <b>::1</b>:</p> 
<pre>django-admin runserver -6
</pre>
<p>Port 7000 on IPv6 address <b>::1</b>:</p> 
<pre>django-admin runserver -6 7000
</pre>
<p>Port 7000 on IPv6 address <b>2001:0db8:1234:5678::9</b>:</p> 
<pre>django-admin runserver [2001:0db8:1234:5678::9]:7000
</pre>
<p>Port 8000 on IPv4 address of host <b>localhost</b>:</p> 
<pre>django-admin runserver localhost:8000
</pre>
<p>Port 8000 on IPv6 address of host <b>localhost</b>:</p> 
<pre>django-admin runserver -6 localhost:8000
</pre>
<h3>Serving static files with the development server</h3>
<p>By default, the development server doesn't serve any static files for your site (such as CSS files, images, things under <i>MEDIA_URL</i> and so forth). If you want to configure Django to serve static media, read <i>How to manage static files (e.g. images, JavaScript, CSS)</i>.</p> <h3>Serving with ASGI in development</h3>
<p>Django's <b>runserver</b> command provides a WSGI server. In order to run under ASGI you will need to use an <i>ASGI server</i>. The Django Daphne project provides <i>Integration with runserver</i> that you can use.</p> <h3><b>sendtestemail</b></h3> <dl> 
<dt><b>django-admin sendtestemail [email [email ...]]</b></dt> 

</dl><p>Sends a test email (to confirm email sending through Django is working) to the recipient(s) specified. For example:</p> 
<pre>django-admin sendtestemail foo@example.com bar@example.com
</pre>
<p>There are a couple of options, and you may use any combination of them together:</p> <dl> 
<dt><b>--managers</b></dt> 

</dl><p>Mails the email addresses specified in <i>MANAGERS</i> using <i>mail_managers()</i>.</p> <dl> 
<dt><b>--admins</b></dt> 

</dl><p>Mails the email addresses specified in <i>ADMINS</i> using <i>mail_admins()</i>.</p> <h3><b>shell</b></h3> <dl> 
<dt><b>django-admin shell</b></dt> 

</dl><p>Starts the Python interactive interpreter.</p>
<p>All models from installed apps are automatically imported into the shell environment. Models from apps listed earlier in <i>INSTALLED_APPS</i> take precedence. For a <b>--verbosity</b> of 2 or higher, the automatically imported objects will be listed. To disable automatic importing entirely, use the <b>--no-imports</b> flag.</p>
<p>See the guide on <i>customizing this behaviour</i> to add or remove automatic imports.</p>
<p>Automatic models import was added.</p>
 <dl> 
<dt><b>--interface {ipython,bpython,python}, -i {ipython,bpython,python}</b></dt> 

</dl><p>Specifies the shell to use. By default, Django will use <i>IPython</i> or <i>bpython</i> if either is installed. If both are installed, specify which one you want like so:</p>
<p>IPython:</p> 
<pre>django-admin shell -i ipython
</pre>
<p>bpython:</p> 
<pre>django-admin shell -i bpython
</pre>
<p>If you have a &quot;rich&quot; shell installed but want to force use of the &quot;plain&quot; Python interpreter, use <b>python</b> as the interface name, like so:</p> 
<pre>django-admin shell -i python
</pre>
<dl> 
<dt><b>--no-startup</b></dt> 

</dl><p>Disables reading the startup script for the &quot;plain&quot; Python interpreter. By default, the script pointed to by the <i>PYTHONSTARTUP</i> environment variable or the <b>~/.pythonrc.py</b> script is read.</p> <dl> 
<dt><b>--no-imports</b></dt> 

</dl>

<p>Disables the automatic import of models from <i>INSTALLED_APPS</i>.</p> <dl> 
<dt><b>--command COMMAND, -c COMMAND</b></dt> 

</dl><p>Lets you pass a command as a string to execute it as Django, like so:</p> 
<pre>django-admin shell --command=&quot;import django; print(django.__version__)&quot;
</pre>
<p>You can also pass code in on standard input to execute it. For example:</p> 
<pre>$ django-admin shell &lt;&lt;EOF
&gt; import django
&gt; print(django.__version__)
&gt; EOF
</pre>
<p>On Windows, the REPL is output due to implementation limits of <i>select.select()</i> on that platform.</p> <h3><b>showmigrations</b></h3> <dl> 
<dt><b>django-admin showmigrations [app_label [app_label ...]]</b></dt> 

</dl><p>Shows all migrations in a project. You can choose from one of two formats:</p> <dl> 
<dt><b>--list, -l</b></dt> 

</dl><p>Lists all of the apps Django knows about, the migrations available for each app, and whether or not each migration is applied (marked by an <b>[X]</b> next to the migration name). For a <b>--verbosity</b> of 2 and above, the applied datetimes are also shown.</p>
<p>Apps without migrations are also listed, but have <b>(no migrations)</b> printed under them.</p>
<p>This is the default output format.</p> <dl> 
<dt><b>--plan, -p</b></dt> 

</dl><p>Shows the migration plan Django will follow to apply migrations. Like <b>--list</b>, applied migrations are marked by an <b>[X]</b>. For a <b>--verbosity</b> of 2 and above, all dependencies of a migration will also be shown.</p>
<p><b>app_label</b>s arguments limit the output, however, dependencies of provided apps may also be included.</p> <dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database to examine. Defaults to <b>default</b>.</p> <h3><b>sqlflush</b></h3> <dl> 
<dt><b>django-admin sqlflush</b></dt> 

</dl><p>Prints the SQL statements that would be executed for the <i>flush</i> command.</p> <dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database for which to print the SQL. Defaults to <b>default</b>.</p> <h3><b>sqlmigrate</b></h3> <dl> 
<dt><b>django-admin sqlmigrate app_label migration_name</b></dt> 

</dl><p>Prints the SQL for the named migration. This requires an active database connection, which it will use to resolve constraint names; this means you must generate the SQL against a copy of the database you wish to later apply it on.</p>
<p>Note that <b>sqlmigrate</b> doesn't colorize its output.</p> <dl> 
<dt><b>--backwards</b></dt> 

</dl><p>Generates the SQL for unapplying the migration. By default, the SQL created is for running the migration in the forwards direction.</p> <dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database for which to generate the SQL. Defaults to <b>default</b>.</p> <h3><b>sqlsequencereset</b></h3> <dl> 
<dt><b>django-admin sqlsequencereset app_label [app_label ...]</b></dt> 

</dl><p>Prints the SQL statements for resetting sequences for the given app name(s).</p>
<p>Sequences are indexes used by some database engines to track the next available number for automatically incremented fields.</p>
<p>Use this command to generate SQL which will fix cases where a sequence is out of sync with its automatically incremented field data.</p> <dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database for which to print the SQL. Defaults to <b>default</b>.</p> <h3><b>squashmigrations</b></h3> <dl> 
<dt><b>django-admin squashmigrations app_label [start_migration_name] migration_name</b></dt> 

</dl><p>Squashes the migrations for <b>app_label</b> up to and including <b>migration_name</b> down into fewer migrations, if possible. The resulting squashed migrations can live alongside the unsquashed ones safely. For more information, please read <i>Squashing migrations</i>.</p>
<p>When <b>start_migration_name</b> is given, Django will only include migrations starting from and including this migration. This helps to mitigate the squashing limitation of <i>RunPython</i> and <i>django.db.migrations.operations.RunSQL</i> migration operations.</p> <dl> 
<dt><b>--no-optimize</b></dt> 

</dl><p>Disables the optimizer when generating a squashed migration. By default, Django will try to optimize the operations in your migrations to reduce the size of the resulting file. Use this option if this process is failing or creating incorrect migrations, though please also file a Django bug report about the behavior, as optimization is meant to be safe.</p> <dl> 
<dt><b>--noinput, --no-input</b></dt> 

</dl><p>Suppresses all user prompts.</p> <dl> 
<dt><b>--squashed-name SQUASHED_NAME</b></dt> 

</dl><p>Sets the name of the squashed migration. When omitted, the name is based on the first and last migration, with <b>_squashed_</b> in between.</p> <dl> 
<dt><b>--no-header</b></dt> 

</dl><p>Generate squashed migration file without Django version and timestamp header.</p> <h3><b>startapp</b></h3> <dl> 
<dt><b>django-admin startapp name [directory]</b></dt> 

</dl><p>Creates a Django app directory structure for the given app name in the current directory or the given destination.</p>
<p>By default, <i>the new directory</i> contains a <b>models.py</b> file and other app template files. If only the app name is given, the app directory will be created in the current working directory.</p>
<p>If the optional destination is provided, Django will use that existing directory rather than creating a new one. You can use '.' to denote the current working directory.</p>
<p>For example:</p> 
<pre>django-admin startapp myapp /Users/jezdez/Code/myapp
</pre>
<dl> 
<dt><b>--template TEMPLATE</b></dt> 

</dl><p>Provides the path to a directory with a custom app template file, or a path to an uncompressed archive (<b>.tar</b>) or a compressed archive (<b>.tar.gz</b>, <b>.tar.bz2</b>, <b>.tar.xz</b>, <b>.tar.lzma</b>, <b>.tgz</b>, <b>.tbz2</b>, <b>.txz</b>, <b>.tlz</b>, <b>.zip</b>) containing the app template files.</p>
<p>For example, this would look for an app template in the given directory when creating the <b>myapp</b> app:</p> 
<pre>django-admin startapp --template=/Users/jezdez/Code/my_app_template myapp
</pre>
<p>Django will also accept URLs (<b>http</b>, <b>https</b>, <b>ftp</b>) to compressed archives with the app template files, downloading and extracting them on the fly.</p>
<p>For example, taking advantage of GitHub's feature to expose repositories as zip files, you can use a URL like:</p> 
<pre>django-admin startapp --template=https://github.com/githubuser/django-app-template/archive/main.zip myapp
</pre>
<dl> 
<dt><b>--extension EXTENSIONS, -e EXTENSIONS</b></dt> 

</dl><p>Specifies which file extensions in the app template should be rendered with the template engine. Defaults to <b>py</b>.</p> <dl> 
<dt><b>--name FILES, -n FILES</b></dt> 

</dl><p>Specifies which files in the app template (in addition to those matching <b>--extension</b>) should be rendered with the template engine. Defaults to an empty list.</p> <dl> 
<dt><b>--exclude DIRECTORIES, -x DIRECTORIES</b></dt> 

</dl><p>Specifies which directories in the app template should be excluded, in addition to <b>.git</b> and <b>__pycache__</b>. If this option is not provided, directories named <b>__pycache__</b> or starting with <b>.</b> will be excluded.</p>
<p>The <i>template context</i> used for all matching files is:</p> <ul> <li>Any option passed to the <b>startapp</b> command (among the command's supported options)</li> <li><b>app_name</b> -- the app name as passed to the command</li> <li><b>app_directory</b> -- the full path of the newly created app</li> <li><b>camel_case_app_name</b> -- the app name in camel case format</li> <li><b>docs_version</b> -- the version of the documentation: <b>'dev'</b> or <b>'1.x'</b></li> <li><b>django_version</b> -- the version of Django, e.g. <b>'2.0.3'</b></li>
</ul><p><b>WARNING:</b></p> <p>When the app template files are rendered with the Django template engine (by default all <b>*.py</b> files), Django will also replace all stray template variables contained. For example, if one of the Python files contains a docstring explaining a particular feature related to template rendering, it might result in an incorrect example.</p><p>To work around this problem, you can use the <i>templatetag</i> template tag to &quot;escape&quot; the various parts of the template syntax.</p>
<p>In addition, to allow Python template files that contain Django template language syntax while also preventing packaging systems from trying to byte-compile invalid <b>*.py</b> files, template files ending with <b>.py-tpl</b> will be renamed to <b>.py</b>.</p>
<p><b>WARNING:</b></p> <p>The contents of custom app (or project) templates should always be audited before use: Such templates define code that will become part of your project, and this means that such code will be trusted as much as any app you install, or code you write yourself. Further, even rendering the templates is, effectively, executing code that was provided as input to the management command. The Django template language may provide wide access into the system, so make sure any custom template you use is worthy of your trust.</p><h3><b>startproject</b></h3> <dl> 
<dt><b>django-admin startproject name [directory]</b></dt> 

</dl><p>Creates a Django project directory structure for the given project name in the current directory or the given destination.</p>
<p>By default, <i>the new directory</i> contains <b>manage.py</b> and a project package (containing a <b>settings.py</b> and other files).</p>
<p>If only the project name is given, both the project directory and project package will be named <b>&lt;projectname&gt;</b> and the project directory will be created in the current working directory.</p>
<p>If the optional destination is provided, Django will use that existing directory as the project directory, and create <b>manage.py</b> and the project package within it. Use '.' to denote the current working directory.</p>
<p>For example:</p> 
<pre>django-admin startproject myproject /Users/jezdez/Code/myproject_repo
</pre>
<dl> 
<dt><b>--template TEMPLATE</b></dt> 

</dl><p>Specifies a directory, file path, or URL of a custom project template. See the <i>startapp --template</i> documentation for examples and usage.</p> <dl> 
<dt><b>--extension EXTENSIONS, -e EXTENSIONS</b></dt> 

</dl><p>Specifies which file extensions in the project template should be rendered with the template engine. Defaults to <b>py</b>.</p> <dl> 
<dt><b>--name FILES, -n FILES</b></dt> 

</dl><p>Specifies which files in the project template (in addition to those matching <b>--extension</b>) should be rendered with the template engine. Defaults to an empty list.</p> <dl> 
<dt><b>--exclude DIRECTORIES, -x DIRECTORIES</b></dt> 

</dl><p>Specifies which directories in the project template should be excluded, in addition to <b>.git</b> and <b>__pycache__</b>. If this option is not provided, directories named <b>__pycache__</b> or starting with <b>.</b> will be excluded.</p>
<p>The <i>template context</i> used is:</p> <ul> <li>Any option passed to the <b>startproject</b> command (among the command's supported options)</li> <li><b>project_name</b> -- the project name as passed to the command</li> <li><b>project_directory</b> -- the full path of the newly created project</li> <li><b>secret_key</b> -- a random key for the <i>SECRET_KEY</i> setting</li> <li><b>docs_version</b> -- the version of the documentation: <b>'dev'</b> or <b>'1.x'</b></li> <li><b>django_version</b> -- the version of Django, e.g. <b>'2.0.3'</b></li>
</ul><p>Please also see the <i>rendering warning</i> and <i>trusted code warning</i> as mentioned for <i>startapp</i>.</p> <h3><b>test</b></h3> <dl> 
<dt><b>django-admin test [test_label [test_label ...]]</b></dt> 

</dl><p>Runs tests for all installed apps. See <i>Testing in Django</i> for more information.</p> <dl> 
<dt><b>--failfast</b></dt> 

</dl><p>Stops running tests and reports the failure immediately after a test fails.</p> <dl> 
<dt><b>--testrunner TESTRUNNER</b></dt> 

</dl><p>Controls the test runner class that is used to execute tests. This value overrides the value provided by the <i>TEST_RUNNER</i> setting.</p> <dl> 
<dt><b>--noinput, --no-input</b></dt> 

</dl><p>Suppresses all user prompts. A typical prompt is a warning about deleting an existing test database.</p> <h3>Test runner options</h3>
<p>The <b>test</b> command receives options on behalf of the specified <i>--testrunner</i>. These are the options of the default test runner: <i>DiscoverRunner</i>.</p> <dl> 
<dt><b>--keepdb</b></dt> 

</dl><p>Preserves the test database between test runs. This has the advantage of skipping both the create and destroy actions which can greatly decrease the time to run tests, especially those in a large test suite. If the test database does not exist, it will be created on the first run and then preserved for each subsequent run. Unless the <i>MIGRATE</i> test setting is <b>False</b>, any unapplied migrations will also be applied to the test database before running the test suite.</p> <dl> 
<dt><b>--shuffle [SEED]</b></dt> 

</dl><p>Randomizes the order of tests before running them. This can help detect tests that aren't properly isolated. The test order generated by this option is a deterministic function of the integer seed given. When no seed is passed, a seed is chosen randomly and printed to the console. To repeat a particular test order, pass a seed. The test orders generated by this option preserve Django's <i>guarantees on test order</i>. They also keep tests grouped by test case class.</p>
<p>The shuffled orderings also have a special consistency property useful when narrowing down isolation issues. Namely, for a given seed and when running a subset of tests, the new order will be the original shuffling restricted to the smaller set. Similarly, when adding tests while keeping the seed the same, the order of the original tests will be the same in the new order.</p> <dl> 
<dt><b>--reverse, -r</b></dt> 

</dl><p>Sorts test cases in the opposite execution order. This may help in debugging the side effects of tests that aren't properly isolated. <i>Grouping by test</i> <i>class</i> is preserved when using this option. This can be used in conjunction with <b>--shuffle</b> to reverse the order for a particular seed.</p> <dl> 
<dt><b>--debug-mode</b></dt> 

</dl><p>Sets the <i>DEBUG</i> setting to <b>True</b> prior to running tests. This may help troubleshoot test failures.</p> <dl> 
<dt><b>--debug-sql, -d</b></dt> 

</dl><p>Enables <i>SQL logging</i> for failing tests. If <b>--verbosity</b> is <b>2</b>, then queries in passing tests are also output.</p> <dl> 
<dt><b>--parallel [N]</b></dt> 

</dl><dl> 
<dt><b>DJANGO_TEST_PROCESSES</b></dt> 

</dl><p>Runs tests in separate parallel processes. Since modern processors have multiple cores, this allows running tests significantly faster.</p>
<p>Using <b>--parallel</b> without a value, or with the value <b>auto</b>, runs one test process per core according to <i>multiprocessing.cpu_count()</i>. You can override this by passing the desired number of processes, e.g. <b>--parallel 4</b>, or by setting the <i>DJANGO_TEST_PROCESSES</i> environment variable.</p>
<p>Django distributes test cases — <i>unittest.TestCase</i> subclasses — to subprocesses. If there are fewer test case classes than configured processes, Django will reduce the number of processes accordingly.</p>
<p>Each process gets its own database. You must ensure that different test case classes don't access the same resources. For instance, test case classes that touch the filesystem should create a temporary directory for their own use.</p>
<p><b>NOTE:</b></p> <p>If you have test classes that cannot be run in parallel, you can use <b>SerializeMixin</b> to run them sequentially. See <i>Enforce running test</i> <i>classes sequentially</i>.</p><p>This option requires the third-party <b>tblib</b> package to display tracebacks correctly:</p> 
<pre>$ python -m pip install tblib
</pre>
<p>This feature isn't available on Windows. It doesn't work with the Oracle database backend either.</p>
<p>If you want to use <i>pdb</i> while debugging tests, you must disable parallel execution (<b>--parallel=1</b>). You'll see something like <b>bdb.BdbQuit</b> if you don't.</p>
<p><b>WARNING:</b></p> <p>When test parallelization is enabled and a test fails, Django may be unable to display the exception traceback. This can make debugging difficult. If you encounter this problem, run the affected test without parallelization to see the traceback of the failure.</p><p>This is a known limitation. It arises from the need to serialize objects in order to exchange them between processes. See <i>What can be pickled and unpickled?</i> for details.</p>
<dl> 
<dt><b>--tag TAGS</b></dt> 

</dl><p>Runs only tests <i>marked with the specified tags</i>. May be specified multiple times and combined with <i>test --exclude-tag</i>.</p>
<p>Tests that fail to load are always considered matching.</p> <dl> 
<dt><b>--exclude-tag EXCLUDE_TAGS</b></dt> 

</dl><p>Excludes tests <i>marked with the specified tags</i>. May be specified multiple times and combined with <i>test --tag</i>.</p> <dl> 
<dt><b>-k TEST_NAME_PATTERNS</b></dt> 

</dl><p>Runs test methods and classes matching test name patterns, in the same way as <i>unittest's -k option</i>. Can be specified multiple times.</p> <dl> 
<dt><b>--pdb</b></dt> 

</dl><p>Spawns a <b>pdb</b> debugger at each test error or failure. If you have it installed, <b>ipdb</b> is used instead.</p> <dl> 
<dt><b>--buffer, -b</b></dt> 

</dl><p>Discards output (<b>stdout</b> and <b>stderr</b>) for passing tests, in the same way as <i>unittest's --buffer option</i>.</p> <dl> 
<dt><b>--no-faulthandler</b></dt> 

</dl><p>Django automatically calls <i>faulthandler.enable()</i> when starting the tests, which allows it to print a traceback if the interpreter crashes. Pass <b>--no-faulthandler</b> to disable this behavior.</p> <dl> 
<dt><b>--timing</b></dt> 

</dl><p>Outputs timings, including database setup and total run time.</p> <dl> 
<dt><b>--durations N</b></dt> 

</dl><p>Shows the N slowest test cases (N=0 for all).</p> <dl> 
<dt>Python 3.12 and later</dt> 
<dd> <p>This feature is only available for Python 3.12 and later.</p> </dd>
</dl>
<h3><b>testserver</b></h3> <dl> 
<dt><b>django-admin testserver [fixture [fixture ...]]</b></dt> 

</dl><p>Runs a Django development server (as in <i>runserver</i>) using data from the given fixture(s).</p>
<p>For example, this command:</p> 
<pre>django-admin testserver mydata.json
</pre>
<p>...would perform the following steps:</p> <dl> 
<dt>1.</dt> 
<dd>Create a test database, as described in <i>The test database</i>.</dd> 
<dt>2.</dt> 
<dd>Populate the test database with fixture data from the given fixtures. (For more on fixtures, see the documentation for <i>loaddata</i> above.)</dd> 
<dt>3.</dt> 
<dd>Runs the Django development server (as in <i>runserver</i>), pointed at this newly created test database instead of your production database.</dd>
</dl><p>This is useful in a number of ways:</p> <ul> <li>When you're writing <i>unit tests</i> of how your views act with certain fixture data, you can use <b>testserver</b> to interact with the views in a web browser, manually.</li> <li>Let's say you're developing your Django application and have a &quot;pristine&quot; copy of a database that you'd like to interact with. You can dump your database to a <i>fixture</i> (using the <i>dumpdata</i> command, explained above), then use <b>testserver</b> to run your web application with that data. With this arrangement, you have the flexibility of messing up your data in any way, knowing that whatever data changes you're making are only being made to a test database.</li>
</ul><p>Note that this server does <i>not</i> automatically detect changes to your Python source code (as <i>runserver</i> does). It does, however, detect changes to templates.</p> <dl> 
<dt><b>--addrport ADDRPORT</b></dt> 

</dl><p>Specifies a different port, or IP address and port, from the default of <b>127.0.0.1:8000</b>. This value follows exactly the same format and serves exactly the same function as the argument to the <i>runserver</i> command.</p>
<p>Examples:</p>
<p>To run the test server on port 7000 with <b>fixture1</b> and <b>fixture2</b>:</p> 
<pre>django-admin testserver --addrport 7000 fixture1 fixture2
django-admin testserver fixture1 fixture2 --addrport 7000
</pre>
<p>(The above statements are equivalent. We include both of them to demonstrate that it doesn't matter whether the options come before or after the fixture arguments.)</p>
<p>To run on 1.2.3.4:7000 with a <b>test</b> fixture:</p> 
<pre>django-admin testserver --addrport 1.2.3.4:7000 test
</pre>
<dl> 
<dt><b>--noinput, --no-input</b></dt> 

</dl><p>Suppresses all user prompts. A typical prompt is a warning about deleting an existing test database.</p> <h2>COMMANDS PROVIDED BY APPLICATIONS</h2>
<p>Some commands are only available when the <b>django.contrib</b> application that <i>implements</i> them has been <i>enabled</i>. This section describes them grouped by their application.</p> <h3><b>django.contrib.auth</b></h3> <h3><b>changepassword</b></h3> <dl> 
<dt><b>django-admin changepassword [&lt;username&gt;]</b></dt> 

</dl><p>This command is only available if Django's <i>authentication system</i> (<b>django.contrib.auth</b>) is installed.</p>
<p>Allows changing a user's password. It prompts you to enter a new password twice for the given user. If the entries are identical, this immediately becomes the new password. If you do not supply a user, the command will attempt to change the password whose username matches the current user.</p> <dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database to query for the user. Defaults to <b>default</b>.</p>
<p>Example usage:</p> 
<pre>django-admin changepassword ringo
</pre>
<h3><b>createsuperuser</b></h3> <dl> 
<dt><b>django-admin createsuperuser</b></dt> 

</dl><dl> 
<dt><b>DJANGO_SUPERUSER_PASSWORD</b></dt> 

</dl><p>This command is only available if Django's <i>authentication system</i> (<b>django.contrib.auth</b>) is installed.</p>
<p>Creates a superuser account (a user who has all permissions). This is useful if you need to create an initial superuser account or if you need to programmatically generate superuser accounts for your site(s).</p>
<p>When run interactively, this command will prompt for a password for the new superuser account. When run non-interactively, you can provide a password by setting the <i>DJANGO_SUPERUSER_PASSWORD</i> environment variable. Otherwise, no password will be set, and the superuser account will not be able to log in until a password has been manually set for it.</p>
<p>In non-interactive mode, the <i>USERNAME_FIELD</i> and required fields (listed in <i>REQUIRED_FIELDS</i>) fall back to <b>DJANGO_SUPERUSER_&lt;uppercase_field_name&gt;</b> environment variables, unless they are overridden by a command line argument. For example, to provide an <b>email</b> field, you can use <b>DJANGO_SUPERUSER_EMAIL</b> environment variable.</p> <dl> 
<dt><b>--noinput, --no-input</b></dt> 

</dl><p>Suppresses all user prompts. If a suppressed prompt cannot be resolved automatically, the command will exit with error code 1.</p> <dl> 
<dt><b>--username USERNAME</b></dt> 

</dl><dl> 
<dt><b>--email EMAIL</b></dt> 

</dl><p>The username and email address for the new account can be supplied by using the <b>--username</b> and <b>--email</b> arguments on the command line. If either of those is not supplied, <b>createsuperuser</b> will prompt for it when running interactively.</p> <dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database into which the superuser object will be saved.</p>
<p>You can subclass the management command and override <b>get_input_data()</b> if you want to customize data input and validation. Consult the source code for details on the existing implementation and the method's parameters. For example, it could be useful if you have a <b>ForeignKey</b> in <i>REQUIRED_FIELDS</i> and want to allow creating an instance instead of entering the primary key of an existing instance.</p> <h3><b>django.contrib.contenttypes</b></h3> <h3><b>remove_stale_contenttypes</b></h3> <dl> 
<dt><b>django-admin remove_stale_contenttypes</b></dt> 

</dl><p>This command is only available if Django's <i>contenttypes app</i> (<i>django.contrib.contenttypes</i>) is installed.</p>
<p>Deletes stale content types (from deleted models) in your database. Any objects that depend on the deleted content types will also be deleted. A list of deleted objects will be displayed before you confirm it's okay to proceed with the deletion.</p> <dl> 
<dt><b>--database DATABASE</b></dt> 

</dl><p>Specifies the database to use. Defaults to <b>default</b>.</p> <dl> 
<dt><b>--include-stale-apps</b></dt> 

</dl><p>Deletes stale content types including ones from previously installed apps that have been removed from <i>INSTALLED_APPS</i>. Defaults to <b>False</b>.</p> <h3><b>django.contrib.gis</b></h3> <h3><b>ogrinspect</b></h3>
<p>This command is only available if <i>GeoDjango</i> (<b>django.contrib.gis</b>) is installed.</p>
<p>Please refer to its <i>description</i> in the GeoDjango documentation.</p> <h3><b>django.contrib.sessions</b></h3> <h3><b>clearsessions</b></h3> <dl> 
<dt><b>django-admin clearsessions</b></dt> 

</dl><p>Can be run as a cron job or directly to clean out expired sessions.</p> <h3><b>django.contrib.staticfiles</b></h3> <h3><b>collectstatic</b></h3>
<p>This command is only available if the <i>static files application</i> (<b>django.contrib.staticfiles</b>) is installed.</p>
<p>Please refer to its <i>description</i> in the <i>staticfiles</i> documentation.</p> <h3><b>findstatic</b></h3>
<p>This command is only available if the <i>static files application</i> (<b>django.contrib.staticfiles</b>) is installed.</p>
<p>Please refer to its <i>description</i> in the <i>staticfiles</i> documentation.</p> <h2>DEFAULT OPTIONS</h2>
<p>Although some commands may allow their own custom options, every command allows for the following options by default:</p> <dl> 
<dt><b>--pythonpath PYTHONPATH</b></dt> 

</dl><p>Adds the given filesystem path to the Python <i>sys.path</i> module attribute. If this isn't provided, <b>django-admin</b> will use the <i>PYTHONPATH</i> environment variable.</p>
<p>This option is unnecessary in <b>manage.py</b>, because it takes care of setting the Python path for you.</p>
<p>Example usage:</p> 
<pre>django-admin migrate --pythonpath='/home/djangoprojects/myproject'
</pre>
<dl> 
<dt><b>--settings SETTINGS</b></dt> 

</dl><p>Specifies the settings module to use. The settings module should be in Python package syntax, e.g. <b>mysite.settings</b>. If this isn't provided, <b>django-admin</b> will use the <i>DJANGO_SETTINGS_MODULE</i> environment variable.</p>
<p>This option is unnecessary in <b>manage.py</b>, because it uses <b>settings.py</b> from the current project by default.</p>
<p>Example usage:</p> 
<pre>django-admin migrate --settings=mysite.settings
</pre>
<dl> 
<dt><b>--traceback</b></dt> 

</dl><p>Displays a full stack trace when a <i>CommandError</i> is raised. By default, <b>django-admin</b> will show an error message when a <b>CommandError</b> occurs and a full stack trace for any other exception.</p>
<p>This option is ignored by <i>runserver</i>.</p>
<p>Example usage:</p> 
<pre>django-admin migrate --traceback
</pre>
<dl> 
<dt><b>--verbosity {0,1,2,3}, -v {0,1,2,3}</b></dt> 

</dl><p>Specifies the amount of notification and debug information that a command should print to the console.</p> <ul> <li><b>0</b> means no output.</li> <li><b>1</b> means normal output (default).</li> <li><b>2</b> means verbose output.</li> <li><b>3</b> means <i>very</i> verbose output.</li>
</ul><p>This option is ignored by <i>runserver</i>.</p>
<p>Example usage:</p> 
<pre>django-admin migrate --verbosity 2
</pre>
<dl> 
<dt><b>--no-color</b></dt> 

</dl><p>Disables colorized command output. Some commands format their output to be colorized. For example, errors will be printed to the console in red and SQL statements will be syntax highlighted.</p>
<p>Example usage:</p> 
<pre>django-admin runserver --no-color
</pre>
<dl> 
<dt><b>--force-color</b></dt> 

</dl><p>Forces colorization of the command output if it would otherwise be disabled as discussed in <i>Syntax coloring</i>. For example, you may want to pipe colored output to another command.</p> <dl> 
<dt><b>--skip-checks</b></dt> 

</dl><p>Skips running system checks prior to running the command. This option is only available if the <i>requires_system_checks</i> command attribute is not an empty list or tuple.</p>
<p>Example usage:</p> 
<pre>django-admin migrate --skip-checks
</pre>
<h2>EXTRA NICETIES</h2> <h3>Syntax coloring</h3> <dl> 
<dt><b>DJANGO_COLORS</b></dt> 

</dl><p>The <b>django-admin</b> / <b>manage.py</b> commands will use pretty color-coded output if your terminal supports ANSI-colored output. It won't use the color codes if you're piping the command's output to another program unless the <i>--force-color</i> option is used.</p> <h3>Windows support</h3>
<p>On Windows 10, the <i>Windows Terminal</i> application, <i>VS Code</i>, and PowerShell (where virtual terminal processing is enabled) allow colored output, and are supported by default.</p>
<p>Under Windows, the legacy <b>cmd.exe</b> native console doesn't support ANSI escape sequences so by default there is no color output. In this case either of two third-party libraries are needed:</p> <dl> 
<dt>•</dt> 
<dd>Install <i>colorama</i>, a Python package that translates ANSI color codes into Windows API calls. Django commands will detect its presence and will make use of its services to color output just like on Unix-based platforms. <b>colorama</b> can be installed via pip:</dd>
</dl> 
<pre>...\&gt; py -m pip install &quot;colorama &gt;= 0.4.6&quot;
</pre>
<dl> 
<dt>•</dt> 
<dd>Install <i>ANSICON</i>, a third-party tool that allows <b>cmd.exe</b> to process ANSI color codes. Django commands will detect its presence and will make use of its services to color output just like on Unix-based platforms.</dd>
</dl><p>Other modern terminal environments on Windows, that support terminal colors, but which are not automatically detected as supported by Django, may &quot;fake&quot; the installation of <b>ANSICON</b> by setting the appropriate environmental variable, <b>ANSICON=&quot;on&quot;</b>.</p> <h3>Custom colors</h3>
<p>The colors used for syntax highlighting can be customized. Django ships with three color palettes:</p> <ul> <li><b>dark</b>, suited to terminals that show white text on a black background. This is the default palette.</li> <li><b>light</b>, suited to terminals that show black text on a white background.</li> <li><b>nocolor</b>, which disables syntax highlighting.</li>
</ul><p>You select a palette by setting a <i>DJANGO_COLORS</i> environment variable to specify the palette you want to use. For example, to specify the <b>light</b> palette under a Unix or OS/X BASH shell, you would run the following at a command prompt:</p> 
<pre>export DJANGO_COLORS=&quot;light&quot;
</pre>
<p>You can also customize the colors that are used. Django specifies a number of roles in which color is used:</p> <ul> <li><b>error</b> - A major error.</li> <li><b>notice</b> - A minor error.</li> <li><b>success</b> - A success.</li> <li><b>warning</b> - A warning.</li> <li><b>sql_field</b> - The name of a model field in SQL.</li> <li><b>sql_coltype</b> - The type of a model field in SQL.</li> <li><b>sql_keyword</b> - An SQL keyword.</li> <li><b>sql_table</b> - The name of a model in SQL.</li> <li><b>http_info</b> - A 1XX HTTP Informational server response.</li> <li><b>http_success</b> - A 2XX HTTP Success server response.</li> <li><b>http_not_modified</b> - A 304 HTTP Not Modified server response.</li> <li><b>http_redirect</b> - A 3XX HTTP Redirect server response other than 304.</li> <li><b>http_not_found</b> - A 404 HTTP Not Found server response.</li> <li><b>http_bad_request</b> - A 4XX HTTP Bad Request server response other than 404.</li> <li><b>http_server_error</b> - A 5XX HTTP Server Error response.</li> <li><b>migrate_heading</b> - A heading in a migrations management command.</li> <li><b>migrate_label</b> - A migration name.</li>
</ul><p>Each of these roles can be assigned a specific foreground and background color, from the following list:</p> <ul> <li><b>black</b></li> <li><b>red</b></li> <li><b>green</b></li> <li><b>yellow</b></li> <li><b>blue</b></li> <li><b>magenta</b></li> <li><b>cyan</b></li> <li><b>white</b></li>
</ul><p>Each of these colors can then be modified by using the following display options:</p> <ul> <li><b>bold</b></li> <li><b>underscore</b></li> <li><b>blink</b></li> <li><b>reverse</b></li> <li><b>conceal</b></li>
</ul><p>A color specification follows one of the following patterns:</p> <ul> <li><b>role=fg</b></li> <li><b>role=fg/bg</b></li> <li><b>role=fg,option,option</b></li> <li><b>role=fg/bg,option,option</b></li>
</ul><p>where <b>role</b> is the name of a valid color role, <b>fg</b> is the foreground color, <b>bg</b> is the background color and each <b>option</b> is one of the color modifying options. Multiple color specifications are then separated by a semicolon. For example:</p> 
<pre>export DJANGO_COLORS=&quot;error=yellow/blue,blink;notice=magenta&quot;
</pre>
<p>would specify that errors be displayed using blinking yellow on blue, and notices displayed using magenta. All other color roles would be left uncolored.</p>
<p>Colors can also be specified by extending a base palette. If you put a palette name in a color specification, all the colors implied by that palette will be loaded. So:</p> 
<pre>export DJANGO_COLORS=&quot;light;error=yellow/blue,blink;notice=magenta&quot;
</pre>
<p>would specify the use of all the colors in the light color palette, <i>except</i> for the colors for errors and notices which would be overridden as specified.</p> <h3>Bash completion</h3>
<p>If you use the Bash shell, consider installing the Django bash completion script, which lives in <i>extras/django_bash_completion</i> in the Django source distribution. It enables tab-completion of <b>django-admin</b> and <b>manage.py</b> commands, so you can, for instance...</p> <ul> <li>Type <b>django-admin</b>.</li> <li>Press [TAB] to see all available options.</li> <li>Type <b>sql</b>, then [TAB], to see all available options whose names start with <b>sql</b>.</li>
</ul><p>See <i>How to create custom django-admin commands</i> for how to add customized actions.</p> <h3>Black formatting</h3>
<p>The Python files created by <i>startproject</i>, <i>startapp</i>, <i>optimizemigration</i>, <i>makemigrations</i>, and <i>squashmigrations</i> are formatted using the <b>black</b> command if it is present on your <b>PATH</b>.</p>
<p>If you have <b>black</b> globally installed, but do not wish it used for the current project, you can set the <b>PATH</b> explicitly:</p> 
<pre>PATH=path/to/venv/bin django-admin makemigrations
</pre>
<p>For commands using <b>stdout</b> you can pipe the output to <b>black</b> if needed:</p> 
<pre>django-admin inspectdb | black -
</pre>
<dl> 
<dt><b>django.core.management.call_command(name, *args, **options)</b></dt> 

</dl><p>To call a management command from code use <b>call_command()</b>.</p> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>the name of the command to call or a command object. Passing the name is preferred unless the object is required for testing.</dd> 
<dt><b><b>*args</b></b></dt> 
<dd>a list of arguments accepted by the command. Arguments are passed to the argument parser, so you can use the same style as you would on the command line. For example, <b>call_command('flush', '--verbosity=0')</b>.</dd> 
<dt><b><b>**options</b></b></dt> 
<dd>named options accepted on the command-line. Options are passed to the command without triggering the argument parser, which means you'll need to pass the correct type. For example, <b>call_command('flush', verbosity=0)</b> (zero must be an integer rather than a string).</dd>
</dl><p>Examples:</p> 
<pre>from django.core import management
from django.core.management.commands import loaddata
management.call_command(&quot;flush&quot;, verbosity=0, interactive=False)
management.call_command(&quot;loaddata&quot;, &quot;test_data&quot;, verbosity=0)
management.call_command(loaddata.Command(), &quot;test_data&quot;, verbosity=0)
</pre>
<p>Note that command options that take no arguments are passed as keywords with <b>True</b> or <b>False</b>, as you can see with the <b>interactive</b> option above.</p>
<p>Named arguments can be passed by using either one of the following syntaxes:</p> 
<pre># Similar to the command line
management.call_command(&quot;dumpdata&quot;, &quot;--natural-foreign&quot;)
# Named argument similar to the command line minus the initial dashes and
# with internal dashes replaced by underscores
management.call_command(&quot;dumpdata&quot;, natural_foreign=True)
# `use_natural_foreign_keys` is the option destination variable
management.call_command(&quot;dumpdata&quot;, use_natural_foreign_keys=True)
</pre>
<p>Some command options have different names when using <b>call_command()</b> instead of <b>django-admin</b> or <b>manage.py</b>. For example, <b>django-admin</b> <b>createsuperuser --no-input</b> translates to <b>call_command('createsuperuser',</b> <b>interactive=False)</b>. To find what keyword argument name to use for <b>call_command()</b>, check the command's source code for the <b>dest</b> argument passed to <b>parser.add_argument()</b>.</p>
<p>Command options which take multiple options are passed a list:</p> 
<pre>management.call_command(&quot;dumpdata&quot;, exclude=[&quot;contenttypes&quot;, &quot;auth&quot;])
</pre>
<p>The return value of the <b>call_command()</b> function is the same as the return value of the <b>handle()</b> method of the command.</p> <h2>OUTPUT REDIRECTION</h2>
<p>Note that you can redirect standard output and error streams as all commands support the <b>stdout</b> and <b>stderr</b> options. For example, you could write:</p> 
<pre>with open(&quot;/path/to/command_output&quot;, &quot;w&quot;) as f:
    management.call_command(&quot;dumpdata&quot;, stdout=f)
</pre>
<h2>AUTHOR</h2>
<p>Django Software Foundation</p> <h2>COPYRIGHT</h2>
<p>Django Software Foundation and contributors</p>
