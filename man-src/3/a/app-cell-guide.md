---
title: "App::CELL::Guide(3)"
name: "app-cell-guide"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cell-guide/"
description: "App::CELL::Guide – Introduction to App::CELL (POD-only module)"
---

<p>App::CELL::Guide – Introduction to App::CELL (POD-only module)</p> <h2>VERSION</h2>
<p>Version 0.231</p> <h2>SYNOPSIS</h2>
<pre><code>   $ perldoc App::CELL::Guide</code></pre><h2>INTRODUCTION</h2>
<p>App::CELL is the Configuration, Error-handling, Localization, and Logging (CELL) framework for applications written in Perl. In the &quot;GENERAL APPROACH&quot; section, this Guide describes the CELL approach to each of these four areas, separately. Then, in the &quot;RATIONALE&quot; section, it presents the author's reasons for bundling them together.</p> <h2>HISTORY</h2>
<p>The original App::CELL was written by Nathan Cutler in 2013 and 2014, initially as part of the App::Dochazka::REST project. Later, with a view to its generic nature, it was spun off into a separate project.</p> <h2>GENERAL APPROACH</h2>
<p>This section presents CELL's approach to each of its four principal functions: &quot;Configuration&quot;, &quot;Error handling&quot;, Localization, and Logging.</p> <h3>Approach to configuration</h3>
<p>CELL provides the application developer and site administrator with a straightforward and powerful way to define configuration parameters as needed by the application. If you are familiar with Request Tracker, you will know that there is a directory (&quot;/opt/...&quot; by default) which contains two files, called &quot;RT_Config.pm&quot; and &quot;RT_SiteConfig.pm&quot; -- as their names would indicate, they are actually Perl modules. The former is provided by the upstream developers and contains all of RT's configuration parameters and their &quot;factory default&quot; settings. The content of the latter is entirely up to the RT site administrator and contains only those parameters that need to be different from the defaults. Parameter settings in &quot;RT_SiteConfig.pm&quot;, then, override the defaults set in &quot;RT_Config.pm&quot;.</p>
<p>App::CELL provides this same functionality in a drop-in Perl module, with some subtle differences. While RT uses a syntax like this:</p>

<pre>   set( 'MY_PARAM', ...arguments...);
</pre>
<p>where &quot;...arguments...&quot; is a list of scalar values (as with any Perl subroutine), App::CELL uses a slightly different format:</p>

<pre>   set( 'MY_PARAM', $scalar );
</pre>
<p>where $scalar can be any scalar value, i.e. including references.</p>
<p>(Another difference is that App::CELL provides both immutable site parameters _and_ mutable &quot;meta&quot; configuration parameters, whereas RT's meta parameters are only used by RT itself.) For more information on configuration, see &quot;Configuration in depth&quot;.</p> <h3>Error handling</h3>
<p>To facilitate error handling and make the application's source code easier to read and understand, or at least mitigate its impenetrability, CELL provides the App::CELL::Status module, which enables functions in the application to return status objects if desired.</p>
<p>Status objects have the following principal attributes: &quot;level&quot;, &quot;code&quot;, &quot;args&quot;, and &quot;payload&quot;, which are given by the programmer when the status object is constructed, as well as attributes like &quot;text&quot;, &quot;lang&quot;, and &quot;caller&quot;, which are derived by CELL. In addition to the attributes, &quot;Status.pm&quot; also provides some useful methods for processing status objects.</p>
<p>In order to signify an error, subroutine &quot;foo_dis&quot; could for example do this:</p>

<pre>    return $CELL-&gt;status_err( code =&gt; 'Gidget displacement %s out of range',
        args =&gt; [ $displacement ],
    );
</pre>
<p>(Instead of having the error text in the &quot;code&quot;, it could be placed in a message file in the sitedir with a code like DISP_OUT_OF_RANGE.)</p>
<p>On success, &quot;foo_dis&quot; could return an 'OK' status with the gidget displacement value in the payload:</p>

<pre>    return $CELL-&gt;status_ok( payload =&gt; $displacement );
</pre>
<p>The calling function could check the return value like this:</p>

<pre>    my $status = foo_dis();
    return $status if $status-&gt;not_ok;
    my $displacement = $status-&gt;payload;
</pre>
<p>For details, see App::CELL::Status and App::CELL::Message.</p>
<p>CELL's error-handling logic is inspired by brian d foy's article &quot;Return error objects instead of throwing exceptions&quot;</p>

<pre>    L&lt;http://www.effectiveperlprogramming.com/2011/10/return-error-objects-instead-of-throwing-exceptions/&gt;
</pre> <h3>Localization</h3>
<p>This CELL component, called &quot;Localization&quot;, gives the programmer a way to encapsulate a &quot;message&quot; (in its simplest form, a string) within a message object and then use that object in various ways.</p>
<p>So, provided the necessary message files have been loaded, the programmer could do this:</p>

<pre>    my $message = $CELL-&gt;message( code =&gt; 'FOOBAR' );
    print $message-&gt;text, '\n'; # message FOOBAR in the default language
    print $message-&gt;text( lang =&gt; 'de' ) # same message, in German
</pre>
<p>Messages are loaded when CELL is initialized, from files in the site configuration directory. Each file contains messages in a particular language. For example, the file &quot;Dochazka_Message_en.conf&quot; contains messages relating to the Dochazka application, in the English language. To provide the same messages in German, the file would be copied to &quot;Dochazka_Message_de.conf&quot; and translated.</p>
<p>Since message objects are used by App::CELL::Status, it is natural for the programmer to put error messages, warnings, etc. in message files and refer to them by their codes.</p>
<p>&quot;App::CELL::Message&quot; could also be extended to provide methods for encrypting messages and/or converting them into various target formats (JSON, HTML, Morse code, etc.).</p>
<p>For details, see &lt;/Localization in depth&gt; and &lt;App::CELL::Message&gt;.</p> <h3>Logging</h3>
<p>For logging, CELL uses Log::Any and optionally extends it by adding the caller's filename and line number to each message logged.</p>
<p>Message and status objects have 'log' methods, of course, and by default all statuses (except 'OK') are logged upon creation.</p>
<p>Here's how to set up (and do) logging in the application:</p>

<pre>    use App::CELL::Log qw( $log );
    $log-&gt;init( ident =&gt; 'AppFoo' );
    $log-&gt;debug( &quot;Three lines into AppFoo&quot; );
</pre>
<p>App::CELL::Log provides its own singleton, but since all method calls are passed to Log::Any, anyway, the App::CELL::Log singleton behaves just like its Log::Any counterpart. This is useful, e.g., for testing log messages:</p>

<pre>    use Log::Any::Test;
    $log-&gt;contains_only_ok( &quot;Three lines into AppFoo&quot; );
</pre>
<p>To actually see your log messages, you have to do something like this:</p>

<pre>    use Log::Any::Adapter ( 'File', $ENV{'HOME'} . '/CELLtest.log' );
</pre>
<p>or, even simpler:</p>

<pre>    use Log::Any::Adapter ( 'Stderr' );
</pre> <h2>DETAILED SPECIFICATIONS</h2> <h3>Configuration</h3>
<p><i>Three types of parameters</i></p>
<p>CELL recognizes three types of configuration parameters: &quot;meta&quot;, &quot;core&quot;, and &quot;site&quot;. These parameters and their values are loaded from files prepared and placed in the sitedir in advance.</p>
<p>Meta parameters</p>
<p>Meta parameters are by definition mutable: the application can change a meta parameter's value any number of times, and App::CELL will not care. Initial &quot;meta&quot; param settings are placed in a file entitled &quot;$str_MetaConfig.pm&quot; (where $str is a string free of underscore characters) in the sitedir. For example, if the application name is FooApp, its initial &quot;meta&quot; parameter settings could be contained in a file called &quot;FooApp_MetaConfig.pm&quot;. At initialization time, App::CELL looks in the sitedir for files matching this description, and attempts to load them. (See &quot;How configuration files are named&quot;.)</p>
<p>Core parameters</p>
<p>As in Request Tracker, &quot;core&quot; parameters have immutable values and are intended to be used as &quot;factory defaults&quot;, set by the developer, that the site administrator can override by setting site parameters. If the application is called FooApp, its core configuration settings could be contained in a file called &quot;FooApp_Config.pm&quot; located in the sitedir. (See &quot;How configuration files are named&quot; for details.)</p>
<p>Site parameters</p>
<p>Site parameters are kept separate from core parameters, but are closely related to them. As far as the application is concerned, there are only site parameters. How this works is best explained by two examples.</p>
<p>Let &quot;FOO&quot; be an application that uses App::CELL.</p>
<p>In the first example, core param &quot;FOO&quot; is set to &quot;Bar&quot; and site param &quot;FOO&quot; is <i>not</i> set at all. When the application calls &quot;$site-&gt;FOO&quot; the core parameter value &quot;Bar&quot; is returned.</p>
<p>In the second example, the core param &quot;FOO&quot; is set to &quot;Bar&quot; and site param &quot;FOO&quot; is also set, but to a different value: &quot;Whizzo&quot;. In this scenario, when the application calls &quot;$site-&gt;FOO&quot; the site parameter (&quot;Whizzo&quot;) value is returned.</p>
<p>This setup allows the site administrator to customize the application.</p>
<p>Site parameters are set in a file called &quot;$str_SiteConfig.pm&quot;, where $str could be the appname.</p>
<p>Conclusion</p>
<p>How these three types of parameters are defined and used is up to the application. As far as App::CELL is concerned, they are all optional.</p>
<p>App::CELL itself has its own internal meta, core, and site parameters, but these are located elsewhere -- in the so-called &quot;sharedir&quot;, a directory that is internal to the App::CELL distro/package.</p>
<p>All these internal parameters start with &quot;CELL_&quot; and are stored in the same namespaces as the application's parameters. That means the application programmer should avoid using parameters starting with &quot;CELL_&quot;.</p>
<p><i>Where configuration files are located</i></p>
<p>sitedir</p>
<p>Configuration parameters are placed in specially-named files within a directory referred to by App::CELL as the &quot;site configuration directory&quot;, or &quot;sitedir&quot;. This directory is not a part of the App::CELL distribution and App::CELL does not create it. Instead, the application is expected to provide the full path to this directory to CELL's initialization route, either via an argument to the function call or with the help of an environment variable. CELL's initialization routine calls App::CELL::Load::init to do the actual work of walking the directory.</p>
<p>This &quot;sitedir&quot; (site configuration directory) is assumed to be the place (or a place) where the application can store its configuration information in the form of &quot;core&quot;, &quot;site&quot;, and &quot;meta&quot; parameters. For &quot;LOCALIZATION&quot; purposes, &quot;message&quot; codes and their corresponding texts (in one or more languages) can be stored here as well, if desired.</p>
<p>sharedir</p>
<p>CELL itself has an analogous configuration directory, called the &quot;sharedir&quot;, where it's own internal configuration defaults are stored. CELL's own core parameters can be overridden by the application's site params, and in some cases this can even be desirable. For example, the parameter &quot;CELL_DEBUG_MODE&quot; can be overridden in the site configuration to tell CELL to include debug-level messages in the log.</p>
<p>During initialization, CELL walks first the sharedir, and then the sitedir, looking through those directories and all their subdirectories for meta, core, site, and message configuration files.</p>
<p>The sharedir is part of the App::CELL distro and CELL's initialization routine finds it via a call to the &quot;dist_dir&quot; routine in the File::ShareDir module.</p>
<p><i>How the sitedir is specified</i></p>
<p>The sitedir must be created and populated with configuration files by the application programmer. Typically, this directory would form part of the application distro and the site administrator would be expected to make a site configuration file for application-specific parameters. The application developer and site administrator have flexibility in this regard -- CELL's initialization routine, &quot;$CELL-&gt;load&quot; will work without a sitedir, with one sitedir, or even with multiple sitedirs.</p>
<p>No sitedir</p>
<p>It is possible, but probably not useful, to call &quot;$CELL-&gt;load&quot; without a sitedir parameter and without any sitedir specified in the environment. In this case, CELL just loads the sharedir and returns OK.</p>
<p>One sitedir</p>
<p>If there is only one sitedir, there are three possible ways to specify it to CELL's load routine: (1) a &quot;sitedir&quot; parameter, (2) an &quot;enviro&quot; parameter, or (3) the hard-coded &quot;CELL_SITEDIR&quot; environment variable.</p>
<p>Multiple sitedirs</p>
<p>If the application needs to load configuration parameters from multiple sitedirs, this can be accomplished simply by calling &quot;$CELL-&gt;load&quot; multiple times with different &quot;sitedir&quot; arguments.</p>
<p><i>Sitedir search algorithm</i></p>
<p>Every time it is called, the load routine uses the following algorithm to search for a/the sitedir:</p>
<dl> 
<dt>&quot;sitedir&quot; parameter -- a &quot;sitedir&quot; parameter containing the full path to the sitedir can be passed. If it is present, CELL will try it first. If needed for portability, the path can be constructed using File::Spec (e.g. the &quot;catfile&quot; method) or similar. It should be string containing the full path to the directory. If the &quot;sitedir&quot; argument points to a valid sitedir, it is loaded and OK is returned. If a &quot;sitedir&quot; argument is present but invalid, an ERR status results. If no &quot;sitedir&quot; argument was given, CELL continues to the next step.</dt> 
 
<dt>&quot;enviro&quot; parameter -- if no &quot;sitedir&quot; parameter is given, &quot;$CELL-&gt;load&quot; looks for a parameter called &quot;enviro&quot; which it interprets as the name of an environment variable containing the sitedir path. If the &quot;enviro&quot; argument points to a valid sitedir, it is loaded and OK is returned. If an &quot;enviro&quot; argument is present but invalid, an ERR status results. If there is no &quot;enviro&quot; argument at all, CELL continues to the next step.</dt> 
 
<dt>&quot;CELL_SITEDIR&quot; environment variable -- if no viable sitedir can be found by consulting the function call parameters, CELL's load routine falls back to this hardcoded environment variable. If the &quot;CELL_SITEDIR&quot; environment variable exists and points to a valid sitedir, it is loaded and OK is returned. If it exists but the directory is invalid, an ERR status is returned. If the environment variable doesn't exist, CELL writes a warning to the log (all attempts to find the sitedir failed). The return status in this case can be either WARN (if no sitedir was found in a previous call to the function) or OK if at least one sitedir has been loaded.</dt> 

</dl>
<p>The &quot;load&quot; routine is re-entrant: it can be called any number of times. On first call, it will load CELL's own sharedir, as well as any sitedir that can be found using the above algorithm. All further calls will just run the sitedir search algorithm again. Each time it will find and load at most one sitedir. CELL maintains a list of loaded sitedirs in &quot;$meta-&gt;CELL_META_SITEDIR_LIST&quot;.</p>
<p>For examples of how to call the &quot;load&quot; routine, see &quot;SYNOPSIS&quot; in App::CELL.</p>
<p><i>How configuration files are named</i></p>
<p>Once it finds a valid sitedir, CELL walks it (including <i>all</i> its subdirectories), assembling a list of filenames matching one four regular expressions:</p>
<dl> 
<dt>&quot;^.+_MetaConfig.pm$&quot; (meta)</dt> 
 
<dt>&quot;^.+_Config.pm$&quot; (core)</dt> 
 
<dt>&quot;^.+_SiteConfig.pm$&quot; (site)</dt> 
 
<dt>&quot;^.+_Message(_[^_]+){0,1}.conf$&quot; (message)</dt> 

</dl>
<p>Files with names that don't match any of the above regexes are ignored.</p>
<p>After the directory is walked, the files are loaded (i.e. parsed for config params and messages).</p>
<p>The syntax of these files is simple and should be obvious from an examination of CELL's own configuration files in the sharedir (&quot;config/&quot; in the distro). All four types of configuration file are there, with comments.</p>
<p>Since the configuration files are Perl modules, Perl itself is leveraged to parse them. Values can be any legal scalar value, so references to arrays, hashes, or subroutines can be used, as well as simple numbers and strings. For details, see &quot;SITE CONFIGURATION DIRECTORY&quot;, App::CELL::Config and App::CELL::Load.</p>
<p>Message file parsing is done by a parsing routine that resides in App::CELL::Load. For details on the syntax and how the parser works, see LOCALIZATION.</p> <h3>Configuration diagnostics</h3>
<p>CELL provides several ways for the application to find out if the configuration files were loaded properly. First of all, the load routine (&quot;$CELL-&gt;load&quot;) returns a status object: if the status is not OK, something went wrong and the application should look at the status more closely.</p>
<p>After program control returns from the load routine, the following methods and attributes can be used to find out what happened:</p>
<dl> 
<dt>&quot;$site-&gt;CELL_SHAREDIR_LOADED&quot; (boolean value)</dt> 
 
<dt>&quot;$site-&gt;CELL_SHAREDIR_FULLPATH&quot; (full path of CELL's sharedir)</dt> 
 
<dt>&quot;$meta-&gt;CELL_META_SITEDIR_LOADED&quot; (boolean value: true if at least one sitedir has been loaded)</dt> 
 
<dt>&quot;$meta-&gt;CELL_META_SITEDIR_LIST&quot; (reference to a list of all sitedirs that have been loaded -- full paths)</dt> 

</dl>
<p><i>Verbose and debug mode</i></p>
<p>The load routine takes two options to increase its verbosity. The first option, &quot;verbose&quot;, can be passed like this:</p>

<pre>    my $status = $CELL-&gt;load( verbose =&gt; 1 );
</pre>
<p>It causes the load routine to write additional information to the log. Since even this can easily be too much, the default value for &quot;verbose&quot; is zero (terse logging).</p>
<p>The load routine also has a &quot;debug&quot; mode which should be activated in combination with &quot;verbose&quot;. Debug mode is actually a function of the CELL logger, and is activated like this:</p>

<pre>    $log-&gt;init( debug_mode =&gt; 1 );
</pre>
<p>Ordinarily the logger suppresses all log messages below &quot;info&quot; level (i.e., &quot;debug&quot; and &quot;trace&quot;). When &quot;debug_mode&quot; is activated, all messages are logged, regardless of level.</p> <h3>Error handling</h3>
<p><i>STATUS OBJECTS</i></p>
<p>The most frequent case will be a status code of &quot;OK&quot; with no message (shown here with optional &quot;payload&quot;, which is whatever the function is supposed to return on success:</p>

<pre>    # all green
    return App::CELL::Status-&gt;new( level =&gt; 'OK',
                                  payload =&gt; $my_return_value,
                                );
</pre>
<p>To ensure this is as simple as possible in cases when no return value (other than the simple fact of an OK status) is needed, we provide a special constructor method:</p>

<pre>    # all green
    return App::CELL::Status-&gt;ok;
</pre>
<p>In most other cases, we will want the status message to be linked to the filename and line number where the &quot;new&quot; method was called. If so, we call the method like this:</p>

<pre>    # relative to me
    App::CELL::Status-&gt;new( level =&gt; 'ERR', 
                           code =&gt; 'CODE1',
                           args =&gt; [ 'foo', 'bar' ],
                         );
</pre>
<p>It is also possible to report the caller's filename and line number:</p>

<pre>    # relative to my caller
    App::CELL::Status-&gt;new( level =&gt; 'ERR', 
                           code =&gt; 'CODE1',
                           args =&gt; [ 'foo', 'bar' ],
                           caller =&gt; [ CORE::caller() ],
                         );
</pre>
<p>It is also possible to pass a message object in lieu of &quot;code&quot; and &quot;msg_args&quot; (this could be useful if we already have an appropriate message on hand):</p>

<pre>    # with pre-existing message object
    App::CELL::Status-&gt;new( level =&gt; 'ERR', 
                           msg_obj =&gt; $my_msg;
                         );
</pre>
<p>Permitted levels are listed in the @permitted_levels package variable in &quot;App::CELL::Log&quot;.</p> <h3>Localization</h3>
<p><i>Introduction</i></p>
<p>To an application programmer, localization may seem like a daunting proposition, and All strings the application displays to users must be replaced by variable names. Then you have to figure out where to put all the strings, translate them into multiple languages, write a library (or find an existing one) to display the right string in the right language at the right time and place. What is more, the application must be configurable, so the language can be changed by the user or the site administrator.</p>
<p>All of this is a lot of work, particularly for already existing, non-localized applications, but even for new applications designed from the start to be localizable.</p>
<p>App::CELL's objective is to provide a simple, straightforward way to write and maintain localizable applications in Perl. Notice the key word &quot;localizable&quot; -- the application may not, and most likely will not, be localized in the initial stages of development, but that is the time when localization-related design decisions need to be made. App::CELL tries to take some of the guesswork out of those decisions.</p>
<p>Later, when it really is time for the application to be translated into one or more additional languages, this becomes a relatively simple matter of translating a bunch of text strings that are grouped together in one or more configuration files with syntax so trivial that no technical expertise is needed to work with them. (Often, the person translating the application is not herself technically inclined.)</p> <h3>Localization with App::CELL</h3>
<p>All strings that may potentially need be localized (even if we don't have them translated into other languages yet) are placed in message files under the site configuration directory. In order to be found and parsed by App::CELL, message files must meet some basic conditions:</p>
<dl> 
<dt>1. file name format: &quot;AppName_Message_lang.conf&quot;</dt> 
 
<dt>2. file location: anywhere under the site configuration directory</dt> 
 
<dt>3. file contents: must be parsable</dt> 

</dl>
<p><i>Format of message file names</i></p>
<p>At initialization time, App::CELL walks the site configuration directory tree looking for filenames that meet certain regular expressions. The regular expression for message files is:</p>

<pre>    ^.+_Message(_[^_]+){0,1}.conf$
</pre>
<p>In less-precise human terms, this means that the initialization routine looks for filenames consisting of at least three, but possibly four, components:</p>
<dl> 
<dt>1. the application name (this can be anything)</dt> 
 
<dt>2. followed by &quot;_Message&quot;</dt> 
 
<dt>3. optionally followed by &quot;_languagetag&quot; where &quot;languagetag&quot; is a language tag (see &quot;..link..&quot; for details)</dt> 
 
<dt>4. ending in &quot;.conf&quot;</dt> 

</dl>
<p>Examples:</p>

<pre>    CELL_Message.conf
    CELL_Message_en.conf
    CELL_Message_cs-CZ.conf
    DifferentApplication_Message.conf
</pre>
<p><i>Location of message files</i></p>
<p>As noted above, message files will be found as long as they are readable and located anywhere under the base site configuration directory. For details on how this base site configuration directory is searched for and determined, see &quot;..link..&quot;.</p>
<p><i>How message files are parsed</i></p>
<p>Message files are parsed line-by-line. The parser routine is &quot;parse_message_file&quot; in the &quot;CELL::Load&quot; module. Lines beginning with a hash sign ('#') are ignored. The remaining lines are divided into &quot;stanzas&quot;, which must be separated by one or more blank lines.</p>
<p>Stanzas are interpreted as follows: the first line of the stanza should contain a message code, which is simply a string. Any legal Perl scalar value can be used, as long as it doesn't contain white space. CELL itself uses ALL_CAPS strings starting with &quot;CELL_&quot;.</p>
<p>The remaining lines of the stanza are assumed to be the message text. Two caveats here:</p>
<dl> 
<dt>1. In the configuration file, message text strings can be written on multiple lines</dt> 
 
<dt>2. However, this is intended purely as a convenience for the application programmer. When &quot;parse_message_file&quot; encounters multiple lines of text, it simply concatenated them together to form a single, long string.</dt> 

</dl>
<p>For details, see the &quot;parse_message_file&quot; function in &quot;App::CELL::Load&quot;, as well as App::CELL's own message file(s) in &quot;config/CELL&quot; directory of the App::CELL distro.</p> <h3>How the language is determined</h3>
<p>Internally, each message text string is stored along with a language tag, which defines which language the message text is written in. The language tag is derived from the filename using a regular expression like this one:</p>

<pre>    _Message_([^_]+).conf$
</pre>
<p>(The part in parentheses signifies the part between &quot;_Message_&quot; and &quot;.conf&quot; -- this is stored in the &quot;language&quot; attribute of the message object.)</p>
<p>No sanity checks are conducted on the language tag. Whatever string the regular expression produces becomes the language tag for all messages in that file. If no language tag is found, CELL first looks for a config parameter called &quot;CELL_DEFAULT_LANGUAGE&quot; and, failing that, the hard-coded fallback value is &quot;en&quot;.</p>
<p>I'll repeat that, since it's important: CELL assumes that the message file names contain the relevant language tag. If the message file name is &quot;MyApp_Message_foo-bar.conf&quot;, then CELL will tag all messages in that file as being in the &quot;foo-bar&quot; language. Message files can also be named like this: &quot;MyApp_Message.conf&quot;, i.e. without a language tag. In this case, CELL will attempt to determine the default language from a site configuration parameter (&quot;CELL_DEFAULT_LANGUAGE&quot;). If this parameter is not set, then CELL will give up and assume that all message text strings are in English (language tag &quot;en&quot; -- CELL's author's native tongue).</p> <h3>Language tags in general</h3>
<p>See the W3C's &quot;Language tags in HTML and XML&quot; white paper for a detailed explanation of language tags:</p>

<pre>    L&lt;http://www.w3.org/International/articles/language-tags/&gt;
</pre>
<p>And see here for list of all language tags:</p>

<pre>    L&lt;http://www.langtag.net/registries/lsr-language.txt&gt;
</pre>
<p>Note that you should use hyphens, and not underscores, to separate components within the language tag, i.e.:</p>

<pre>    MyApp_Message_cs-CZ.conf   # correct
    MyApp_Message_cs_CZ.conf   # WRONG!!
</pre>
<p>Non-ASCII characters in config/message file names: may or may not work. Better to avoid them.</p> <h3>Normal usage</h3>
<p>In normal usage, the programmer adds messages to the respective message files. After CELL initialization, these messages (or, more precisely, message code-language pairs) will be available to the programmer to use, either directly via CELL::Message-&gt;new or indirectly as status codes.</p>
<p>If a message code has text strings in multiple languages, these language variants can be obtained by specifying the &quot;lang&quot; parameter to CELL::Message-&gt;new. If the &quot;lang&quot; parameter is not specified, CELL will always try to use the default language (&quot;CELL_DEF_LANG&quot; or English if that parameter has not been set).</p> <h3>Logging</h3>
<p>CELL's logging facility is based on Log::Any. In practice, this means that App::CELL::Log is simply a wrapper around this useful module. To use it, one imports the Log::Any singleton via App::CELL like this:</p>

<pre>    use App::CELL qw( $log );
</pre>
<p>Since this <i>is</i> the Log::Any singleton, all Log::Any methods can be used with it. CELL provides some conveniences, but they are optional. Actually, if the developer does not intend to use any of CELL's conveniences, there is no reason to import it through App::CELL at all and one can use Log::Any directly. In this case, CELL's log messages will go to the same log as the application's provided the Log::Any category is the same as the CELL &quot;appname&quot;.</p>
<p>See &quot;Verbose and debug mode&quot; for a description of how to increase logging verbosity of the load routine.</p> <h2>CAVEATS</h2> <h3>Internal parameters</h3>
<p>App::CELL stores its own parameters (mostly meta and core, but also one site param) in a separate directory, but when loaded they end up in the same namespaces as the application's meta, core, and site parameters. The names of these internal parameters are always prefixed with &quot;CELL_&quot;.</p>
<p>Therefore, the application programmer should avoid using parameters starting with &quot;CELL_&quot;.</p> <h3>Mutable and immutable parameters</h3>
<p>It is important to realize that, although core parameters can be overridden by site parameters, internally the values of both are immutable. Although it is possible to change them by cheating, the 'set' method of $core and $site will refuse to change the value of an existing core/site parameter.</p>
<p>Therefore, use $meta to store mutable values.</p> <h3>Taint mode</h3>
<p>Since it imports configuration data at runtime from files supplied by the user, App::CELL should not be run under taint mode. The &quot;load&quot; routine checks this and will refuse to do anything if running with &quot;-T&quot;.</p>
<p>To recapitulate: don't run App::CELL in taint mode.</p> <h3>Installation issues with CELL internal sharedir</h3>
<p>The easiest way to install App::CELL is to use a package manager (e.g. &quot;zypper&quot;). Another way to install directly from CPAN using, e.g., &quot;cpanm&quot;). The former way installs to the &quot;vendor_perl&quot; tree, while the latter installs to the &quot;site_perl&quot; tree.</p>
<p>If you install two different versions of App::CELL, one via package manager and another directly from CPAN, a conflict can arise, and it may be necessary to examine CELL's log to determine which one is being used.</p>
<p>Even after running, e.g., &quot;cpanm -U App::CELL&quot;, to uninstall from &quot;site_perl&quot;, I found that CELL's internal sharedir remained intact in the &quot;site_perl&quot; tree and had to be wiped manually.</p>
<p>As long as you always install either one way or other other (i.e. package manager or direct from CPAN), you won't get bitten by this.</p> <h2>COMPONENTS</h2> <h3>App::CELL</h3>
<p>This top-level module exports a singleton, $CELL, which is all the application programmer needs to gain access to the CELL's key functions.</p> <h3>&quot;App::CELL::Config&quot;</h3>
<p>This module provides CELL's Configuration functionality.</p> <h3>&quot;App::CELL::Guide&quot;</h3>
<p>This guide.</p> <h3>&quot;App::CELL::Load&quot;</h3>
<p>This module hides all the complexity of loading messages and config params from files in two directories: (1) the App::CELL distro sharedir containing App::CELL's own configuration, and (2) the site configuration directory, if present.</p> <h3>&quot;App::CELL::Log&quot;</h3>
<p>Logging is accomplished by using and extending Log::Any.</p> <h3>&quot;App::CELL::Message&quot;</h3>
<p>Localization is on the wish-list of many software projects. With CELL, the programmer can easily design and write my application to be localizable from the very beginning, without having to invest much effort.</p> <h3>&quot;App::CELL::Status&quot;</h3>
<p>Provides CELL's error-handling functionality. Since status objects inherit from message objects, the application programmer can instruct CELL to generate localized status messages (errors, warnings, notices) if desired.</p> <h3>&quot;App::CELL::Test&quot;</h3>
<p>Some routines used by CELL's test suite.</p> <h3>&quot;App::CELL::Util&quot;</h3>
<p>Some generalized utility routines.</p> <h2>RATIONALE</h2>
<p>In the author's experience, applications written for &quot;users&quot; (however that term may be defined) frequently need to:</p>
<dl> 
<dt>1. be configurable by the user or site administrator</dt> 
 
<dt>2. handle errors robustly, without hangs and crashes</dt> 
 
<dt>3. potentially display messages in various languages</dt> 
 
<dt>4. log various types of messages to syslog</dt> 

</dl>
<p>Since these basic functions seem to work well together, CELL is designed to provide them in an integrated, well-documented, straightforward, and reusable package.</p>
