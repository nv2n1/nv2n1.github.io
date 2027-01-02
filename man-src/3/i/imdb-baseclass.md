---
title: "IMDB::BaseClass(3)"
name: "imdb-baseclass"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imdb-baseclass/"
description: "IMDB::BaseClass – a base class for IMDB::Film and IMDB::Persons."
---

<p>IMDB::BaseClass – a base class for IMDB::Film and IMDB::Persons.</p> <h2>SYNOPSIS</h2>
<pre><code>  use base qw(IMDB::BaseClass);</code></pre><h2>DESCRIPTION</h2>
<p>IMDB::BaseClass implements a base functionality for IMDB::Film and IMDB::Persons.</p> <h3>Constructor and initialization</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Object's constructor. You should pass as parameter movie title or IMDB code.  <pre>        my $imdb = new IMDB::Film(crit =&gt; &lt;some code&gt;);
    </pre> <p>or</p>  <pre>        my $imdb = new IMDB::Film(crit =&gt; &lt;some title&gt;);
    </pre> <p>Also, you can specify following optional parameters:</p>  <pre>        - proxy - define proxy server name and port;
        - debug - switch on debug mode (on by default);
        - cache - cache or not of content retrieved pages.
    </pre> </dd> 
<dt><b>_init()</b></dt> 
<dd>Initialize object. It gets list of service class properties and assign value to them from input parameters or from the hash with default values.</dd> 
<dt><b>user_agent()</b></dt> 
<dd>Define an user agent for HTTP request. It's 'Mozilla/5.0' by default. For more information refer to LWP::UserAgent.</dd> 
<dt><b>timeout()</b></dt> 
<dd>Define a timeout for HTTP request in seconds. By default it's 10 sec. For more information refer to LWP::UserAgent.</dd> 
<dt><b>code()</b></dt> 
<dd>Get IMDB film code.  <pre>        my $code = $film-&gt;code();
    </pre> </dd> 
<dt><b>id()</b></dt> 
<dd>Get IMDB film id (actually, it's the same as code).  <pre>        my $id = $film-&gt;id();
    </pre> </dd> 
<dt><b>_proxy()</b></dt> 
<dd>Store address of proxy server. You can pass a proxy name as parameter into object constructor:  <pre>        my $imdb = new IMDB::Film(code =&gt; 111111, proxy =&gt; 'my.proxy.host:8080');
    </pre> <p>or you can define environment variable 'http_host'. For exanple, for Linux you shoud do a following:</p>  <pre>        export http_proxy=my.proxy.host:8080
    </pre> </dd> 
<dt><b>_cache()</b></dt> 
<dd>Store cache flag. Indicate use file cache to store content page or not:  <pre>        my $imdb = new IMDB::Film(code =&gt; 111111, cache =&gt; 1);
    </pre> </dd> 
<dt>_clear_cache</dt> 
<dd>Store flag clear_cache which is indicated clear exisisting cache or not (false by default):  <pre>        my $imdb = new IMDB::Film(code =&gt; 111111, cache =&gt; 1, clear_cache =&gt; 1);
    </pre> </dd> 
<dt><b>_cacheObj()</b></dt> 
<dd>In case of using cache, we create new Cache::File object and store it in object's property. For more details about Cache::File please see Cache::Cache documentation.</dd> 
<dt><b>_cache_exp()</b></dt> 
<dd>In case of using cache, we can define value time of cache expire.  <pre>        my $imdb = new IMDB::Film(code =&gt; 111111, cache_exp =&gt; '1 h');
    </pre> <p>For more details please see Cache::Cache documentation.</p> </dd> 
<dt><b>_host()</b></dt> 
<dd>Store IMDB host name. You can pass this value in object constructor:  <pre>        my $imdb = new IMDB::Film(code =&gt; 111111, host =&gt; 'us.imdb.com');
    </pre> <p>By default, it uses 'www.imdb.com'.</p> </dd> 
<dt><b>_query()</b></dt> 
<dd>Store query string to retrieve film by its ID. You can define different value for that:  <pre>        my $imdb = new IMDB::Film(code =&gt; 111111, query =&gt; 'some significant string');
    </pre> <p>Default value is 'title/tt'.</p> <p><b>Note: this is a mainly service parameter. So, there is no reason to pass it in the</b> <b>real case.</b></p> </dd> 
<dt><b>_search()</b></dt> 
<dd>Store search string to find film by its title. You can define different value for that:  <pre>        my $imdb = new IMDB::Film(code =&gt; 111111, seach =&gt; 'some significant string');
    </pre> <p>Default value is 'Find?select=Titles&amp;for='.</p> </dd> 
<dt><b>_debug()</b></dt> 
<dd>Indicate to use DEBUG mode to display some debug messages:  <pre>        my $imdb = new IMDB::Film(code =&gt; 111111, debug =&gt; 1);
    </pre> <p>By default debug mode is switched off.</p> </dd> 
<dt><b>_content()</b></dt> 
<dd>Connect to the IMDB, retrieve page according to crit: by film IMDB ID or its title and store content of that page in the object property. In case using cache, first check if page was already stored in the cache then retrieve page from the cache else store content of the page in the cache.</dd> 
<dt><b>_parser()</b></dt> 
<dd>Setup HTML::TokeParser and store. To have possibility to inherite that class we should every time initialize parser using stored content of page. For more information please see HTML::TokeParser documentation.</dd> 
<dt><b>_get_simple_prop()</b></dt> 
<dd>Retrieve a simple movie property which surrownded by &lt;B&gt;.</dd> 
<dt><b>matched()</b></dt> 
<dd>Retrieve list of matched films each element of which is hash reference - { id =&gt; &lt;Film ID&gt;, title =&gt; &lt;Film Title&gt;:  <pre>        my @matched = @{ $film-&gt;matched() };
    </pre> <p>Note: if movie was matched by title unambiguously it won't be present in this array!</p> </dd> 
<dt><b>error()</b></dt> 
<dd>Return string which contains error messages separated by \n:  <pre>        my $errors = $film-&gt;error();
    </pre> </dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing</p> <h2>BUGS</h2>
<p>Please, send me any found bugs by email: stepanov.michael@gmail.com.</p> <h2>SEE ALSO</h2>
<p>IMDB::Persons IMDB::Film WWW::Yahoo::Movies HTML::TokeParser</p> <h2>AUTHOR</h2>
<p>Mikhail Stepanov AKA nite_man (stepanov.michael@gmail.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2007, Mikhail Stepanov. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
