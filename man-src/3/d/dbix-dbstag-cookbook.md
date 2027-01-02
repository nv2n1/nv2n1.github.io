---
title: "DBIx::DBStag::Cookbook(3)"
name: "dbix-dbstag-cookbook"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-dbstag-cookbook/"
description: "DBIx::DBStag::Cookbook – This will give an outline of how to build a normalised relational database from XML source data, set up SQL templates, issue relational queries that return hierarchical results..."
---

<pre>  DBIx::DBStag::Cookbook - building and querying databases from XML
</pre> <h2>SYNOPSIS</h2>
<pre><code>  stag-autoddl.pl
  stag-storenode.pl
  selectall_xml.pl</code></pre><h2>DESCRIPTION</h2>
<p>This will give an outline of how to build a normalised relational database from XML source data, set up SQL templates, issue relational queries that return hierarchical results (as XML or as perl objects), and autogenerate a web query front end for this data.</p>
<p>Why would you want to do this? Well, it gives you the full power of the relational model and SQL, combined with the convenience of representations which allow for the nesting of data entities (SQL query results are typically flat relations which are inconvenient for complex hierarchical data).</p>
<p>The dataset we will use is the CIA World Factbook.</p>
<p>The web interface should end up looking something like this - &lt;http://www.godatabase.org/cgi-bin/wfb/ubiq.cgi&gt;</p> <h3>AUTOGENERATING A RELATIONAL DATABASE</h3>
<p>Download CIA world factbook in XML format; this has kindly been made available by The University of Goettingen as part of their Mondial database project, see &lt;http://www.dbis.informatik.uni-goettingen.de/Mondial/&gt; for details.</p>
<p>The actual XML file is available via &lt;http://www.dbis.informatik.uni-goettingen.de/Mondial/cia.xml&gt;</p>
<p>Or from &lt;http://www.godatabase.org/wfb/cia.xml&gt;</p>
<p><i>Pre-processing</i></p>
<p>We need to do some pre-processing of the XML to make it more database-friendly. This is necessitated by the way Stag handles attributes (Stag prefers XML documents that have a simple tree format). We also want to turn XXX_id fields into XXX_ciaid, because we prefer to use XXX_id for surrogate keys in the database.</p>

<pre>  stag-mogrify.pl -w xml -r 's/text$/quant/'\
                         -r 's/id$/ciaid/'\
                         -r 's/(.*)\-//'\
                         cia.xml &gt; cia-pp.xml
</pre>
<p>See also &lt;http://www.godatabase.org/wfb/cia-pp.xml&gt;</p>
<p><i>Generating the SQL DDL</i></p>
<p>Next we generate the SQL <b>CREATE TABLE</b> statements</p>

<pre>  stag-autoddl.pl -t cia-pp2.xml cia-pp.xml &gt; cia-schema.sql
</pre>
<p>This does further post-processing of the XML, to make it suitable for relational storage; see the file <b>cia-pp2.xml</b> which is generated as a side-effect of running the above script.</p>
<p>Load the database (the following instructions assume you have postgresql on your localhost; please consult your DBMS manual if this is not the case)</p>

<pre>  createdb cia
  psql -a -e cia &lt; cia-schema.sql &gt;&amp; create.log
</pre>
<p>(check there are no errors in the log file)</p>
<p><i>LOAD THE DATA</i></p>
<p>Turn the processed XML into relations:</p>

<pre>  stag-storenode.pl -d dbi:Pg:dbname=cia cia-pp2.xml &gt;&amp; load.log
</pre> <h3>FETCHING TREE DATA USING SQL</h3>
<p>You can issue SQL queries (using optional stag-specific extensions) and get the results back in a hierarchical format such as XML</p>
<p><i>SQL to XML via the command line</i></p>
<p>Fetch countries nested under continents:</p>

<pre>  selectall_xml.pl -d dbi:Pg:dbname=cia\
  &quot;SELECT * FROM continent INNER JOIN country ON (continent.name=country.continent)&quot;
</pre>
<p>Or, edit a file containing the SQL (the following query fetches data on countries bordering other countries on different continents)</p>

<pre>  cat &gt; myquery.sql
  select c1.*, c2.*
  from country AS c1 
           inner join borders on (c1.country_id = borders.country_id)
           inner join country AS c2 on (borders.country=c2.ciaid)
  where c1.continent != c2.continent
  order by c1.name, c2.name
  use nesting (set(c1(c2)));
</pre>
<p>(the final clause is a DBStag SQL extension - it nests country c2 under country c1)</p>
<p>Then query for XML</p>

<pre>  selectall_xml.pl -d dbi:Pg:dbname=cia -f myquery.sql &gt; myresults.xml
</pre>
<p><i>SQL to XML via the Interactive Query Shell</i></p>
<p>Query the data using the stag query shell (qsh). You type in SQL queries, and get results back as XML (or any other tree format, such as indented text or S-Expressions).</p>
<p>The following can be cut and pasted directly onto the unix command line:</p>
<p>Simple query rooted at <b>country</b>:</p>

<pre>  stag-qsh -d dbi:Pg:dbname=cia
  \l
  SELECT * FROM country INNER JOIN country_coasts USING (country_id)
  WHERE country.name = 'France';
</pre>
<p>(type \q to quit stag-qsh)</p>
<p>Or a more advanced query, still rooted at <b>country</b></p>

<pre>  stag-qsh -d dbi:Pg:dbname=cia
  \l
  SELECT *
  FROM country
       LEFT OUTER JOIN religions USING (country_id)
       LEFT OUTER JOIN languages USING (country_id)
       INNER JOIN continent ON (continent.name=country.continent)
  WHERE continent.ciaid = 'australia'
  USE NESTING (set(country(religions)(languages)(continent)));
</pre>
<p>See DBIx::DBStag for more details on fetching hierarchical data from relational database</p> <h3>USING TEMPLATES</h3>
<p>If you have a particular pattern of SQL you execute a lot, you can reuse this SQL by creating <b>templates</b></p>
<p><i>Creating Templates</i></p>
<p>First create a place for your templates:</p>

<pre>  mkdir ./templates
</pre>
<p>(do not change directory after this)</p>
<p>The following command specifies a colon-separated path for directories containing templates (all templates must end with .stg)</p>

<pre>  setenv DBSTAG_TEMPLATE_DIRS &quot;.:templates:/usr/local/share/sql/templates&quot;
</pre>
<p>Auto-generate templates (you can customize these later):</p>

<pre>  stag-autoschema.pl -w sxpr cia-pp2.xml &gt; cia-stagschema.sxpr
  stag-autotemplate.pl -no_pp -s cia -dir ./templates  cia-stagschema.sxpr
</pre>
<p>The first command creates an S-Expression representation of the Schema; the second generates SQL templates from these.</p>
<p>You may wish to examine a template:</p>

<pre>  more templates/cia-country.stg
</pre>
<p>You can hand generate as many templates as you like; see DBIx::DBStag::SQLTemplate for more details</p>
<p>For more example templates for this schema, see &lt;http://www.godatabase.org/cgi-bin/wfb/ubiq.cgi&gt;</p>
<p><i>Executing Templates from the Command Line</i></p>
<p>now execute a template from the command line:</p>

<pre>  selectall_xml.pl -d dbi:Pg:dbname=cia /cia-country country_name=Austria
</pre>
<p>You should get back a tree (rooted in <b>country</b>), that looks similar to this:</p>

<pre>  &lt;set&gt;
    &lt;country&gt;
      &lt;country_id&gt;3&lt;/country_id&gt;
      &lt;government&gt;federal republic&lt;/government&gt;
      &lt;population&gt;8023244&lt;/population&gt;
      &lt;total_area&gt;83850&lt;/total_area&gt;
      &lt;name&gt;Austria&lt;/name&gt;
      &lt;inflation&gt;2.3&lt;/inflation&gt;
      ...
      &lt;languages&gt;
        &lt;languages_id&gt;1&lt;/languages_id&gt;
        &lt;name&gt;German&lt;/name&gt;
        &lt;num&gt;100&lt;/num&gt;
        &lt;country_id&gt;3&lt;/country_id&gt;
      &lt;/languages&gt;
      ...
</pre>
<p><i>Executing Templates with the Stag Query Shell</i></p>
<p>You can also do this interactively using qsh</p>
<p>First, we need to inform stag-qsh what the schema is. The schema is used to determine which templates are appropriate. Later we will discover how to set up a resources file, which will allow stag to infer the schema.</p>
<p>Call qsh from command line:</p>

<pre>  stag-qsh -d dbi:Pg:dbname=cia -s cia
</pre>
<p>Interactive perl/qsh:</p>

<pre>  \l
  t cia-country
  /borders_country=cid-cia-Germany
</pre>
<p>(do not leave spaces at the beginning of the line)</p>
<p>The above should fetch all countries bordering Germany</p>
<p>If we prefer objects over hierarchical formats such as XML, we can do this using perl. For example, to print the religions of spanish speaking countries:</p>
<p>Still in qsh (multi-line mode), type the following:</p>

<pre>  # find all Spanish-speaking countries
  $dataset =
    $dbh-&gt;selectall_stag(-template=&gt;'cia-country',-bind=&gt;{languages_name=&gt;'Spanish'});
  # get country objects from query results
  @lcountry = $dataset-&gt;get_country;
  foreach $country (@lcountry) { 
    printf(&quot;Country: %s\n  Religions:%s\n&quot;,
           $country-&gt;sget_name,
           join(' &amp; ', 
                map {
                     $_-&gt;get_name.' '.$_-&gt;get_quant.'%'
                } $country-&gt;get_religions))
  }
  print &quot;\n\nDone!\n&quot;;
  \q
</pre>
<p>See Data::Stag for more details on using Stag objects</p> <h3>BUILDING A CGI/WEB INTERFACE</h3>
<p>We can construct a generic but powerful default cgi interface for our data, using ubiq.cgi, which should come with your distribution.</p>
<p>You may have to modify some of the directories below, depending on your web server set up (we assume Apache here).</p>
<p>We want to create the CGI, and give it access to our templates:</p>

<pre>  mkdir /usr/local/httpd/cgi-bin/cia
  cp templates/*.stg /usr/local/httpd/cgi-bin/cia
  cp `which ubiq.cgi` /usr/local/httpd/cgi-bin/cia
  chmod +x /usr/local/httpd/cgi-bin/cia/ubiq.cgi
  mkdir /usr/local/httpd/cgi-bin/cia/cache
  chmod 777 /usr/local/httpd/cgi-bin/cia/cache
</pre>
<p>Set up the environment for the CGI script. It must be able to see the templates and the necessary perl libraries (if not installed system-wide)</p>

<pre>  cat &gt; /usr/local/httpd/cgi-bin/cia/dbenv.pl
  $ENV{DBSTAG_DBIMAP_FILE} = &quot;./resources.conf&quot;;
  $ENV{DBSTAG_TEMPLATE_DIRS} = &quot;.:./templates:/usr/local/share/sql/templates&quot;;
  $ENV{STAGLIB} = &quot;/users/me/lib/DBIx-DBStag:/users/me/lib/stag&quot;;
</pre>
<p>We must create a basic resources file, currently containing one db:</p>

<pre>  cat &gt; /usr/local/httpd/cgi-bin/cia/resources.conf
  cia              rdb               Pg:cia        schema=cia
</pre>
<p>Fields are whitespace delimited; do not leave a space before the initial 'cia'</p>
<p>(note that if you set DBSTAG_DBIMAP_FILE to the avove file on the command line, you can use the shortened name of <b>cia</b> instead of <b>dbi:Pg:dbname=cia</b>)</p>
<p>You should be able to use the interface via http://localhost/cgi-bin/cia/ubiq.cgi</p>
<p>You can customize this by overriding some of the existing display functions;</p>

<pre>  cat &gt; /usr/local/httpd/cgi-bin/cia/ubiq-customize.pl
  # --- CUSTOM SETTINGS
  {
   no warnings 'redefine';
   
   *g_title = sub {
       &quot;U * B * I * Q - CIA World Factbook&quot;;
   };
   *short_intro = sub {
       &quot;Demo interface to CIA World Factbook&quot;
   };
   add_initfunc(sub {
                   $dbname = 'cia';
                   $schema = 'cia';
               });
  }
</pre>
<p>From here on you can customise the web interface, create new templates, integrate this with other data. Consult DBIx::DBStag and the script <b>ubiq.cgi</b> for further details.</p> <h3>FURTHER EXPLORATION</h3>
<p>This cookbook has focused on an example with relatively simple XML, with only a few layers of nesting.</p>
<p>There is a more complex example you can download from the Mondial project site here: &lt;http://www.dbis.informatik.uni-goettingen.de/Mondial/mondial-2.0.xml&gt;</p>
<p>This also integrates data on cities, which increases the depth of the XML tree.</p>
<p>You could use the tutorial above to try and turn this XML into a database.</p> <h2>WEBSITE</h2>
<p>&lt;http://stag.sourceforge.net&gt;</p> <h2>AUTHOR</h2>
<p>Chris Mungall</p>

<pre>  cjm at fruitfly dot org
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002 Chris Mungall</p>
<p>This module is free software. You may distribute this module under the same terms as perl itself</p>
