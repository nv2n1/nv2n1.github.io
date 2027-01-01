---
title: "catmandu(1)"
name: "catmandu"
section: "1"
letter: "c"
url: "/docs/linux/man/1-catmandu/"
description: "catmandu – LibreCat command line tools"
---

<p>catmandu – LibreCat command line tools</p> <h2>SYNOPSIS</h2>
<pre><code> catmandu [-D|-D2|-D3] [-I path] [-L path] [COMMAND] [-?hqv] [long options...] [ARGS]
 catmandu --version
 catmandu help
 # convert
 catmandu convert JSON to YAML &lt; file.json
 catmandu convert YAML to JSON &lt; file.yaml
 catmandu convert YAML &lt; file.yaml # 'to JSON' is implicit
 catmandu convert MARC &lt; records.mrc
 catmandu convert MARC --fix 'marc_map(245,title)' &lt; records.mrc
 catmandu convert MARC --fix myfixes.txt &lt; records.mrc
 catmandu convert OAI --url https://biblio.ugent.be/oai
 catmandu convert SRU --base http://www.unicat.be/sru --query dna
 # import
 catmandu import JSON to MongoDB --database_name mydb &lt; records.json
 catmandu import MARC to MongoDB --database_name mydb &lt; records.mrc
 catmandu import MARC to ElasticSearch --index_name mydb &lt; records.mrc
 catmandu import MARC to ElasticSearch --index_name mydb --fix 'marc_map("245a","title")' &lt; records.mrc
 # export
 catmandu export MongoDB --database_name mydb --bag data to JSON
 catmandu export MongoDB --database_name mydb --bag data to JSON --fix 'retain("_id")'
 catmandu export Solr --url http://localhost:8983/solr to JSON
 catmandu export ElasticSearch --index_name mydb to JSON
 # copy
 catmandu copy MongoDB --database_name mydb to ElasticSearch --index_name mydb 
 # show the contents of catmandu.yml
 catmandu config   
 # count items in a store
 catmandu count test1
 # delete items from store
 catmandu delete test1 -q 'title:"My Rabbit"'
 # run a fix script
 $ catmandu run myfixes.fix
 # or, create an executable fix script
 $ cat myfixes.fix
 #!/usr/local/bin/catmandu run
 do importer(OAI,url:"http://biblio.ugent.be/oai")
    retain(_id)
 end
 $ chmod 755 myfixes.fix
 $ ./myfixes.fix
 
 # configuration
 $ cat catmandu.yml
 ---
 store:
  test1:
   package: MongoDB
   options:
    database_name: mydb
 catmandu import JSON to test1 &lt; records.json
 # show installed commands
 $ catmandu info
 $ catmandu info --namespace XML</code></pre><h2>COMMANDS</h2> <h3>help COMMAND</h3>
<p>Documentation about command line options.</p> <h3>config</h3>
<p>Display the contents of the catmandu.yml files in your project.</p> <h3>convert IMPORTER [OPTIONS] [[--fix FIX]] to EXPORTER [OPTIONS]</h3>
<p>Convert data from one format to another format with help of Catmandu::Importers and Catmandu::Exporters. All options given on the command line will be send to the Importer or Exporter as initialization parameters. E.g.</p>

<pre> catmandu convert OAI --url BASEURL --metadataPrefx PREFIX \
                  to \
                  CSV --header 1 --sep_char '|'
</pre>
<p>Look at the documentation of all the importers and exporters to see which options are available.</p>
<p>All importers accept one or more --fix options with the name of a fix file or file command.</p>

<pre> catmandu convert JSON --fix fixes.txt
 catmandu convert JSON --fix 'remove_field(abc)'
</pre>
<p>The JSON exporter is implicit and is optional.</p>

<pre> catmandu convert YAML to JSON
 catmandu convert YAML # shorter
</pre> <h3>copy STORE [OPTIONS] [-q QUERY] [--limit LIMIT] [[--fix FIX]] to STORE [OPTIONS]</h3>
<p>Copy items from one Catmandu::Store to another. All options given on the command line will be send to the Stores as initialization parameters. Optionally a QUERY and LIMIT can be provided to selectively export items from the Store. Optionally a FIX can be provided to be executed on all the items before they are stored.</p> <h3>count STORE [OPTIONS]</h3>
<p>Count the number of items in a Catmandu::Store. All options given on the command line will be send to the store as initialization parameters. E.g.</p>

<pre> catmandu count MongoDB --database_name mydb --bag data
</pre> <h3>delete STORE [OPTIONS] [-q QUERY]</h3>
<p>Delete items from a Catmandu::Store. All options given on the command line will be send to the store as initialization parameters. Optionally a QUERY can be provided to select the items to delete. E.g.</p>

<pre> catmandu delete MongoDB --database_name mydb --bag data -q &quot;title:Delete me&quot;
</pre> <h3>export STORE [OPTIONS] [-q QUERY] [--limit LIMIT] [[--fix FIX]] to EXPORTER [OPTIONS]</h3>
<p>Export items from a Catmandu::Store using a Catmandu::Exporter. All options given on the command line will be send to the Store or Exporter as initialization parameters. Optionally a QUERY and LIMIT can be provided to selectively export items from the Store. Optionally a FIX can be provided to be executed on all the items before they are exporter by the exporter.</p>
<p>E.g.</p>

<pre> catmandu export MongoDB --database_name mydb --bag data -q &quot;title:Perl&quot;
</pre> <h3>import IMPORTER [OPTIONS] [[--fix FIX]] to STORE [OPTIONS]</h3>
<p>Import items from a Catmandu::Importer to a Catmandu::Store. All options given on the command line will be send to the Importer or Store as initialization parameters. Optionally a FIX can be provided to be executed on all the items before they are stored into the Store.</p>

<pre> catmandu import JSON to MongoDB --database_name mydb &lt; records.json
</pre> <h3>info [OPTIONS]</h3>
<p>List installed Catmandu modules (importers, exporters, stores, and fixes).</p> <h3>run [FIX]</h3>
<p>Execute a fix script or run an interactive Fix shell.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>Verbose output. This includes progress of operations.</dd> 
<dt>-h</dt> 
 
<dt>-?</dt> 
 
<dt>--lib-path PATH</dt> 
 
<dt>-I</dt> 
<dd>Specifies Perl library include paths, like perl's -I option. This option is repeatable.</dd> 
<dt>--load-path PATH</dt> 
 
<dt>-L PATH</dt> 
<dd>Search upwards from this path for configuration files and accompanying lib directories. This option is repeatable.</dd> 
<dt>--var [NAME]=[VALUE]</dt> 
<dd>Catmandu such as convert, import and export accept command line variables that can be read by any fix script provided. For instance, if provenance information need to be added to the output, then this can be provided via the command line:  <pre>     $ catmandu convert MARC --fix myfixes.txt --var source=Springer --var date=2016 &lt; data.mrc
    </pre> <p>with myfixes.txt a file like:</p>  <pre>     add_field(source,{{source}})
     add_field(data,{{date}})
     ...(other fixes)...
    </pre> </dd> 
<dt>--debug [LEVEL]</dt> 
 
<dt>-D[LEVEL]</dt> 
<dd>Set the debugging level for Catmandu. LEVEL is one of:  <pre>    1 - WARN messages
    2 - INFO messages
    3 - DEBUG messages
    </pre> <p>Requires an installation of Log::Log4perl and Log::Any::Adapter::Log4perl. By default an internal log4perl configuration file is used that sends all debug messages to stderr. Optionally in the catmandu.yml the path to a log4perl configuration file can be set. E.g.</p>  <pre>    catmandu.yml:
    log4perl: /etc/log4perl.conf
    or
    log4perl: &quot;
     log4perl.category.Catmandu=$level,$appender
         log4perl.appender.STDOUT=Log::Log4perl::Appender::Screen
         log4perl.appender.STDOUT.stderr=0
         log4perl.appender.STDOUT.utf8=1
         log4perl.appender.STDOUT.layout=PatternLayout
         log4perl.appender.STDOUT.layout.ConversionPattern=%d [%P] - %p %l %M time=%r : %m%n
         log4perl.appender.STDERR=Log::Log4perl::Appender::Screen
         log4perl.appender.STDERR.stderr=0
         log4perl.appender.STDERR.utf8=1
         log4perl.appender.STDERR.layout=PatternLayout
         log4perl.appender.STDERR.layout.ConversionPattern=%d [%P] - %l : %m%n
    &quot;
    </pre> <p>See also Catmandu::Logger to enable logging for your own Catmandu packages.</p> </dd>
</dl> <h2>DATA OPTIONS</h2>
<dl> 
<dt>--fix EXPRESSION</dt> 
 
<dt>--fix FILE</dt> 
<dd>When exporting or storing apply a fix EXPRESSION or all the fixes in FILE on each item. This option is repeatable.</dd> 
<dt>--start NUM</dt> 
<dd>When exporting or storing data skip the first NUM items.</dd> 
<dt>--total NUM</dt> 
<dd>When exporting of storing data process only a total NUM of items.</dd> 
<dt>--replace</dt> 
<dd>When storing data first delete all the items in the Store or Bag.</dd> 
<dt>--query QUERY</dt> 
 
<dt>--cql-query QUERY | -q QUERY</dt> 
<dd>When a Store is searchable execute and return the results. Using the --cql-query or -q option the CQL query language can be used (if supported).</dd> 
<dt>--sort SORT</dt> 
 
<dt>--sru-sortkeys SORT</dt> 
<dd>Set the sort order for the results returned from a searchable Store. --sru-sortkeys is only available if the Store supports CQL.</dd> 
<dt>--limit NUM</dt> 
<dd>Limit the number of results returned from the searchable results to NUM.</dd> 
<dt>--count</dt> 
<dd>Report the number of items processed.</dd> 
<dt>--version</dt> 
<dd>Return the installed version of Catmandu.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Importer Catmandu::Exporter Catmandu::Store Catmandu::MARC Catmandu::OAI Catmandu::MongoDB Catmandu::Solr Catmandu::ElasticSearch</p>
