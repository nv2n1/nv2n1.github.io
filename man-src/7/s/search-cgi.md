---
title: "search.cgi(7)"
name: "search-cgi"
section: "7"
letter: "s"
url: "/docs/linux/man/7-search-cgi/"
description: "search.cgi – Example Perl program for searching with Swish-e and SWISH::API"
---

<p>search.cgi -- Example Perl program for searching with Swish-e and SWISH::API</p> <h2>DESCRIPTION</h2>
<p>This is a very simple program that shows how to use the SWISH::API module in a CGI script or mod_perl handler using Template-Toolkit to generate output. This program is intended for programmers that want to create a custom search script.</p>
<p>Unlike <i>swish.cgi</i> this script does not have many features, and provides no external configuration (with the execption of a few config options under mod_perl). So don't ask why it doesn't do something. The point is that this script is used as a starting point that YOU customize.</p> <h2>REQUIREMENTS</h2>
<p>You must have swish-e and the SWISH::API module installed. See the README and INSTALL documents in the swish-e distribution. As of this writing SWISH::API is part of the swish-e distribution, but in the future may be provided as a separate package (provided on the CPAN). In either case SWISH::API is a separate installation procedure from installing swish-e. The Storable module is also required if using mod_perl.</p>
<p>This program does require that some modules are installed from CPAN. You will need Template-Toolkit and HTML::FillInForm (which depends on HTML::Parser). How those are installed depends on your computer's packaging system.</p>
<p>You will need a web server, obviously. The discussion below assumes Apache is used. If you are using MS IIS take note that IIS works differently in a number of ways.</p> <h2>OVERVIEW</h2>
<p>The <i>search.cgi</i> script and related templates are installed when swish-e is installed. <i>search.cgi</i> is installed in $prefix/lib/swish-e/ and templates are installed in $prefix/share/swish-e/templates/. $prefix is /usr/local by default but can be changed when running the swish-e <i>configure</i> script. Upon installation <i>search.cgi</i> is updated with correct paths to your perl binary and</p>
<p>When running as a CGI script <i>search.cgi</i> is copied or symlinked to the location of your CGI scripts (or any directory that allows CGI scripts). By default, the <i>search.cgi</i> script looks for the index <i>index.swish-e</i> in the current directory (that's what the web server considers the current directory). On Apache running mod-cgi that's the same place as the script. On IIS it's not. If your index is elsewhere you will need to modify the script.</p>
<p>The script works by parsing the query, calling SWISH::API to run the actual search, then calls Template-Toolkit to generate the ouput.</p>
<p>The script calls the <i>search.tt</i> template. This template generates the query form and the search results. The <i>search.tt</i> template uses a Template-Toolkit &quot;WRAPPER&quot; function to wrap the search form and results in your site's design. This design is in the <i>page_layout</i> template. The idea is if you use Template-Toolkit to manage your entire site then your entire site would be formatted by the same <i>page_layout</i> template. The <i>page_layout</i> template calls two other templates <i>common_header</i> and <i>common_footer</i> to generate a common header and footer for the site. Those are just demonstrating Template-Toolkit's features.</p>
<p>The <i>page_layout</i> page only defines the basic structure of the site. The true design of the site is managed by style sheets. <i>style.css</i> defines the basic layout and <i>markup.css</i> sets fonts and colors.</p>
<p>Note: these style sheets are included directly in the output of the CGI script. In production the style sheets would be stored as separate style sheet files and imported by the browser instead of directly included in the search results page.</p>
<p>See the section MOD_PERL below for more on templates.</p>
<p>Highlighting of search terms is provided by the SWISH::PhraseHighlight module. That is a very slow module, so you may wish to disable it if you expect a lot of traffic.</p> <h2>INSTALLATION EXAMPLE</h2>
<p>Enough talking, sometimes it's nice to see a complete example. Below swish-e is installed in the default location (/usr/local). The &quot;$&quot; is a normal user prompt, where &quot;#&quot; is a root prompt. Use ./configure --prefix to install in another location (e.g. if you do not have root access).</p>
<p>Download and install swish-e</p>

<pre>    $ wget -q http://swish-e.org/Download/latest.tar.gz
    $ tar zxf latest.tar.gz
    $ cd swish-e-2.x.x
    $ (./configure &amp;&amp; make) &gt;/dev/null
    $ make check
    $ su
    # make install
    # exit
</pre>
<p>Install SWISH::API</p>

<pre>    $ cd perl
    $ perl Makefile.PL &amp;&amp; make &amp;&amp; make test
    $ su
    # make install
    $ exit
</pre>
<p>Install requried Perl modules. You can install via RPMs, Debs or directly from the CPAN or by using the CPAN shell.</p>

<pre>    # su
    # perl -MCPAN -e 'install Template'
    # perl -MCPAN -e 'install HTML::FillInForm'
    # exit
</pre>
<p>Now setup the script in someplace that allows CGI scripts.</p>

<pre>    $ cd $HOME/apache
    $ ln -s /usr/local/lib/swish-e/search.cgi .
    $ cat .htaccess
    deny from all
    &lt;files search.cgi&gt;
        allow from all
        SetHandler cgi-script
        Options +ExecCGI
    &lt;/files&gt;
</pre>
<p>Create an index</p>

<pre>    $ cat swish.config
    IndexOnly .htm .html
    DefaultContents HTML*
    StoreDescription HTML* &lt;body&gt;
    metanames swishtitle swishdocpath
    $ swish-e -c swish.config -i /usr/share/doc/apache-doc/manual
</pre>
<p>Test the index and the CGI script:</p>

<pre>    $ swish-e -w apache -m1 | grep hits
    # Number of hits: 152
    $ lynx -dump http://localhost/apache/search.cgi?query=apache | grep hits
        Showing page 1 (1 - 10 of 152 hits) [3]Next
              'hits' =&gt; 152,
</pre>
<p>Now, the above isn't very helpful because the Apache documentation indexed is not in the web space. You would likely index content available on your web site.</p> <h2>Using with SpeedyCGI</h2>
<p>Perl CGI script must be compiled for each request. SpeedyCGI is a tool to speed up scripts by running them persistently. To run <i>search.cgi</i> with SpeedyCGI install the program (you can Google, right?) and then change the first line of <i>search.cgi</i> to run the <i>speedy</i> program.</p>
<p>For example:</p>

<pre>    #!/usr/bin/speedy -w
</pre> <h2>Using with MOD_PERL</h2>
<p>This script can be run directly as a mod_perl handler, and the same code can be used to run multiple sites by using separate Location directives and passing in a &quot;site id.&quot; The script caches in memory different configurations based on this site id.</p>
<p>Below is a complete httpd.conf file. It requires an Apache httpd that has mod_perl compiled in statically. It runs mod_perl on a high port (port 5000) listening to all interfaces.</p>
<p>For testing I put this config file in a directory along with <i>search.cgi</i>, but that's just done to make the example simple (i.e. so I don't have to show any absolute paths). Normally the httpd.conf and the swish.cgi &quot;module&quot; would be in separate locations.</p>

<pre>    # httpd.conf -- test file for search.cgi as mod_perl handler
    &lt;ifModule mod_so.c&gt;
        LoadModule mime_module /usr/lib/apache/1.3/mod_mime.so
    &lt;/IfModule&gt;
    ErrorLog swish_error_log
    PidFile swish_httpd.pid
    Listen *:5000
    &lt;perl&gt;
        push @PerlSetVar, [
            index  =&gt; Apache-&gt;server_root_relative( 'index.swish-e'),
        ];
        $DocumentRoot =  Apache-&gt;server_root_relative;
        require &quot;search.cgi&quot;;
    &lt;/perl&gt;
    NameVirtualHost *:5000
    &lt;VirtualHost *:5000&gt;
        ServerName localhost
        &lt;Location /search&gt;
            SetHandler  perl-script
            PerlHandler SwishAPISearch
        &lt;/Location&gt;
        &lt;Location /othersite&gt;
            SetHandler perl-script
            PerlHandler SwishAPISearch
            # Define this site
            PerlSetVar  site_id othersite
            PerlSetVar  title &quot;Some other Site&quot;
        &lt;/Location&gt;
    &lt;/VirtualHost&gt;
</pre>
<p>The server is started using this command:</p>

<pre>    $ /usr/sbin/apache-perl -d $(pwd) -f $(pwd)/httpd.conf
</pre>
<p>which says to use the current directory as the ServerRoot. (See comments below.) Stop the server like:</p>

<pre>    $ kill `cat swish_httpd.pid`
</pre>
<p>Then access either:</p>

<pre>    http://localhost:5000/search
    http://localhost:5000/othersite
</pre>
<p>A few Notes:</p>
<p>I like test configurations to not care where things are located. Thus, the above httpd.conf does a few tricks in the &quot;Perl Section&quot; shown.</p>
<p>First, mod_perl, unlike CGI, doesn't set the working directory. So, the index file name must be absolute. This is accomplished by a PerlSetVar entry building the index file name from the ServerRoot.</p>
<p>Second, the DocumentRoot is set to the same as the ServerRoot. The DocumentRoot needs to be set so search.cgi can figure out the path to the script (for creating next and previous links).</p>
<p>Third, the script is loaded by a &quot;require&quot; statement. This works only because the current directory &quot;.&quot; is in Perl's @INC path at Apache start up time and <i>search.cgi</i> is also in the current directory. Normally, set PERL5LIB on server startup or use a &quot;use lib&quot; line in your startup.pl file to point to the location of search.cgi.</p>
<p>The &quot;PerlSetVar&quot; lines pass config information into the script. Note that they can be set globally or specific to a given Location.</p>
<p>The following config options are currently available:</p>
<dl> 
<dt>site_id</dt> 
<dd>The site_id options allow caching of configurations on a per-site basis. It's overkill in this example, but normally you might have expensive configuration processes that you might want to do only once. But, since there is caching by this id it's a good id to set a site_id if using more than one Location directive.</dd> 
<dt>index</dt> 
<dd>This specifies the index file to use. The index file needs to be absolute as discussed above. Example:  <pre>    PerlSetVar index /usr/share/swish/site.index
    </pre> </dd> 
<dt>title</dt> 
<dd>This options sets the title that's passed into the template.</dd> 
<dt>template</dt> 
<dd>Sets the file name of the template use to generate the form. This might be useful if you want an &quot;advanced&quot; form, for example.</dd> 
<dt>template_path</dt> 
<dd>This can be used to update the path where templates are searched. Useful if you wish to override templates.</dd> 
<dt>page_size</dt> 
<dd>This allow changing the default number of results shown per page.</dd>
</dl> <h2>SUPPORT</h2>
<p>Not much support is provided. But what support is provided is ONLY provided via the Swish-e discussion list.</p>

<pre>    http://swish-e.org/
</pre> <h2>AUTHOR</h2>
<p>Bill Moseley</p> <h2>LICENSE</h2>
<p>Copyright 2003, 2004 Bill Moseley. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>SWISH::API, Template, HTML::FillInForm</p>
