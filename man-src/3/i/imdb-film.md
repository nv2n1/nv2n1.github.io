---
title: "IMDB::Film(3)"
name: "imdb-film"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imdb-film/"
description: "IMDB::Film – OO Perl interface to the movies database IMDB."
---

<p>IMDB::Film – OO Perl interface to the movies database IMDB.</p> <h2>SYNOPSIS</h2>
<pre><code>        use IMDB::Film;
        #
        # Retrieve a movie information by its IMDB code
        #
        my $imdbObj = new IMDB::Film(crit =&gt; 227445);
        or
        #
        # Retrieve a movie information by its title
        #
        my $imdbObj = new IMDB::Film(crit =&gt; 'Troy');
        or
        #
        # Parse already stored HTML page from IMDB
        #
        my $imdbObj = new IMDB::Film(crit =&gt; 'troy.html');
        if($imdbObj-&gt;status) {
                print "Title: ".$imdbObj-&gt;title()."\n";
                print "Year: ".$imdbObj-&gt;year()."\n";
                print "Plot Symmary: ".$imdbObj-&gt;plot()."\n";
        } else {
                print "Something wrong: ".$imdbObj-&gt;error;
        }</code></pre><h2>DESCRIPTION</h2> <h3>Overview</h3>
<p>IMDB::Film is an object-oriented interface to the IMDB. You can use that module to retrieve information about film: title, year, plot etc.</p> <h3>Constructor</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Object's constructor. You should pass as parameter movie title or IMDB code.  <pre>        my $imdb = new IMDB::Film(crit =&gt; &lt;some code&gt;);
    </pre> <p>or</p>  <pre>        my $imdb = new IMDB::Film(crit =&gt; &lt;some title&gt;);
    </pre> <p>or 	my $imdb = new IMDB::Film(crit =&gt; &lt;HTML file&gt;);</p> <p>For more infomation about base methods refer to IMDB::BaseClass.</p> </dd> 
<dt><b>_init()</b></dt> 
<dd>Initialize object.</dd>
</dl> <h3>Options</h3>
<dl> 
<dt>year</dt> 
<dd>Define a movie's year. It's useful to use it to get the proper movie by its title:  <pre>        my $imdbObj = new IMDB::Film(crit =&gt; 'Jack', year =&gt; 2003);
        print &quot;Got #&quot; . $imdbObj-&gt;code . &quot; &quot; . $imdbObj-&gt;title . &quot;\n&quot;; #0379836
    </pre> </dd> 
<dt>proxy</dt> 
<dd>defines proxy server name and port:  <pre>        proxy =&gt; 'http://proxy.myhost.com:80'
    </pre> <p>By default object tries to get proxy from environment</p> </dd> 
<dt>debug</dt> 
<dd>switches on debug mode to display useful debug messages. Can be 0 or 1 (0 by default)</dd> 
<dt>cache</dt> 
<dd>indicates use cache or not to store retrieved page content. Can be 0 or 1 (0 by default)</dd> 
<dt>cache_root</dt> 
<dd>specifies a directory to store cache data. By default it use /tmp/FileCache for *NIX OS</dd> 
<dt>cache_exp</dt> 
<dd>specifies an expiration time for cache. By default, it's 1 hour</dd> 
<dt>clear_cache</dt> 
<dd>indicates clear cached data before get request to IMDB.com or not</dd> 
<dt>timeout</dt> 
<dd>specifies a timeout for HTTP connection in seconds (10 sec by default)</dd> 
<dt>user_agent</dt> 
<dd>specifies an user agent for request ('Mozilla/5.0' by default)</dd> 
<dt>full_plot_url</dt> 
<dd>specifies a full plot url for specified movie</dd> 
<dt>host</dt> 
<dd>specifies a host name for IMDB site. By default it's www.imdb.com</dd> 
<dt>query</dt> 
<dd>specifies a query string to get specified movie by its ID. By defualt it's 'title/tt'</dd> 
<dt>search</dt> 
<dd>specifies query string to make a search movie by its title. By default it's 'find?tt=on;mx=20;q=' <p>Example:</p>  <pre>        my $imdb = new IMDB::Film(      crit            =&gt; 'Troy',
                                                                user_agent      =&gt; 'Opera/8.x',
                                                                timeout         =&gt; 2,
                                                                debug           =&gt; 1,
                                                                cache           =&gt; 1,
                                                                cache_root      =&gt; '/tmp/imdb_cache',
                                                                cache_exp       =&gt; '1 d',
                                                        );
    </pre> <p>It'll create an object with critery 'Troy', user agent 'Opera', timeout 2 seconds, debug mode on, using cache with directory '/tmp/imdb_cache' and expiration time in 1 day.</p> </dd>
</dl> <h3>Object Private Methods</h3>
<dl> 
<dt><b>_search_film()</b></dt> 
<dd>Implemets functionality to search film by name.</dd>
</dl> <h3>Object Public Methods</h3>
<dl> 
<dt><b>status()</b></dt> 
<dd>Indicates a status of IMDB object: <p>0 - empty object; 1 - loaded from file; 2 - loaded from internet request; 3 - loaded from cache.</p> </dd> 
<dt><b>status_descr()</b></dt> 
<dd>Return a description for IMDB object status. Can be 'Empty', 'Filed', 'Fresh' and 'Cached':  <pre>        if($film-&gt;status) {
                print &quot;This is a &quot; . $film-&gt;status_descr . &quot; object!&quot;;
        } else {
                die &quot;Cannot retrieve IMDB object!&quot;;
        }
    </pre> </dd> 
<dt><b>title()</b></dt> 
<dd>Retrieve film title from film page. If was got search page instead of film page this method calls method _search_film to get list matched films and continue to process first one:  <pre>        my $title = $film-&gt;title();
    </pre> </dd> 
<dt><b>kind()</b></dt> 
<dd>Get kind of movie:  <pre>        my $kind = $film-&gt;kind();
        Possible values are: 'movie', 'tv series', 'tv mini series', 'video game', 'video movie', 'tv movie', 'episode'.
    </pre> </dd> 
<dt><b>year()</b></dt> 
<dd>Get film year:  <pre>        my $year = $film-&gt;year();
    </pre> </dd> 
<dt><b>connections()</b></dt> 
<dd>Retrieve connections for the movie as an arrays of hashes with folloeing structure  <pre>        { 
                follows                 =&gt; [ { id =&gt; &lt;id&gt;, title =&gt; &lt;name&gt;, year =&gt; &lt;year&gt;, ...,  } ],
                followed_by     =&gt; [ { id =&gt; &lt;id&gt;, title =&gt; &lt;name&gt;, year =&gt; &lt;year&gt;, ...,  } ],
                references              =&gt; [ { id =&gt; &lt;id&gt;, title =&gt; &lt;name&gt;, year =&gt; &lt;year&gt;, ...,  } ],
                referenced_in   =&gt; [ { id =&gt; &lt;id&gt;, title =&gt; &lt;name&gt;, year =&gt; &lt;year&gt;, ...,  } ],
                featured_in     =&gt; [ { id =&gt; &lt;id&gt;, title =&gt; &lt;name&gt;, year =&gt; &lt;year&gt;, ...,  } ],
                spoofed_by              =&gt; [ { id =&gt; &lt;id&gt;, title =&gt; &lt;name&gt;, year =&gt; &lt;year&gt;, ...,  } ],
        }
        my %connections = %{ $film-&gt;connections() };
    </pre> </dd> 
<dt><b>full_companies()</b></dt> 
<dd>Retrieve companies for the movie as an array where each item has following stucture:  <pre>        { 
                production              =&gt; [ { name =&gt; &lt;company name&gt;, url =&gt; &lt;imdb url&gt;, extra =&gt; &lt;specific task&gt; } ],
                distributors    =&gt; [ { name =&gt; &lt;company name&gt;, url =&gt; &lt;imdb url&gt;, extra =&gt; &lt;specific task&gt; } ],
                special_effects =&gt; [ { name =&gt; &lt;company name&gt;, url =&gt; &lt;imdb url&gt;, extra =&gt; &lt;specific task&gt; } ],
                other                   =&gt; [ { name =&gt; &lt;company name&gt;, url =&gt; &lt;imdb url&gt;, extra =&gt; &lt;specific task&gt; } ],
        }
  my %full_companies = %{ $film-&gt;full_companies() };
    </pre> </dd> 
<dt><b>company()</b></dt> 
<dd>Returns a list of companies given for a specified movie:  <pre>  my $company = $film-&gt;company();
    </pre> <p>or</p>  <pre> my @companies = $film-&gt;company();
    </pre> </dd> 
<dt><b>episodes()</b></dt> 
<dd>Retrieve episodes info list each element of which is hash reference for tv series - { id =&gt; &lt;ID&gt;, title =&gt; &lt;Title&gt;, season =&gt; &lt;Season&gt;, episode =&gt; &lt;Episode&gt;, date =&gt; &lt;Date&gt;, plot =&gt; &lt;Plot&gt; }:  <pre>        my @episodes = @{ $film-&gt;episodes() };
    </pre> </dd> 
<dt><b>episodeof()</b></dt> 
<dd>Retrieve parent tv series list each element of which is hash reference for episode - { id =&gt; &lt;ID&gt;, title =&gt; &lt;Title&gt;, year =&gt; &lt;Year&gt; }:  <pre>        my @tvseries = @{ $film-&gt;episodeof() };
    </pre> </dd> 
<dt><b>cover()</b></dt> 
<dd>Retrieve url of film cover:  <pre>        my $cover = $film-&gt;cover();
    </pre> </dd> 
<dt><b>recommendation_movies()</b></dt> 
<dd>Return a list of recommended movies for specified one as a hash where each key is a movie ID in IMDB and value - movie's title:  <pre>        $recommendation_movies = $film-&gt;recommendation_movies();
    </pre> <p>For example, the list of recommended movies for Troy will be similar to that:</p>  <pre>        __DATA__
        $VAR1 = {                                                                                                                                 
          '0416449' =&gt; '300',                                                                                                             
          '0167260' =&gt; 'The Lord of the Rings: The Return of the King',                                                                   
          '0442933' =&gt; 'Beowulf',                                                                                                         
          '0320661' =&gt; 'Kingdom of Heaven',                                                                                               
          '0172495' =&gt; 'Gladiator'                                                                                                        
        };
    </pre> </dd> 
<dt><b>directors()</b></dt> 
<dd>Retrieve film directors list each element of which is hash reference - { id =&gt; &lt;ID&gt;, name =&gt; &lt;Name&gt; }:  <pre>        my @directors = @{ $film-&gt;directors() };
    </pre> </dd> 
<dt><b>writers()</b></dt> 
<dd>Retrieve film writers list each element of which is hash reference - { id =&gt; &lt;ID&gt;, name =&gt; &lt;Name&gt; }:  <pre>        my @writers = @{ $film-&gt;writers() };
    </pre> <p>&lt;I&gt;Note: this method returns Writing credits from movie main page. It maybe not contain a full list!&lt;/I&gt;</p> </dd> 
<dt><b>genres()</b></dt> 
<dd>Retrieve film genres list:  <pre>        my @genres = @{ $film-&gt;genres() };
    </pre> </dd> 
<dt><b>tagline()</b></dt> 
<dd>Retrieve film tagline:  <pre>        my $tagline = $film-&gt;tagline();
    </pre> </dd> 
<dt><b>plot()</b></dt> 
<dd>Returns a movie plot:  <pre>        my $plot = $film-&gt;plot;
    </pre> </dd> 
<dt><b>storyline()</b></dt> 
<dd>Retrieve film plot summary:  <pre>        my $storyline = $film-&gt;storyline();
    </pre> </dd> 
<dt><b>rating()</b></dt> 
<dd>In scalar context returns film user rating, in array context returns film rating, number of votes and info about place in TOP 250 or some other TOP and avards:  <pre>        my $rating = $film-&gt;rating();
        or
        my($rating, $vnum, $avards) = $film-&gt;rating();
        print &quot;RATING: $rating ($vnum votes)&quot;;
    </pre> <p>Note, that $avards is array reference where the first elemen is a TOP info if so, and the next element is other avards - Oscar, nominations and etc</p> </dd> 
<dt><b>cast()</b></dt> 
<dd>Retrieve film cast list each element of which is hash reference - { id =&gt; &lt;ID&gt;, name =&gt; &lt;Full Name&gt;, role =&gt; &lt;Role&gt; }:  <pre>        my @cast = @{ $film-&gt;cast() };
    </pre> <p>&lt;I&gt; Note: this method retrieves a cast list first billed only! &lt;/I&gt;</p> </dd> 
<dt><b>duration()</b></dt> 
<dd>In the scalar context it retrieves a film duration in minutes (the first record):  <pre>        my $duration = $film-&gt;duration();
    </pre> <p>In array context it retrieves all movie's durations:</p>  <pre>        my @durations = $film-&gt;duration();
    </pre> </dd> 
<dt><b>country()</b></dt> 
<dd>Retrieve film produced countries list:  <pre>        my $countries = $film-&gt;country();
    </pre> </dd> 
<dt><b>language()</b></dt> 
<dd>Retrieve film languages list:  <pre>        my $languages = $film-&gt;language();
    </pre> </dd> 
<dt><b>also_known_as()</b></dt> 
<dd>Retrieve AKA information as array, each element of which is string:  <pre>        my $aka = $film-&gt;also_known_as();
        print map { &quot;$_\n&quot; } @$aka;
    </pre> </dd> 
<dt><b>trivia()</b></dt> 
<dd>Retrieve a movie trivia:  <pre>        my $trivia = $film-&gt;trivia();
    </pre> </dd> 
<dt><b>goofs()</b></dt> 
<dd>Retrieve a movie goofs:  <pre>        my $goofs = $film-&gt;goofs();
    </pre> </dd> 
<dt><b>awards()</b></dt> 
<dd>Retrieve a general information about movie awards like 1 win &amp; 1 nomination:  <pre>        my $awards = $film-&gt;awards();
    </pre> </dd> 
<dt><b>mpaa_info()</b></dt> 
<dd>Return a MPAA for the specified move:  <pre>        my mpaa = $film-&gt;mpaa_info();
    </pre> </dd> 
<dt><b>aspect_ratio()</b></dt> 
<dd>Returns an aspect ratio of specified movie:  <pre>        my $aspect_ratio = $film-&gt;aspect_ratio();
    </pre> </dd> 
<dt><b>summary()</b></dt> 
<dd>Retrieve film user summary:  <pre>        my $descr = $film-&gt;summary();
    </pre> </dd> 
<dt><b>certifications()</b></dt> 
<dd>Retrieve list of film certifications each element of which is hash reference - { country =&gt; certificate }:  <pre>        my @cert = $film-&gt;certifications();
    </pre> </dd> 
<dt>full_plot</dt> 
<dd>Return full movie plot.  <pre>        my $full_plot = $film-&gt;full_plot();
    </pre> </dd> 
<dt><b>official_sites()</b></dt> 
<dd>Returns a list of official sites of specified movie as array reference which contains hashes with site information - URL =&gt; Site Title:  <pre>        my $sites = $film-&gt;official_sites();
        for(@$sites) {
                print &quot;Site name - $_-&gt;{title}; url - $_-&gt;{url}\n&quot;;
        }
    </pre> </dd> 
<dt><b>release_dates()</b></dt> 
<dd>Returns a list of release dates of specified movie as array reference:  <pre>        my $sites = $film-&gt;release_dates();
        for(@$sites) {
                print &quot;Country - $_-&gt;{country}; release date - $_-&gt;{date}; info - $_-&gt;{info}\n&quot;;
        }
    </pre> <p>Option info contains additional information about release - DVD premiere, re-release, restored version etc</p> </dd> 
 
<dd>Retrieve a list of plot keywords as an array reference:  <pre>        my $plot_keywords = $film-&gt;plot_keywords();
        for my $keyword (@$plot_keywords) {
                print &quot;keyword: $keyword\n&quot;;
        }
    </pre> </dd>
</dl> <h3>Class Variables</h3>
<dl> 
<dt>%FIELDS</dt> 
<dd>Contains list all object's properties. See description of pragma &quot;fields&quot;.</dd> 
<dt>@FILM_CERT</dt> 
<dd>Matches USA film certification notation and age.</dd>
</dl> <h2>EXPORTS</h2>
<p>Nothing</p> <h2>HOWTO CACTH EXCEPTIONS</h2>
<p>If it's needed to get information from IMDB for a list of movies in some case it can be returned critical error:</p>

<pre>        [CRITICAL] Cannot retrieve page: 500 Can't read entity body ...
</pre>
<p>To catch an exception can be used eval:</p>

<pre>        for my $search_crit (&quot;search_crit1&quot;, &quot;search_crit2&quot;, ..., &quot;search_critN&quot;) {
        my $ret;
        eval {
                $ret = new IMDB::Film(crit =&gt; &quot;$search_crit&quot;) || print &quot;UNKNOWN ERROR\n&quot;;
        };
        if($@) {
                # Opsssss! We got an exception!
                print &quot;EXCEPTION: $@!&quot;;
                next;
        }
        }
</pre> <h2>BUGS</h2>
<p>Please, send me any found bugs by email: stepanov.michael@gmail.com or create a bug report: http://rt.cpan.org/NoAuth/Bugs.html?Dist=IMDB-Film</p> <h2>SEE ALSO</h2>
<p>IMDB::Persons IMDB::BaseClass WWW::Yahoo::Movies IMDB::Movie HTML::TokeParser</p>
<p>http://videoguide.sf.net</p> <h2>AUTHOR</h2>
<p>Michael Stepanov AKA nite_man (stepanov.michael@gmail.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2007, Michael Stepanov. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 1522:</dt> 
<dd>Expected text after =item, not a bullet</dd>
</dl>
