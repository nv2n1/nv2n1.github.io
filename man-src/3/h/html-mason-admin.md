---
title: "HTML::Mason::Admin(3)"
name: "html-mason-admin"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-admin/"
description: "HTML::Mason::Admin – Mason Administrator's Manual"
---

<p>HTML::Mason::Admin – Mason Administrator's Manual</p> <h2>DESCRIPTION</h2>
<p>This manual is written for the sysadmin/webmaster in charge of installing, configuring, or tuning a Mason system. The bulk of the documentation assumes that you are using mod_perl. See RUNNING OUTSIDE OF MOD_PERL for more details. For more details on mod_perl, visit the mod_perl website at http://perl.apache.org/.</p> <h2>SITE CONFIGURATION METHODS</h2>
<p>Mason includes a module specifically designed to integrate Mason and mod_perl (1 and 2), &quot;HTML::Mason::ApacheHandler&quot;. By telling mod_perl to hand content requests to this module, you can use Mason to generate web pages. There are two ways to configure Mason under mod_perl.</p>
<ul> <li>Basic <p>Mason provides reasonable default behavior under mod_perl, so using Mason can be as simple as adding two directives to your Apache configuration file. Throughout this document, we will assume that your Apache configuration file is called <i>httpd.conf</i>. By adding more configuration parameters to this file you can implement more complex behaviors.</p> </li> <li>Advanced <p>If the basic method does not provide enough flexibility for you, you can wrap Mason in a custom mod_perl handler. The wrapper code you write can create its own Mason objects, or it can take advantage of <i>httpd.conf</i> configuration parameters and let Mason create the objects it needs by itself.</p> </li>
</ul>
<p>We recommend that you start with the basic method and work your way forward as the need for flexibility arises.</p>
<p>Mason is very flexible, and you can replace parts of it by creating your own classes. This documentation assumes that you are simply using the classes provided in the Mason distribution. Subclassing is covered in the Subclassing document. The two topics are orthogonal, as you can mix the configuration techniques discussed here with your own custom subclasses.</p> <h2>BASIC CONFIGURATION VIA httpd.conf DIRECTIVES</h2>
<p>The absolutely most minimal configuration looks like this:</p>

<pre>    PerlModule HTML::Mason::ApacheHandler
    &lt;Location /&gt;
      SetHandler   perl-script
      PerlHandler  HTML::Mason::ApacheHandler
    &lt;/Location&gt;
</pre>
<p>This configuration tells Apache to serve all URLs through Mason (see the next section for a more realistic strategy). We use the PerlModule line to tell mod_perl to load Mason once at startup time, saving time and memory. This example does not set any Mason configuration parameters, so Mason uses its default values.</p>
<p>If this is your first time installing and using Mason, we recommend that you use the above configuration in a test webserver to start with. This will let you play with Mason under mod_perl with a minimum of fuss. Once you've gotten this working, then come back and read the rest of the document for further possibilities.</p> <h3>Controlling Access via Filename Extension</h3>
<p>As it turns out, serving every URL through Mason is a bad idea for two reasons:</p>
<dl> 
<dt>1.</dt> 
<dd>Mason should be prevented from handling images, tarballs, and other binary files. Not only will performance suffer, but binary files may inadvertently contain a Mason character sequence such as &quot;&lt;%&quot;. These files should be instead served by Apache's default content handler.</dd> 
<dt>2.</dt> 
<dd>Mason should be prevented from serving private (non-top-level) Mason components to users. For example, if you used a utility component for performing arbitrary sql queries, you wouldn't want external users to be able to access it via a URL. Requests for private components should simply result in a 404 NOT_FOUND.</dd>
</dl>
<p>The easiest way to distinguish between different types of files is with filename extensions. While many naming schemes are possible, we suggest using &quot;normal&quot; extensions for top-level components and adding an &quot;m&quot; prefix for private components. For example,</p>

<pre>                             Top-level       Private
   Component outputs HTML    .html           .mhtml
   Component outputs text    .txt            .mtxt
   Component executes Perl   .pl             .mpl
</pre>
<p>This scheme minimizes the chance of confusing browsers about content type, scales well for new classes of content (e.g. .js/.mjs for javascript), and makes transparent the fact that you are using Mason versus some other package.</p>
<p>Here is a configuration that enforces this naming scheme:</p>

<pre>    PerlModule HTML::Mason::ApacheHandler
    &lt;LocationMatch &quot;(\.html|\.txt|\.pl)$&quot;&gt;
      SetHandler perl-script
      PerlHandler HTML::Mason::ApacheHandler
    &lt;/LocationMatch&gt;
    &lt;LocationMatch &quot;(\.m(html|txt|pl)|dhandler|autohandler)$&quot;&gt;
      SetHandler perl-script
      PerlInitHandler Apache::Constants::NOT_FOUND
    &lt;/LocationMatch&gt;
</pre>
<p>The first block causes URLs ending in .html, .txt, or .pl to be served through Mason. The second block causes requests to private components to return 404 NOT_FOUND, preventing unscrupulous users from even knowing which private components exist. Any other file extensions (e.g. .gif, .tgz) will be served by Apache's default content handler.</p>
<p>You might prefer &quot;FilesMatch&quot; to &quot;LocationMatch&quot;. However, be aware that &quot;LocationMatch&quot; will work best in conjunction with Mason's dhandlers.</p> <h3>Configuration Parameters</h3>
<p>Mason allows you to flexibly configure its behavior via <i>httpd.conf</i> configuration parameters.</p>
<p>These configuration parameters are set via mod_perl's &quot;PerlSetVar&quot; and &quot;PerlAddVar&quot; directives. Though these parameters are all strings in your <i>httpd.conf</i> file, Mason treats different directives as containing different types of values:</p>
<ul> <li>string <p>The variable's value is simply taken literally and used. The string should be surrounded by quotes if the it contains whitespace. The quotes will be automatically removed by Apache before Mason sees the variable.</p> </li> <li>boolean <p>The variable's value is used as a boolean, and is subject to Perl's rules on truth/falseness. It is recommended that you use 0 (false) or 1 (true) for these arguments.</p> </li> <li>code <p>The string is treated as a piece of code and &quot;eval&quot;'ed. This is used for parameters that expect subroutine references. For example, an anonymous subroutine might look like:</p>  <pre> PerlSetVar  MasonOutMode  &quot;sub { ... }&quot;
    </pre> <p>A named subroutine reference would look like this:</p>  <pre> PerlSetVar  MasonOutMode  &quot;\&amp;Some::Module::handle_output&quot;
    </pre> </li> <li>list <p>To set a list parameter, use &quot;PerlAddVar&quot; for the values, like this:</p>  <pre> PerlAddVar  MasonPreloads  /foo/bar/baz.comp
 PerlAddVar  MasonPreloads  /foo/bar/quux.comp
    </pre> </li> <li>hash_list <p>Just like a list parameter, use &quot;PerlAddVar&quot; for the values. However, in the case of a hash_list, each element should be a key/value pair separated by &quot;=&gt;&quot;:</p>  <pre> PerlAddVar  MasonDataCacheDefaults  &quot;cache_class =&gt; MemoryCache&quot;
 PerlAddVar  MasonDataCacheDefaults  &quot;namespace =&gt; foo&quot;
    </pre> <p>Take note that the right hand side of the each pair should <i>not</i> be quoted.</p> </li>
</ul>
<p>See HTML::Mason::Params for a full list of parameters, and their associated types.</p> <h2>GENERAL SERVER CONFIGURATION</h2> <h3>Component Root</h3>
<p>The component root (comp_root) marks the top of your component hierarchy. When running Mason with the ApacheHandler or CGIHandler modules, this defaults to your document root.</p>
<p>The component root defines how component paths are translated into real file paths. If your component root is <i>/usr/local/httpd/docs</i>, a component path of <i>/products/index.html</i> translates to the file <i>/usr/local/httpd/docs/products/index.html</i>.</p>
<p>One cannot call a component outside the component root. If Apache passes a file through Mason that is outside the component root (say, as the result of an Alias) you will get a 404 and a warning in the logs.</p>
<p>You may also specify multiple component roots in the spirit of Perl's @INC. Each root is assigned a key that identifies the root mnemonically. For example, in <i>httpd.conf</i>:</p>

<pre>    PerlAddVar  MasonCompRoot  &quot;private =&gt; /usr/home/joe/comps&quot;
    PerlAddVar  MasonCompRoot  &quot;main =&gt; /usr/local/www/htdocs&quot;
</pre>
<p>This specifies two component roots, a main component tree and a private tree which overrides certain components. The order is respected ala @INC, so <i>private</i> is searched first and <i>main</i> second.</p>
<p>The component root keys must be unique in a case-insensitive comparison. The keys are used in several ways. They help to distinguish component caches and object files between different component roots, and they appear in the title() of a component.</p> <h3>Data Directory</h3>
<p>The data directory (data_dir) is a writable directory that Mason uses for various features and optimizations. By default, it is a directory called &quot;mason&quot; under your Apache server root. Because Mason will not use a <i>default</i> data directory under a top-level directory, you will need to change this on certain systems that assign a high-level server root such as <i>/usr</i> or <i>/etc</i>.</p>
<p>Mason will create the directory on startup, if necessary, and set its permissions according to the web server User/Group.</p> <h3>External Modules</h3>
<p>Components will often need access to external Perl modules. There are several ways to load them.</p>
<ul> <li>The httpd PerlModule directive:  <pre>    PerlModule CGI
    PerlModule LWP
    </pre> </li> <li>In the &quot;&lt;%once&gt;&quot; section of the component(s) that use the module.  <pre>    &lt;%once&gt;
    use CGI ':standard';
    use LWP;
    &lt;/%once&gt;
    </pre> </li>
</ul>
<p>Each method has its own trade-offs:</p>
<p>The first method ensures that the module will be loaded by the Apache parent process at startup time, saving time and memory. The second method, in contrast, will cause the modules to be loaded by each server child. On the other hand this could save memory if the component and module are rarely used. See the mod_perl guide's tuning section and Vivek Khera's mod_perl tuning guide for more details on this issue.</p>
<p>The second method uses the modules from inside the package used by components (&quot;HTML::Mason::Commands&quot;), meaning that exported method names and other symbols will be usable from components. The first method, in contrast, will import symbols into the &quot;main&quot; package. The significance of this depends on whether the modules export symbols and whether you want to use them from components.</p>
<p>If you want to preload the modules in your <i>httpd.conf</i> file, and still have them export symbols into the &quot;HTML::Mason::Commands&quot; namespace, you can do this:</p>

<pre>  &lt;Perl&gt;
  { package HTML::Mason::Commands;
    use CGI;
    use LWP;
  }
  &lt;/Perl&gt;
</pre>
<p>A Perl section will also work for including local library paths:</p>

<pre>  &lt;Perl&gt;
  use lib '/path/to/local/lib';
  &lt;/Perl&gt;
</pre> <h3>Allowing Directory Requests</h3>
<p>By default Mason will decline requests for directories, leaving Apache to serve up a directory index or a FORBIDDEN as appropriate. Unfortunately this rule applies even if there is a dhandler in the directory: <i>/foo/bar/dhandler</i> does not get a chance to handle a request for <i>/foo/bar/</i>.</p>
<p>If you would like Mason to handle directory requests, set decline_dirs to 0. The dhandler that catches a directory request is responsible for setting a reasonable content type via &quot;$r-&gt;content_type()&quot;.</p> <h3>Configuring Virtual Sites</h3>
<p>These examples extend the single site configurations given so far.</p>
<p><i>Multiple sites, one component root</i></p>
<p>If you want to share some components between your sites, arrange your <i>httpd.conf</i> so that all DocumentRoots live under a single component space:</p>

<pre>    # Web site #1
    &lt;VirtualHost www.site1.com&gt;
      DocumentRoot  /usr/local/www/htdocs/site1
      &lt;LocationMatch ...&gt;
        SetHandler   perl-script
        PerlHandler  HTML::Mason::ApacheHandler
      &lt;/LocationMatch&gt;
    &lt;/VirtualHost&gt;
    # Web site #2
    &lt;VirtualHost www.site2.com&gt;
      DocumentRoot  /usr/local/www/htdocs/site2
      &lt;LocationMatch ...&gt;
        SetHandler   perl-script
        PerlHandler  HTML::Mason::ApacheHandler
      &lt;/LocationMatch&gt;
    &lt;/VirtualHost&gt;
    # Mason configuration
    PerlSetVar  MasonCompRoot  /usr/local/www/htdocs
    PerlSetVar  MasonDataDir   /usr/local/mason
    PerlModule  HTML::Mason::ApacheHandler
</pre>
<p>The directory structure for this scenario might look like:</p>

<pre>    /usr/local/www/htdocs/  # component root
        +- shared/          # shared components
        +- site1/           # DocumentRoot for first site
        +- site2/           # DocumentRoot for second site
</pre>
<p>Incoming URLs for each site can only request components in their respective DocumentRoots, while components internally can call other components anywhere in the component space. The <i>shared/</i> directory is a private directory for use by components, inaccessible from the Web.</p>
<p><i>Multiple sites, multiple component roots</i></p>
<p>If your sites need to have completely distinct component hierarchies, e.g. if you are providing Mason ISP services for multiple users, then the component root must change depending on the site requested.</p>

<pre>    &lt;VirtualHost www.site1.com&gt;
      DocumentRoot  /usr/local/www/htdocs/site1
      # Mason configuration
      PerlSetVar  MasonCompRoot    /usr/local/www/htdocs/site1
      PerlSetVar  MasonDataDir     /usr/local/mason/site1
      &lt;LocationMatch ...&gt;
        SetHandler   perl-script
        PerlHandler  HTML::Mason::ApacheHandler
      &lt;/LocationMatch&gt;
    &lt;/VirtualHost&gt;
    # Web site #2
    &lt;VirtualHost www.site2.com&gt;
      DocumentRoot  /usr/local/www/htdocs/site2
      # Mason configuration
      PerlSetVar  MasonCompRoot    /usr/local/www/htdocs/site2
      PerlSetVar  MasonDataDir     /usr/local/mason/site2
      &lt;LocationMatch ...&gt;
        SetHandler   perl-script
        PerlHandler  HTML::Mason::ApacheHandler
      &lt;/LocationMatch&gt;
    &lt;/VirtualHost&gt;
</pre> <h2>ADVANCED CONFIGURATION</h2>
<p>As mentioned previously, it is possible to write a custom mod_perl content handler that wraps around Mason and provides basically unlimited flexibility when handling requests. In this section, we show some basic wrappers and re-implement some of the functionality previously discussed, such as declining image requests and protecting private components.</p>
<p>In addition, we discuss some of the possibilities that become available when you create a custom wrapper around Mason's request handling mechanism. This wrapper generally consists of two parts. The initialization portion, run at server startup, will load any needed modules and create objects. The other portion is the handler() subroutine, which handles web page requests.</p> <h3>Writing a Wrapper</h3>
<p>To create a wrapper, you simply need to define a handler() subroutine in the package of your choice, and tell mod_perl to use it as a content handler. The file that defines the handler() subroutine can be a module, or you can simply load a simple file that contains this subroutine definition. The latter solution was, for a long time, the <i>only</i> way to configure Mason, and the file used was traditionally called <i>handler.pl</i>.</p>
<p>Nowadays, we recommend that you create a custom module in the appropriate namespace and define your handler() subroutine there. The advantage to this approach is that it uses well-known techniques for creating and installing modules, but it does require a bit more work than simply dropping a script file into the Apache configuration directory. But because the process is better defined, it may &quot;feel&quot; more solid to some folks than the script approach.</p>
<p>The <i>eg/</i> directory of the Mason distribution contains a couple sample modules that define handler() subroutines. Let's assume that your module, like the example, defines a handler() in the package &quot;MyApp::Mason&quot;. In this case, your Apache configuration would look like this:</p>

<pre>  PerlModule  MyApp::Mason
  &lt;LocationMatch ...&gt;
    SetHandler   perl-script
    PerlHandler  MyApp::Mason
  &lt;/LocationMatch&gt;
</pre>
<p>You may still see references to a <i>handler.pl</i> file in the Mason users list archives, as well as the FAQ. These references will generally be applicable to any custom code wrapping Mason.</p>
<p><i>Wrappers and PerlSetVar-style configuration</i></p>
<p>Sometimes people attempt to write a wrapper <i>and</i> configure Mason with &quot;PerlSetVar&quot; directives in their Apache configuration file. <b>This does not work</b>. When you give mod_perl this configuration:</p>

<pre>  PerlHandler HTML::Mason::ApacheHandler
</pre>
<p>it will dispatch directly to the &quot;HTML::Mason::ApacheHandler-&gt;handler()&quot; method, without ever executing your wrapper code. However, you can mix the two methods. See Mixing httpd.conf Configuration with a Wrapper</p> <h3>Wrapping with a &lt;Perl&gt; block</h3>
<p>You can also put your wrapper code in a &quot;&lt;Perl&gt;&quot; block as part of your <i>httpd.conf</i> file. The result is no different than loading a file via the &quot;PerlRequire&quot; directive.</p> <h3>The Wrapper Code</h3>
<p>Regardless of how you load your wrapper code, it will always work the same way. The handler() subroutine should expect to receive the Apache request object representing the current request. This request object is used by the ApacheHandler module to determine what component is being called.</p>
<p>Let's look at the guts of some wrapper code. Here's a first version:</p>

<pre>  package MyApp::Mason;
  use strict;
  use HTML::Mason::ApacheHandler;
  my $ah =
      HTML::Mason::ApacheHandler-&gt;new
          ( comp_root =&gt; '/path/to/comp/root',
            data_dir  =&gt; '/path/to/data/dir' );
  sub handler {
      my ($r) = @_;
      return $ah-&gt;handle_request($r);
  }
</pre>
<p>This wrapper is fully functional, but it doesn't actually do anything you couldn't do more easily by configuring Mason via the <i>httpd.conf</i> file. However, it does serve as a good skeleton to which additional functionality can easily be added.</p> <h3>External Modules Revisited</h3>
<p>Since you are loading an arbitrary piece of code to define your wrapper, you can easily load other modules needed for your application at the same time. For example, you might simple add these lines to the wrapper code above:</p>

<pre>  {
      package HTML::Mason::Commands;
      use MIME::Base64;
  }
</pre>
<p>Explicitly setting the package to &quot;HTML::Mason::Commands&quot; makes sure that any symbols that the loaded modules export (constants, subroutines, etc.) get exported into the namespace under which components run. Of course, if you've changed the component namespace, make sure to change the package name here as well.</p>
<p>Alternatively, you might consider creating a separate piece of code to load the modules you need. For example, you might create a module called &quot;MyApp::MasonInit&quot;:</p>

<pre>  {
      package HTML::Mason::Commands;
      use Apache::Constants qw(:common);
      use Apache::URI;
      use File::Temp;
  }
  1;
</pre>
<p>This can be loaded via a &quot;PerlModule&quot; directive in the <i>httpd.conf</i> file, or in the wrapper code itself via &quot;use&quot;.</p>
<p><i>Example: Controlling access with component attributes</i></p>
<p>An example of something you can only do with wrapper code is deciding at run-time whether a component can be accessed at the top-level based on a complex property of the component. For example, here's a piece of code that uses the current user and a component's &quot;access_level&quot; attribute to control access:</p>

<pre>  sub handler {
      my ($r) = @_;
      my $req = $ah-&gt;prepare_request($r);
      my $comp = $req-&gt;request_comp;
      # this is done via magic hand-waving ...
      my $user = get_user_from_cookie();
      # remember, attributes are inherited so this could come from a
      # component higher up the inheritance chain
      my $required_access = $comp-&gt;attr('access_level');
      return NOT_FOUND
          if $user-&gt;access_level &lt; $required_access;
      return $req-&gt;exec;
  }
</pre> <h3>Wrappers with Virtual Hosts</h3>
<p>If you had several virtual hosts, each of which had a separate component root, you'd need to create a separate ApacheHandler object for each host, one for each host. Here's some sample code for that:</p>

<pre>    my %ah;
    foreach my $site ( qw( site1 site2 site3 ) ) {
        $ah{$site} =
            HTML::Mason::ApacheHandler-&gt;new
                ( comp_root =&gt; &quot;/usr/local/www/$site&quot;,
                  data_dir =&gt; &quot;/usr/local/mason/$site&quot; );
    }
    sub handler {
        my ($r) = @_;
        my $site = $r-&gt;dir_config('SiteName');
        return DECLINED unless exists $ah{$site};
        return $ah{$site}-&gt;handle_request($r);
    }
</pre>
<p>This code assumes that you set the &quot;SiteName&quot; variable via a &quot;PerlSetVar&quot; directive in each &quot;VirtualHost&quot; block, like this:</p>

<pre>  &lt;VirtualHost site1.example.com&gt;
    PerlSetVar  SiteName  site1
    &lt;LocationMatch ...&gt;
      SetHandler   perl-script
      PerlHandler  MyApp::Mason
    &lt;/LocationMatch&gt;
  &lt;/VirtualHost&gt;
</pre>
<p><i>Creating apachehandler objects on the fly</i></p>
<p>You might also consider creating ApacheHandler objects on the fly, like this:</p>

<pre>    my %ah;
    sub handler {
        my ($r) = @_;
        my $site = $r-&gt;dir_config('SiteName');
        return DECLINED unless $site;
        unless exists($ah{$site}) {
            $ah{$site} = HTML::Mason::ApacheHandler-&gt;new( ... );
        }
        $ah{$site}-&gt;handle_request($r);
    }
</pre>
<p>This is more flexible but you lose the memory savings of creating all your objects during server startup.</p>
<p><i>Other uses for a wrapper</i></p>
<p>If you have some code which must <i>always</i> run after a request, then the only way to guarantee that this happens is to wrap the &quot;$ah-&gt;handle_request()&quot; call in an &quot;eval {}&quot; block, and then run the needed code after the request returns. You can then handle errors however you like.</p> <h3>Mixing httpd.conf Configuration with a Wrapper</h3>
<p>You can take advantage of Mason's <i>httpd.conf</i> configuration system while at the same time providing your own wrapper code. The key to doing this is <i>not</i> creating your own ApacheHandler object. Instead, you call the &quot;HTML::Mason::ApacheHandler-&gt;handler()&quot; class method from your handler() subroutine. Here's a complete wrapper that does this:</p>

<pre>  package MyApp::Mason;
  use strict;
  use HTML::Mason::ApacheHandler;
  sub handler {
      my ($r) = @_;
      return HTML::Mason::ApacheHandler-&gt;handler($r);
  }
</pre>
<p>The &quot;HTML::Mason::ApacheHandler-&gt;handler&quot; method will create an ApacheHandler object based on the configuration directives it finds in your <i>httpd.conf</i> file. Obviously, this wrapper is again a skeleton, but you could mix and match this wrapper code with any of the code shown above.</p>
<p>Alternately you could subclass the &quot;HTML::Mason::ApacheHandler&quot; class, and override the handler() method it provides. See the Subclassing documentation for more details. Of course, you could even create a subclass <i>and</i> write a wrapper that called it.</p> <h2>DEVELOPMENT</h2>
<p>This section describes how to set up common developer features.</p> <h3>Global Variables</h3>
<p>Global variables can make programs harder to read, maintain, and debug, and this is no less true for Mason components. Due to the persistent mod_perl environment, globals require extra initialization and cleanup care.</p>
<p>That said, there are times when it is very useful to make a value available to all Mason components: a DBI database handle, a hash of user session information, the server root for forming absolute URLs.</p>
<p>Because Mason by default parses components in &quot;strict&quot; mode, you'll need to declare a global if you don't want to access it with an explicit package name. The easiest way to declare a global is with the allow_globals parameter.</p>
<p>Since all components run in the same package, you'll be able to set the global in one component and access it in all the others.</p>
<p>Autohandlers are common places to assign values to globals. Use the &quot;&lt;%once&gt;&quot; section if the global only needs to be initialized at load time, or the &quot;&lt;%init&gt;&quot; section if it needs to be initialized every request.</p> <h3>Sessions</h3>
<p>Mason does not have a built-in session mechanism, but you can use the &quot;MasonX::Request::WithApacheSession&quot; module, available from CPAN, to add a session to every request. It can also automatically set and read cookies containing the session id.</p> <h3>Data Caching</h3>
<p>Data caching is implemented with DeWitt Clinton's &quot;Cache::Cache&quot; module. For full understanding of this section you should read the documentation for &quot;Cache::Cache&quot; as well as for relevant subclasses (e.g. &quot;Cache::FileCache&quot;).</p>
<dl> 
<dt>Cache files</dt> 
<dd>By default, &quot;Cache::FileCache&quot; is the subclass used for data caching, although this may be overridden by the developer. &quot;Cache::FileCache&quot; creates a separate subdirectory for every component that uses caching, and one file some number of levels underneath that subdirectory for each cached item. The root of the cache tree is data_dir/&quot;cache&quot;. The name of the cache subdirectory for a component is determined by the function &quot;HTML::Mason::Utils::data_cache_namespace&quot;.</dd> 
<dt>Default constructor options</dt> 
<dd>Ordinarily, when &quot;$m-&gt;cache&quot; is called, Mason passes to the cache constructor the &quot;namespace&quot;, and &quot;cache_root&quot; options, along with any other options given in the &quot;$m-&gt;cache&quot; method. <p>You may specify other default constructor options with the data_cache_defaults parameter. For example,</p>  <pre>    PerlSetVar  MasonDataCacheDefaults  &quot;cache_class =&gt; SizeAwareFileCache&quot;
    PerlAddVar  MasonDataCacheDefaults  &quot;cache_depth =&gt; 2&quot;
    PerlAddVar  MasonDataCacheDefaults  &quot;default_expires_in =&gt; 1 hour&quot;
    </pre> <p>Any options passed to individual &quot;$m-&gt;cache&quot; calls override these defaults.</p> </dd> 
<dt>Disabling data caching</dt> 
<dd>If for some reason you want to disable data caching entirely, set the default &quot;cache_class&quot; to &quot;NullCache&quot;. This subclass faithfully implements the cache API but never stores data.</dd>
</dl> <h2>PERFORMANCE</h2>
<p>This section explains Mason's various performance enhancements and how to administer them. One of the best ways to maximize performance on your production server is run in static_source mode; see the third subsection below.</p> <h3>Code Cache</h3>
<p>When Mason loads a component, it places it in a memory cache. By default, the cache has no limit, but you can specify a maximum number of components to cache with the code_cache_max_size parameter. In this case, Mason will free up space as needed by discarding components. The discard algorithm is least frequently used (LFU), with a periodic decay to gradually eliminate old frequency information. In a nutshell, the components called most often in recent history should remain in the cache.</p>
<p>Previous versions of Mason attempted to estimate the size of each component, but this proved so inaccurate as to be virtually useless for cache policy. The max size is now specified purely in number of components.</p>
<p>Mason can use certain optimizations with an unlimited cache, especially in conjunction with static_source, so don't limit the cache unless experience shows that your servers are growing too large. Many dynamic sites can be served comfortably with all components in memory.</p>
<p>You can prepopulate the cache with components that you know will be accessed often; see Preloading Components. Note that preloaded components possess no special status in the cache and can be discarded like any others.</p>
<p>Naturally, a cache entry is invalidated if the corresponding component source file changes.</p>
<p>To turn off code caching completely, set code_cache_max_size to 0.</p> <h3>Object Files</h3>
<p>The in-memory code cache is only useful on a per-process basis. Each process must build and maintain its own cache. Shared memory caches are conceivable in the future, but even those will not survive between web server restarts.</p>
<p>As a secondary, longer-term cache mechanism, Mason stores a compiled form of each component in an object file under data_dir/obj. Any server process can eval the object file and save time on parsing the component source file. The object file is recreated whenever the source file changes.</p>
<p>The object file pathname is formed from three parts:</p>
<ul> <li>the compiler &quot;object_id&quot; - this prevents different versions of Mason or compilers from using the same object file, such as after an upgrade</li> <li>the component path</li> <li>object_file_extension, by default &quot;.obj&quot;</li>
</ul>
<p>Besides improving performance, object files can be useful for debugging. If you feel the need to see what your source has been translated into, you can peek inside an object file to see exactly how Mason converted a given component to a Perl object. This was crucial for pre-1.10 Mason, in which error line numbers were based on the object file rather than the source file.</p>
<p>If for some reason you don't want Mason to create object files, set use_object_files to 0.</p> <h3>Static Source Mode</h3>
<p>In static_source mode, Mason assumes that the component hierarchy is unchanging and thus does not check source timestamps when using an in-memory cached component or object file. This significantly reduces filesystem stats and other overhead. We've seen speedups by a factor of two or three as a result of this mode, though of course YMMV.</p>
<p>When in static_source mode, you must remove object files and call $interp-&gt;flush_code_cache in order for the server to recognize component changes. The easiest way to arrange this is to point static_source_touch_file to a file that can be touched whenever components change.</p>
<p>We highly recommend running in this mode in production if you can manage it. Many of Mason's future optimizations will be designed for this mode. On development servers, of course, it makes sense to keep this off so that components are reloaded automatically.</p> <h3>Disabling Autoflush</h3>
<p>To support the dynamic autoflush feature, Mason has to check for autoflush mode after printing every piece of text. If you can commit to not using autoflush, setting enable_autoflush to 0 will allow Mason to compile components more efficiently. Consider whether a few well-placed &quot;$m-&gt;flush_buffer&quot; calls would be just as good as autoflush.</p> <h3>Write a handler subroutine</h3>
<p>Writing your own handler() subroutine which uses an ApacheHandler object (or objects) created during server startup is slightly faster (around 5% or so) than configuring mason via your <i>httpd.conf</i> file and letting Mason create its own ApacheHandler objects internally.</p> <h3>Preloading Components</h3>
<p>You can tell Mason to preload a set of components in the parent process, rather than loading them on demand, using the preloads parameter. Each child server will start with those components loaded in the memory cache. The trade-offs are:</p>
<dl> 
<dt>time</dt> 
<dd>a small one-time startup cost, but children save time by not having to load the components</dd> 
<dt>memory</dt> 
<dd>a fatter initial server, but the memory for preloaded components are shared by all children. This is similar to the advantage of using modules only in the parent process.</dd>
</dl>
<p>Try to preload components that are used frequently and do not change often. (If a preloaded component changes, all the children will have to reload it from scratch.)</p> <h3>Preallocating the Output Buffer</h3>
<p>You can set buffer_preallocate_size to set the size of the preallocated output buffer for each request. This can reduce the number of reallocations Perl performs as components output text.</p> <h2>ERROR REPORTING AND EXCEPTIONS</h2>
<p>When an error occurs, Mason can respond by:</p>
<ul> <li>showing a detailed error message in the browser in HTML.</li> <li>die'ing, which sends a 500 status to the browser and lets the error message go to the error logs.</li>
</ul>
<p>The first behavior is ideal for development, where you want immediate feedback on the error. The second behavior is usually desired for production so that users are not exposed to messy error messages. You choose the behavior by setting error_mode to &quot;output&quot; or &quot;fatal&quot; respectively.</p>
<p>Error formatting is controlled by the error_format parameter. When showing errors in the browser, Mason defaults to the &quot;html&quot; format. When the error_mode is set to &quot;fatal&quot;, the default format is &quot;line&quot;, which puts the entire error message on one line in a format suitable for web server error logs. Mason also offers other formats, which are covered in the Request class documentation.</p>
<p>Finally, you can use Apache's &quot;ErrorDocument&quot; directive to specify a custom error handler for 500 errors. In this case, you'd set the error_mode to &quot;fatal&quot;. The URL specified by the &quot;ErrorDocument&quot; directive could point to a Mason component.</p> <h3>Exceptions Under the Hood</h3>
<p>The way that Mason really reports errors is through the use of exception objects, which are implemented with the &quot;Exception::Class&quot; module from CPAN, and some custom code in the HTML::Mason::Exceptions module.</p>
<p>If, during the execution of a component, execution stops because some code calls die(), then Mason will catch this exception. If the exception being thrown is just a string, then it will be converted to an &quot;HTML::Mason::Exception&quot; object. If the exception being thrown is an object with a rethrow() method, then this method will be called. Otherwise, Mason simply leaves the exception untouched and calls die() again.</p>
<p><i>Calling a Component to Handle Errors</i></p>
<p>Returning to the topic of wrapper code that we covered earlier, what if you wanted to handle all request errors by calling an error handling component? There is no way to do this without wrapper code. Here's an example handler() subroutine that does this:</p>

<pre>    sub handler {
        my ($r) = @_;
        my $return = eval { $ah-&gt;handle_request($r) };
        if ( my $err = $@ )
        {
            $r-&gt;pnotes( error =&gt; $err );
            $r-&gt;filename( $r-&gt;document_root . '/error/500.html' );
            return $ah-&gt;handle_request($r);
        }
        return $return;
    }
</pre>
<p>First, we wrap our call to &quot;$ah-&gt;handle_request()&quot; in an &quot;eval{}&quot; block. If an error occurs, we store it in the request object using the &quot;$r-&gt;pnotes()&quot; method. Then we change the filename property of the Apache request object to point to our error-handling component and call the &quot;$ah-&gt;handle_request()&quot; method again, passing it the altered request object. We could have put the exception in &quot;$r-&gt;args&quot;, but we want to leave this untouched so that the error-handling component can see the original arguments.</p>
<p>Here's what that component error-handling component might look like:</p>

<pre> &lt;html&gt;
 &lt;head&gt;
 &lt;title&gt;Error&lt;/title&gt;
 &lt;/head&gt;
 &lt;body&gt;
 &lt;p&gt;
 Looks like our application broke.  Whatever you did, don't do it again!
 &lt;/p&gt;
 &lt;p&gt;
 If you have further questions, please feel free to contact us at &lt;a
 href=&quot;mailto:support@example.com&quot;&gt;support@example.com&lt;/a&gt;.
 &lt;/p&gt;
 &lt;p&gt;&lt;a href=&quot;/&quot;&gt;Click here&lt;/a&gt; to continue.&lt;/p&gt;
 &lt;/body&gt;
 &lt;/html&gt;
 &lt;%init&gt;
  my $error = $r-&gt;pnotes('error');
  my $error_text = &quot;Page is &quot; . $r-&gt;parsed_uri-&gt;unparse . &quot;\n\n&quot;;
  $error_text .= UNIVERSAL::can( $error, 'as_text' ) ? $error-&gt;as_text : $error;
  $r-&gt;log_error($error_text);
  my $mail =
      MIME::Lite-&gt;new
          ( From =&gt; 'error-handler@example.com',
            To   =&gt; 'rt@example.com',
            Subject =&gt; 'Application error',
            Data =&gt; $error_text,
          );
  $r-&gt;register_cleanup( sub { $mail-&gt;send } );
 &lt;/%init&gt;
 &lt;%flags&gt;
  inherit =&gt; undef
 &lt;/%flags&gt;
</pre>
<p>This component does several things. First of all, it logs the complete error to the Apache error logs, along with the complete URL, including query string, that was requested. The &quot;$r-&gt;parsed_uri()&quot; method that we use above is only available if the &quot;Apache::URI&quot; module has been loaded.</p>
<p>The component also sends an email containing the error, in this case to an RT installation, so that the error is logged in a bug tracking system. Finally, it displays a less technical error message to the user.</p>
<p>For this to work properly, you must set error_mode to &quot;fatal&quot;, so that Mason doesn't just display its own HTML error page.</p> <h2>RUNNING OUTSIDE OF MOD_PERL</h2>
<p>Although Mason is most commonly used in conjunction with mod_perl, the APIs are flexible enough to use in any environment. Below we describe the two most common alternative environments, CGI and standalone scripts.</p> <h3>Using Mason from a CGI Script</h3>
<p>The easiest way to use Mason via a CGI script is with the CGIHandler module module.</p>
<p>Here is a skeleton CGI script that calls a component and sends the output to the browser.</p>

<pre>    #!/usr/bin/perl
    use HTML::Mason::CGIHandler;
    my $h = HTML::Mason::CGIHandler-&gt;new
     (
      data_dir  =&gt; '/home/jethro/code/mason_data',
     );
    $h-&gt;handle_request;
</pre>
<p>The relevant portions of the <i>httpd.conf</i> file look like:</p>

<pre>    DocumentRoot /path/to/comp/root
    ScriptAlias /cgi-bin/ /path/to/cgi-bin/
    &lt;LocationMatch &quot;\.html$&quot;&gt;
       Action html-mason /cgi-bin/mason_handler.cgi
       AddHandler html-mason .html
    &lt;/LocationMatch&gt;
    &lt;LocationMatch &quot;^/cgi-bin/&quot;&gt;
        RemoveHandler .html
    &lt;/LocationMatch&gt;
    &lt;FilesMatch &quot;(autohandler|dhandler)$&quot;&gt;
        Order allow,deny
        Deny from all
    &lt;/FilesMatch&gt;
</pre>
<p>This simply causes Apache to call the mason_handler.cgi script every time a URL ending in &quot;.html&quot; under the component root is requested.</p>
<p>To exclude certain directories from being under Mason control, you can use something like the following:</p>

<pre>    &lt;LocationMatch &quot;^/(dir1|dir2|dir3)/&quot;&gt;
        RemoveHandler .html
    &lt;/LocationMatch&gt;
</pre>
<p>This script uses the CGIHandler class to do most of the heavy lifting. See that class's documentation for more details.</p> <h3>Using Mason from a Standalone Script</h3>
<p>Mason can be used as a pure text templating solution -- like Text::Template and its brethren, but with more power (and of course more complexity).</p>
<p>Here is a bare-bones script that calls a component file and sends the result to standard output:</p>

<pre>    #!/usr/bin/perl
    use HTML::Mason;
    use strict;
    my $interp = HTML::Mason::Interp-&gt;new ();
    $interp-&gt;exec(&lt;relative path to file&gt;, &lt;args&gt;...);
</pre>
<p>Because no component root was specified, the root is set to your current working directory. If you have a well defined and contained component tree, you'll probably want to specify a component root.</p>
<p>Because no data directory was specified, object files will not be created and data caching will not work in the default manner. If performance is an issue, you will want to specify a data directory.</p>
<p>Here's a slightly fuller script that specifies a component root and data directory, and captures the result in a variable rather than sending to standard output:</p>

<pre>    #!/usr/bin/perl
    use HTML::Mason;
    use strict;
    my $outbuf;
    my $interp = HTML::Mason::Interp-&gt;new
        (comp_root  =&gt; '/path/to/comp_root',
         data_dir   =&gt; '/path/to/data_dir',
         out_method =&gt; \$outbuf
        );
    $interp-&gt;exec(&lt;component-path&gt;, &lt;args&gt;...);
    # Do something with $outbuf
</pre>
