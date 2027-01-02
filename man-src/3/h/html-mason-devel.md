---
title: "HTML::Mason::Devel(3)"
name: "html-mason-devel"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-devel/"
description: "HTML::Mason::Devel – Mason Developer's Manual"
---

<p>HTML::Mason::Devel – Mason Developer's Manual</p> <h2>DESCRIPTION</h2>
<p>This manual is written for content developers who know HTML and at least a little Perl. The goal is to write, run, and debug Mason components.</p>
<p>If you are the webmaster (or otherwise responsible for the Mason installation), you should also read the administrator's manual. There you will find information about site configuration, performance tuning, component caching, and so on.</p>
<p>If you are a developer just interested in knowing more about Mason's capabilities and implementation, then the administrator's manual is for you too.</p>
<p>We strongly suggest that you have a working Mason to play with as you work through these examples. Other component examples can be found in the &quot;samples/&quot; directory.</p>
<p>While Mason can be used for tasks besides implementing a dynamic web site, that is what <i>most</i> people want to do with Mason, and is thus the focus of this manual.</p>
<p>If you are planning to use Mason outside of the web, this manual will still be useful, of course. Also make sure to read the running outside of mod_perl section of the administrator's manual.</p> <h2>HOW TO USE THIS MANUAL</h2>
<p>If you are just learning Mason and want to get started quickly, we recommend the following sections:</p>
<p>o What Are Components?</p>
<p>o In-Line Perl Sections</p>
<p>o Calling Components</p>
<p>o Top-Level Components</p>
<p>o Passing Parameters</p>
<p>o Initialization and Cleanup (mainly &quot;&lt;%init&gt;&quot;)</p>
<p>o Web-Specific Features</p>
<p>o Common Traps</p> <h2>WHAT ARE COMPONENTS?</h2>
<p>The component - a mix of Perl and HTML - is Mason's basic building block and computational unit. Under Mason, web pages are formed by combining the output from multiple components. An article page for a news publication, for example, might call separate components for the company masthead, ad banner, left table of contents, and article body. Consider this layout sketch:</p>

<pre>    +---------+------------------+
    |Masthead | Banner Ad        |
    +---------+------------------+
    |         |                  |
    |+-------+|Text of Article ..|
    ||       ||                  |
    ||Related||Text of Article ..|
    ||Stories||                  |
    ||       ||Text of Article ..|
    |+-------+|                  |
    |         +------------------+
    |         | Footer           |
    +---------+------------------+
</pre>
<p>The top level component decides the overall page layout, perhaps with HTML tables. Individual cells are then filled by the output of subordinate components, one for the Masthead, one for the Footer, etc. In practice pages are built up from as few as one, to as many as twenty or more components.</p>
<p>This component approach reaps many benefits in a web environment. The first benefit is <i>consistency</i>: by embedding standard design elements in components, you ensure a consistent look and make it possible to update the entire site with just a few edits. The second benefit is <i>concurrency</i>: in a multi-person environment, one person can edit the masthead while another edits the table of contents. A last benefit is <i>reuseability</i>: a component produced for one site might be useful on another. You can develop a library of generally useful components to employ on your sites and to share with others.</p>
<p>Most components emit chunks of HTML. &quot;Top level&quot; components, invoked from a URL, represent an entire web page. Other, subordinate components emit smaller bits of HTML destined for inclusion in top level components.</p>
<p>Components receive form and query data from HTTP requests. When called from another component, they can accept arbitrary parameter lists just like a subroutine, and optionally return values. This enables a type of component that does not print any HTML, but simply serves as a function, computing and returning a result.</p>
<p>Mason actually compiles components down to Perl subroutines, so you can debug and profile component-based web pages with standard Perl tools that understand the subroutine concept, e.g. you can use the Perl debugger to step through components, and <b>Devel::DProf</b> to profile their performance.</p> <h2>IN-LINE PERL SECTIONS</h2>
<p>Here is a simple component example:</p>

<pre>    &lt;%perl&gt;
    my $noun = 'World';
    my @time = localtime;
    &lt;/%perl&gt;
    Hello &lt;% $noun %&gt;,
    % if ( $time[2] &lt; 12 ) {
    good morning.
    % } else {
    good afternoon.
    % }
</pre>
<p>After 12 pm, the output of this component is:</p>

<pre>    Hello World, good afternoon.
</pre>
<p>This short example demonstrates the three primary &quot;in-line&quot; Perl sections. In-line sections are generally embedded within HTML and execute in the order they appear. Other sections (&quot;&lt;%init&gt;&quot;, &quot;&lt;%args&gt;&quot;, etc.) are tied to component events like initialization, cleanup, and argument definition.</p>
<p>The parsing rules for these Perl sections are as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>Blocks of the form &lt;% xxx %&gt; are replaced with the result of evaluating xxx as a single Perl expression. These are often used for variable replacement. such as 'Hello, &lt;% $name %&gt;!'.</dd> 
<dt>2.</dt> 
<dd>Lines beginning with a '%' character are treated as Perl.</dd> 
<dt>3.</dt> 
<dd>Multiline blocks of Perl code can be inserted with the &quot;&lt;%perl&gt;&quot; .. &quot;&lt;/%perl&gt;&quot; tag. The enclosed text is executed as Perl and the return value, if any, is discarded. <p>The &quot;&lt;%perl&gt;&quot; tag, like all block tags in Mason, is case-insensitive. It may appear anywhere in the text, and may span any number of lines.</p> </dd>
</dl> <h3>Examples and Recommended Usage</h3>
<p><b>% lines</b></p>
<p>Most useful for conditional and loop structures - if, while, foreach, , etc. - as well as side-effect commands like assignments. To improve readability, always put a space after the '%'. Examples:</p>
<p>o Conditional code</p>

<pre>    % my $ua = $r-&gt;header_in('User-Agent');
    % if ($ua =~ /msie/i) {
    Welcome, Internet Explorer users
    ...
    % } elsif ($ua =~ /mozilla/i) {
    Welcome, Netscape users
    ...
    % }
</pre>
<p>o HTML list formed from array</p>

<pre>    &lt;ul&gt;
    % foreach $item (@list) {
    &lt;li&gt;&lt;% $item %&gt;&lt;/li&gt;
    % }
    &lt;/ul&gt;
</pre>
<p>o HTML list formed from hash</p>

<pre>    &lt;ul&gt;
    % while (my ($key,$value) = each(%ENV)) {
    &lt;li&gt;
    &lt;b&gt;&lt;% $key %&gt;&lt;/b&gt;: &lt;% $value %&gt;
    &lt;/li&gt;
    % }
    &lt;/ul&gt;
</pre>
<p>o HTML table formed from list of hashes</p>

<pre>    &lt;table&gt;
    % foreach my $h (@loh) {
    &lt;tr&gt;
    &lt;td&gt;&lt;% $h-&gt;{foo} %&gt;&lt;/td&gt;
    &lt;td bgcolor=#ee0000&gt;&lt;% $h-&gt;{bar} %&gt;&lt;/td&gt;
    &lt;td&gt;&lt;% $h-&gt;{baz} %&gt;&lt;/td&gt;
    &lt;/tr&gt;
    % }
    &lt;/table&gt;
</pre>
<p><b>&lt;% xxx %&gt;</b></p>
<p>Most useful for printing out variables, as well as more complex expressions. To improve readability, always separate the tag and expression with spaces. Examples:</p>

<pre>  Dear &lt;% $name %&gt;: We will come to your house at &lt;% $address %&gt; in the
  fair city of &lt;% $city %&gt; to deliver your $&lt;% $amount %&gt; dollar prize!
  The answer is &lt;% ($y+8) % 2 %&gt;.
  You are &lt;% $age &lt; 18 ? 'not' : '' %&gt; permitted to enter this site.
</pre>
<p><b>&lt;%perl&gt; xxx &lt;/%perl&gt;</b></p>
<p>Useful for Perl blocks of more than a few lines.</p> <h2>MASON OBJECTS</h2>
<p>This section describes the various objects in the Mason universe. If you're just starting out, all you need to worry about initially are the request objects.</p> <h3>Request Objects</h3>
<p>Two global per-request objects are available to all components: $r and $m.</p>
<p>$r, the mod_perl request object, provides a Perl API to the current Apache request. It is fully described in Apache.pod. Here is a sampling of methods useful to component developers:</p>

<pre>    $r-&gt;uri             # the HTTP request URI
    $r-&gt;header_in(..)   # get the named HTTP header line
    $r-&gt;content_type    # set or retrieve content-type
    $r-&gt;header_out(..)  # set or retrieve an outgoing header
    $r-&gt;content         # don't use this one! (see Tips and Traps)
</pre>
<p>$m, the Mason request object, provides an analogous API for Mason. Almost all Mason features not activated by syntactic tags are accessed via $m methods. You'll be introduced to these methods throughout this document as they are needed. For a description of all methods see <b>HTML::Mason::Request</b>.</p>
<p>Because these are always set inside components, you should not ever define other variables with the same name, or else your code may fail in strange and mysterious ways.</p> <h3>Component Objects</h3>
<p>Mason provides an object API for components, allowing you to query a component's various associated files, arguments, etc. For a description of all methods see <b>HTML::Mason::Component</b>. Typically you get a handle on a component object from request methods like &quot;$m-&gt;current_comp&quot; and &quot;$m-&gt;fetch_comp&quot;.</p>
<p>Note that for many basic applications all you'll want to do with components is call them, for which no object method is needed. See next section.</p> <h3>System Objects</h3>
<p>Many system objects share the work of serving requests in Mason: HTML::Mason::Lexer, HTML::Mason::Compiler, HTML::Mason::Interp, HTML::Mason::Resolver, and HTML::Mason::ApacheHandler are examples. The administrator creates these objects and provides parameters that shape Mason's behavior. As a pure component developer you shouldn't need to worry about or access these objects, but occasionally we'll mention a relevant parameter.</p> <h2>CALLING COMPONENTS</h2>
<p>Mason pages often are built not from a single component, but from multiple components that call each other in a hierarchical fashion.</p> <h3>Components that output HTML</h3>
<p>To call one component from another, use the &lt;&amp; &amp;&gt; tag:</p>

<pre>    &lt;&amp; comp_path, [name=&gt;value, ...] &amp;&gt;
</pre>
<dl> 
<dt>comp_path:</dt> 
<dd>The component path. With a leading '/', the path is relative to the component root (comp_root). Otherwise, it is relative to the location of the calling component.</dd> 
<dt>name =&gt; value pairs:</dt> 
<dd>Parameters are passed as one or more &quot;name =&gt; value&quot; pairs, e.g. &quot;player =&gt; 'M. Jordan'&quot;.</dd>
</dl>
<p>comp_path may be a literal string (quotes optional) or a Perl expression that evaluates to a string. To eliminate the need for quotes in most cases, Mason employs some magic parsing: If the first character is one of &quot;[\w/_.]&quot;, comp_path is assumed to be a literal string running up to the first comma or &amp;&gt;. Otherwise, comp_path is evaluated as an expression.</p>
<p>Here are some examples:</p>

<pre>    # relative component paths
    &lt;&amp; topimage &amp;&gt;
    &lt;&amp; tools/searchbox &amp;&gt;
    # absolute component path
    &lt;&amp; /shared/masthead, color=&gt;'salmon' &amp;&gt;
    # this component path MUST have quotes because it contains a comma
    &lt;&amp; &quot;sugar,eggs&quot;, mix=&gt;1 &amp;&gt;
    # variable component path
    &lt;&amp; $comp &amp;&gt;
    # variable component and arguments
    &lt;&amp; $comp, %args &amp;&gt;
    # you can use arbitrary expression for component path, but it cannot
    # begin with a letter or number; delimit with () to remedy this
    &lt;&amp; (int(rand(2)) ? 'thiscomp' : 'thatcomp'), id=&gt;123 &amp;&gt;
</pre>
<p>Several request methods also exist for calling components. &quot;$m-&gt;comp&quot; performs the equivalent action to &lt;&amp; &amp;&gt;:</p>

<pre>    $m-&gt;comp('/shared/masthead', color=&gt;'salmon');
</pre>
<p>&quot;$m-&gt;scomp&quot; is like the sprintf version of &quot;$m-&gt;comp&quot;: it returns the component output, allowing the caller to examine and modify it before printing:</p>

<pre>    my $masthead = $m-&gt;scomp('/shared/masthead', color=&gt;'salmon');
    $masthead =~ ...;
    $m-&gt;print($masthead);
</pre> <h3>Component Calls with Content</h3>
<p>Components can be used to filter part of the page's content using an extended component syntax.</p>

<pre>    &lt;&amp;| /path/to/comp &amp;&gt; this is the content &lt;/&amp;&gt;
    &lt;&amp;| comp, arg1 =&gt; 'hi' &amp;&gt; filters can take arguments &lt;/&amp;&gt;
    &lt;&amp;| comp &amp;&gt; content can include &lt;% &quot;tags&quot; %&gt; of all kinds &lt;/&amp;&gt;
    &lt;&amp;| comp1 &amp;&gt; nesting is also &lt;&amp;| comp2 &amp;&gt; OK &lt;/&amp;&gt; &lt;/&amp;&gt;
    &lt;&amp;| SELF:method1 &amp;&gt; subcomponents can be filters &lt;/&amp;&gt;
</pre>
<p>The filtering component can be called in all the same ways a normal component is called, with arguments and so forth. The only difference between a filtering component and a normal component is that a filtering component is expected to fetch the content by calling $m-&gt;content and do something with it.</p>
<p>The ending tag may optionally contain the name of the component, and Mason will verify that it matches the name in the starting tag. This may be helpful when the tags are far apart or nested. To avoid ambiguous situations, this is only allowed when the component name is an unquoted literal (starting with &quot;[\w/_.]&quot;). For anything more complicated, such as &quot;&lt;|&amp; $var &amp;&gt;&quot; or &quot;&lt;&amp;| 'name' &amp;&gt;&quot;, the simple &quot;&lt;/&amp;&gt;&quot; form must be used.</p>

<pre>   &lt;&amp;| &quot;outer&quot; &amp;&gt;
     &lt;&amp;| /inner/comp, arg=&gt;'this' &amp;&gt;
       &lt;&amp;| .mycomp &amp;&gt;
          Yada yada yada
       &lt;/&amp; .mycomp &gt;
     &lt;/&amp; /inner/comp &gt;
   &lt;/&amp;&gt;
</pre>
<p>Here is an example of a component used for localization. Its content is a series of strings in different languages, and it selects the correct one based on a global $lang variable, which could be setup in a site-level autohandler.</p>

<pre>   &lt;&amp;| /i18n/itext &amp;&gt;
      &lt;en&gt;Hello, &lt;% $name %&gt; This is a string in English&lt;/en&gt;
      &lt;de&gt;Schoene Gruesse, &lt;% $name %&gt;, diese Worte sind auf Deutsch&lt;/de&gt;
      &lt;pig&gt;ellohay &lt;% substr($name,2).substr($name,1,1).'ay' %&gt;,
      isthay isay igpay atinlay&lt;/pig&gt;
   &lt;/&amp;&gt;
</pre>
<p>Here is the <i>/i18n/itext</i> component:</p>

<pre>   &lt;% $text %&gt;
   &lt;%init&gt;
   # this assumes $lang is a global variable which has been set up earlier.
   local $_ = $m-&gt;content;
   my ($text) = m{&lt;$lang&gt;(.*?)&lt;/$lang&gt;};
   &lt;/%init&gt;
</pre>
<p>You can explicitly check whether a component has passed content by checking the boolean &quot;$m-&gt;has_content&quot;. This allows you to write a component that will do different things depending on whether it was passed content. However, before overloading a component in this way, consider whether splitting the behavior into two distinct components would work as well.</p>
<p>If a normal component which does not call &quot;$m-&gt;content&quot; is called with content, the content will not be output.</p>
<p>If you wrap a filtering component call around the entire component, the result will be functionally similar to a &quot;&lt;%filter&gt;&quot; section. See also Filtering.</p> <h3>Advanced Components Calls with Content</h3>
<p>Internally &quot;$m-&gt;content&quot; is implemented with a closure containing the part of the component which is the content. In English, that means that any mason tags and perl code in the content are evaluated when &quot;$m-&gt;content&quot; is called, and &quot;$m-&gt;content&quot; returns the text which would have been output by mason. Because the contents are evaluated at the time that &quot;$m-&gt;content&quot; is called, one can write components which act as control structures or which output their contents multiple times with different values for the variables (can you say taglibs?).</p>
<p>The tricky part of using filter components as control structures is setting up variables which can be accessed from both the filter component and the content, which is in the component which calls the filter component. The content has access to all variables in the surrounding component, but the filtering component does not. There are two ways to do this: use global variables, or pass a reference to a lexical variable to the filter component.</p>
<p>Here is a simple example using the second method:</p>

<pre>    % my $var;
    &lt;ol&gt;
    &lt;&amp;| list_items , list =&gt; \@items, var =&gt; \$var &amp;&gt;
    &lt;li&gt; &lt;% $var %&gt;&lt;/li&gt;
    &lt;/&amp;&gt;
    &lt;/ol&gt;
</pre>
<p>list_items component:</p>

<pre>    &lt;%args&gt;
    @list
    $var
    &lt;/%args&gt;
    % foreach (@list) {
    % $$var = $_;  # $var is a reference
    &lt;% $m-&gt;content %&gt;
    % }
</pre>
<p>Using global variables can be somewhat simpler. Below is the same example, with $var defined as a global variable. The site administrator must make sure that $var is included in Mason's allow_globals parameter. Local-izing $var within the filter component will allow the list_items component to be nested.</p>

<pre>    &lt;ol&gt;
    &lt;&amp;| list_items, list =&gt; \@items &amp;&gt;
    &lt;li&gt; &lt;% $var %&gt;&lt;/li&gt;
    &lt;/&amp;&gt;
    &lt;/ol&gt;
</pre>
<p>list_items component:</p>

<pre>    &lt;%args&gt;
    @list
    &lt;/%args&gt;
    % foreach (@list) {
    % local $var = $_;
    &lt;% $m-&gt;content %&gt;
    % }
</pre>
<p>Besides remembering to include $var in allow_globals, the developers should take care not to use that variable is other places where it might conflict with usage by the filter component. Local-izing $var will also provide some protection against using it in other places.</p>
<p>An even simpler method is to use the $_ variable. It is already global, and is automatically local-ized by the foreach statement:</p>

<pre>    &lt;ol&gt;
    &lt;&amp;| list_items, list =&gt; \@items &amp;&gt;
    &lt;li&gt; &lt;% $_ %&gt; &lt;/li&gt;
    &lt;/&amp;&gt;
    &lt;/ol&gt;
</pre>
<p>list_items component:</p>

<pre>    &lt;%args&gt;
    @list
    &lt;/%args&gt;
    % foreach (@list) {
    &lt;% $m-&gt;content %&gt;
    % }
</pre> <h3>Components that Return Values</h3>
<p>So far you have seen components used solely to output HTML. However, components may also be used to return values.</p>
<p>While we will demonstrate how this is done, we strongly encourage you to put code like this in modules instead. There are several reasons why this is a good idea:</p>
<ul> <li>You can re-use this code outside of Mason.</li> <li>It is easy to preload module code when running under mod_perl, which can lower memory usage.</li> <li>Using Mason components as subroutines is slower than just using modules to do the same thing.</li> <li>It's easier to regression test module code.</li>
</ul>
<p>With that being said, there are times when you may want to write a component which returns a value.</p>
<p>As an example, you might have a component &quot;is_netscape&quot; that analyzes the user agent to determine whether it is a Netscape browser:</p>

<pre>    &lt;%init&gt;
    my $ua = $r-&gt;header_in('User-Agent');
    return ($ua =~ /Mozilla/i &amp;&amp; $ua !~ /MSIE/i) ? 1 : 0;
    &lt;/%init&gt;
</pre>
<p>Because components are implemented underneath with Perl subroutines, they can return values and even understand scalar/list context. e.g. The result of <b>wantarray()</b> inside a component will reflect whether the component was called in scalar or list context.</p>
<p>The &lt;&amp; &amp;&gt; notation only calls a component for its side-effect, and discards its return value, if any. To get at the return value of a component, use the &quot;$m-&gt;comp&quot; command:</p>

<pre>    % if ($m-&gt;comp('is_netscape')) {
    Welcome, Netscape user!
    % }
</pre>
<p>Mason adds a &quot;return undef&quot; to the bottom of each component to provide an empty default return value. To return your own value from a component, you <i>must</i> use an explicit &quot;return&quot; statement. You cannot rely on the usual Perl trick of letting return values &quot;fall through&quot;.</p>
<p>While it is possible for a component to generate output <b>and</b> return values, there is very little reason for a component to do both. For example, it would not be very friendly for &quot;is_netscape&quot; to output &quot;hi Mom&quot; while it was computing its value, thereby surprising the &quot;if&quot; statement! Conversely, any value returned by an output generating component would typically be discarded by the &lt;&amp; &amp;&gt; tag that invoked it.</p> <h3>Subrequests</h3>
<p>You may sometimes want to have a component call go through all the steps that the initial component call goes through, such as checking for autohandlers and dhandlers. To do this, you need to execute a subrequest.</p>
<p>A subrequest is simply a Mason Request object and has all of the methods normally associated with one.</p>
<p>To create a subrequest you simply use the &quot;$m-&gt;make_subrequest&quot; method. This method can take any parameters belonging to HTML::Mason::Request, such as autoflush or out_method. Once you have a new request object you simply call its &quot;exec&quot; method to execute it, which takes exactly the same parameters as the &quot;comp&quot; method.</p>
<p>Since subrequests inherit their parent request's parameters, output from a component called via a subrequest goes to the same destination as output from components called during the parent request. Of course, you can change this.</p>
<p>Here are some examples:</p>

<pre>  &lt;%perl&gt;
   my $req = $m-&gt;make_subrequest( comp =&gt; '/some/comp', args =&gt; [ id =&gt; 172 ] );
   $req-&gt;exec;
  &lt;/%perl&gt;
</pre>
<p>If you want to capture the subrequest's output in a scalar, you can simply pass an out_method parameter to &quot;$m-&gt;make_subrequest&quot;:</p>

<pre>  &lt;%perl&gt;
   my $buffer;
   my $req =
       $m-&gt;make_subrequest
           ( comp =&gt; '/some/comp', args =&gt; [ id =&gt; 172 ], out_method =&gt; \$buffer );
   $req-&gt;exec;
  &lt;/%perl&gt;
</pre>
<p>Now $buffer contains all the output from that call to <i>/some/comp</i>.</p>
<p>For convenience, Mason also provides an &quot;$m-&gt;subexec&quot; method. This method takes the same arguments as &quot;$m-&gt;comp&quot; and internally calls &quot;$m-&gt;make_subrequest&quot; and then &quot;exec&quot; on the created request, all in one fell swoop. This is useful in cases where you have no need to override any of the parent request object's attributes.</p>
<p>By default, output from a subrequest appears inline in the calling component, at the point where it is executed. If you wish to do something else, you will need to explicitly override the subrequest's out_method parameter.</p>
<p>Mason Request objects are only designed to handle a single call to &quot;exec&quot;. If you wish to make multiple subrequests, you must create a new subrequest object for each one.</p> <h2>TOP-LEVEL COMPONENTS</h2>
<p>The first component invoked for a page (the &quot;top-level component&quot;) resides within the DocumentRoot and is chosen based on the URL. For example:</p>

<pre>    http://www.foo.com/mktg/prods.html?id=372
</pre>
<p>Mason converts this URL to a filename, e.g. <i>/usr/local/www/htdocs/mktg/prods.html</i>. Mason loads and executes that file as a component. In effect, Mason calls</p>

<pre>    $m-&gt;comp('/mktg/prods.html', id=&gt;372)
</pre>
<p>This component might in turn call other components and execute some Perl code, or it might contain nothing more than static HTML.</p> <h3>dhandlers</h3>
<p>What happens when a user requests a component that doesn't exist? In this case Mason scans backward through the URI, checking each directory for a component named <i>dhandler</i> (&quot;default handler&quot;). If found, the dhandler is invoked and is expected to use &quot;$m-&gt;dhandler_arg&quot; as the parameter to some access function, perhaps a database lookup or location in another filesystem. In a sense, dhandlers are similar in spirit to Perl's AUTOLOAD feature; they are the &quot;component of last resort&quot; when a URL points to a non-existent component.</p>
<p>Consider the following URL, in which <i>newsfeeds/</i> exists but not the subdirectory <i>LocalNews</i> nor the component <i>Story1</i>:</p>

<pre>    http://myserver/newsfeeds/LocalNews/Story1
</pre>
<p>In this case Mason constructs the following search path:</p>

<pre>    /newsfeeds/LocalNews/Story1         =&gt; no such thing
    /newsfeeds/LocalNews/dhandler       =&gt; no such thing
    /newsfeeds/dhandler                 =&gt; found! (search ends)
    /dhandler
</pre>
<p>The found dhandler would read &quot;LocalNews/Story1&quot; from &quot;$m-&gt;dhandler_arg&quot; and use it as a retrieval key into a database of stories.</p>
<p>Here's how a simple /newsfeeds/dhandler might look:</p>

<pre>    &lt;&amp; header &amp;&gt;
    &lt;b&gt;&lt;% $headline %&gt;&lt;/b&gt;&lt;p&gt;
    &lt;% $body %&gt;
    &lt;&amp; footer &amp;&gt;
    &lt;%init&gt;
    my $arg = $m-&gt;dhandler_arg;                # get rest of path
    my ($section, $story) = split(&quot;/&quot;, $arg);  # split out pieces
    my $sth = $DBH-&gt;prepare
        (qq{SELECT headline,body FROM news
            WHERE section = ? AND story = ?);
    $sth-&gt;execute($section, $story);
    my ($headline, $body) = $sth-&gt;fetchrow_array;
    return 404 if !$headline;                  # return &quot;not found&quot; if no such story
    &lt;/%init&gt;
</pre>
<p>By default dhandlers do not get a chance to handle requests to a directory itself (e.g. <i>/newsfeeds</i>). These are automatically deferred to Apache, which generates an index page or a FORBIDDEN error. Often this is desirable, but if necessary the administrator can let in directory requests as well; see the allowing directory requests section of the administrator's manual.</p>
<p>A component or dhandler that does not want to handle a particular request may defer control to the next dhandler by calling &quot;$m-&gt;decline&quot;.</p>
<p>When using dhandlers under mod_perl, you may find that sometimes Apache will not set a content type for a response. This usually happens when a dhandler handles a request for a non-existent file or directory. You can add a &quot;&lt;Location&gt;&quot; or &quot;&lt;LocationMatch&gt;&quot; block containing a &quot;SetType&quot; directive to your Apache config file, or you can just set the content type dynamically by calling &quot;$r-&gt;content_type&quot;.</p>
<p>The administrator can customize the file name used for dhandlers with the dhandler_name parameter.</p> <h3>autohandlers</h3>
<p>Autohandlers allow you to grab control and perform some action just before Mason calls the top-level component. This might mean adding a standard header and footer, applying an output filter, or setting up global variables.</p>
<p>Autohandlers are directory based. When Mason determines the top-level component, it checks that directory and all parent directories for a component called <i>autohandler</i>. If found, the autohandler is called first. After performing its actions, the autohandler typically calls &quot;$m-&gt;call_next&quot; to transfer control to the original intended component.</p>
<p>&quot;$m-&gt;call_next&quot; works just like &quot;$m-&gt;comp&quot; except that the component path and arguments are implicit. You can pass additional arguments to &quot;$m-&gt;call_next&quot;; these are merged with the original arguments, taking precedence in case of conflict. This allows you, for example, to override arguments passed in the URL.</p>
<p>Here is an autohandler that adds a common header and footer to each page underneath its directory:</p>

<pre>    &lt;html&gt;
    &lt;head&gt;&lt;title&gt;McHuffy Incorporated&lt;/title&gt;&lt;/head&gt;
    &lt;body style=&quot;background-color: pink&quot;&gt;
    % $m-&gt;call_next;
    &lt;hr /&gt;
    Copyright 1999 McHuffy Inc.
    &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>Same idea, using components for the header/footer:</p>

<pre>    &lt;&amp; /shared/header &amp;&gt;
    % $m-&gt;call_next;
    &lt;&amp; /shared/footer &amp;&gt;
</pre>
<p>The next autohandler applies a filter to its pages, adding an absolute hostname to relative image URLs:</p>

<pre>    % $m-&gt;call_next;
    &lt;%filter&gt;
    s{(&lt;img[^&gt;]+src=\&quot;)/} {$1http://images.mysite.com/}ig;
    &lt;/%filter&gt;
</pre>
<p>Most of the time autohandler can simply call &quot;$m-&gt;call_next&quot; without needing to know what the next component is. However, should you need it, the component object is available from &quot;$m-&gt;fetch_next&quot;. This is useful for calling the component manually, e.g. if you want to suppress some original arguments or if you want to use &quot;$m-&gt;scomp&quot; to store and process the output.</p>
<p>If more than one autohandler applies to a page, each autohandler gets a chance to run. The top-most autohandler runs first; each &quot;$m-&gt;call_next&quot; transfers control to the next autohandler and finally to the originally called component. This allows you, for example, to combine general site-wide templates and more specific section-based templates.</p>
<p>Autohandlers can be made even more powerful in conjunction with Mason's object-oriented style features: methods, attributes, and inheritance. In the interest of space these are discussed in a separate section, Object-Oriented Techniques.</p>
<p>The administrator can customize the file name used for autohandlers with the autohandler_name parameter.</p> <h3>dhandlers vs. autohandlers</h3>
<p>dhandlers and autohandlers both provide a way to exert control over a large set of URLs. However, each specializes in a very different application. The key difference is that dhandlers are invoked only when no appropriate component exists, while autohandlers are invoked only in conjunction with a matching component.</p>
<p>As a rule of thumb: use an autohandler when you have a set of components to handle your pages and you want to augment them with a template/filter. Use a dhandler when you want to create a set of &quot;virtual URLs&quot; that don't correspond to any actual components, or to provide default behavior for a directory.</p>
<p>dhandlers and autohandlers can even be used in the same directory. For example, you might have a mix of real URLs and virtual URLs to which you would like to apply a common template/filter.</p> <h2>PASSING PARAMETERS</h2>
<p>This section describes Mason's facilities for passing parameters to components (either from HTTP requests or component calls) and for accessing parameter values inside components.</p> <h3>In Component Calls</h3>
<p>Any Perl data type can be passed in a component call:</p>

<pre>    &lt;&amp; /sales/header, s =&gt; 'dog', l =&gt; [2, 3, 4], h =&gt; {a =&gt; 7, b =&gt; 8} &amp;&gt;
</pre>
<p>This command passes a scalar ($s), a list (@l), and a hash (%h). The list and hash must be passed as references, but they will be automatically dereferenced in the called component.</p> <h3>In HTTP requests</h3>
<p>Consider a CGI-style URL with a query string:</p>

<pre>    http://www.foo.com/mktg/prods.html?str=dog&amp;lst=2&amp;lst=3&amp;lst=4
</pre>
<p>or an HTTP request with some POST content. Mason automatically parses the GET/POST values and makes them available to the component as parameters.</p> <h3>Accessing Parameters</h3>
<p>Component parameters, whether they come from GET/POST or another component, can be accessed in two ways.</p>
<p>1. Declared named arguments: Components can define an &quot;&lt;%args&gt;&quot; section listing argument names, types, and default values. For example:</p>

<pre>    &lt;%args&gt;
    $a
    @b       # a comment
    %c
    # another comment
    $d =&gt; 5
    $e =&gt; $d*2
    @f =&gt; ('foo', 'baz')
    %g =&gt; (joe =&gt; 1, bob =&gt; 2)
    &lt;/%args&gt;
</pre>
<p>Here, <i>$a</i><i></i>, <i></i><i>@b</i><i></i>, and <i></i><i>%c</i><i></i> are required arguments; the component generates an error if the caller leaves them unspecified. <i></i><i>$d</i><i></i>, <i></i><i>$e</i><i></i>, <i></i><i>@f</i><i></i> and <i></i><i>%g</i><i></i> are optional arguments; they are assigned the specified default values if unspecified. All the arguments are available as lexically scoped (&quot;my&quot;) variables in the rest of the component.</p>
<p>Arguments are separated by one or more newlines. Comments may be used at the end of a line or on their own line.</p>
<p>Default expressions are evaluated in top-to-bottom order, and one expression may reference an earlier one (as $e references $d above).</p>
<p>Only valid Perl variable names may be used in &quot;&lt;%args&gt;&quot; sections. Parameters with non-valid variable names cannot be pre-declared and must be fetched manually out of the %ARGS hash (see below). One common example of undeclarable parameters are the &quot;button.x/button.y&quot; parameters sent for a form submit.</p>
<p>2. %ARGS hash: This variable, always available, contains all of the parameters passed to the component (whether or not they were declared). It is especially handy for dealing with large numbers of parameters, dynamically named parameters, or parameters with non-valid variable names. %ARGS can be used with or without an &quot;&lt;%args&gt;&quot; section, and its contents are unrelated to what you have declared in &quot;&lt;%args&gt;&quot;.</p>
<p>Here's how to pass all of a component's parameters to another component:</p>

<pre>    &lt;&amp; template, %ARGS &amp;&gt;
</pre> <h3>Parameter Passing Examples</h3>
<p>The following examples illustrate the different ways to pass and receive parameters.</p>
<p>1. Passing a scalar <i>id</i> with value 5.</p>

<pre>  In a URL: /my/URL?id=5
  In a component call: &lt;&amp; /my/comp, id =&gt; 5 &amp;&gt;
  In the called component, if there is a declared argument named...
    $id, then $id will equal 5
    @id, then @id will equal (5)
    %id, then an error occurs
  In addition, $ARGS{id} will equal 5.
</pre>
<p>2. Passing a list <i>colors</i> with values red, blue, and green.</p>

<pre>  In a URL: /my/URL?colors=red&amp;colors=blue&amp;colors=green
  In an component call: &lt;&amp; /my/comp, colors =&gt; ['red', 'blue', 'green'] &amp;&gt;
  In the called component, if there is a declared argument named...
    $colors, then $colors will equal ['red', 'blue', 'green']
    @colors, then @colors will equal ('red', 'blue', 'green')
    %colors, then an error occurs
  In addition, $ARGS{colors} will equal ['red', 'blue', 'green'].
</pre>
<p>3. Passing a hash <i>grades</i> with pairs Alice =&gt; 92 and Bob =&gt; 87.</p>

<pre>  In a URL: /my/URL?grades=Alice&amp;grades=92&amp;grades=Bob&amp;grades=87
  In an component call: &lt;&amp; /my/comp, grades =&gt; {Alice =&gt; 92, Bob =&gt; 87} &amp;&gt;
  In the called component, if there is a declared argument named...
    @grades, then @grades will equal ('Alice', 92, 'Bob', 87)
    %grades, then %grades will equal (Alice =&gt; 92, Bob =&gt; 87)
  In addition, $grade and $ARGS{grades} will equal
    ['Alice',92,'Bob',87] in the URL case, or {Alice =&gt; 92, Bob =&gt; 87}
    in the component call case.  (The discrepancy exists because, in a
    query string, there is no detectable difference between a list or
    hash.)
</pre> <h3>Using @_ instead</h3>
<p>If you don't like named parameters, you can pass a traditional list of ordered parameters:</p>

<pre>    &lt;&amp; /mktg/prods.html', 'dog', [2, 3, 4], {a =&gt; 7, b =&gt; 8} &amp;&gt;
</pre>
<p>and access them as usual through Perl's @_ array:</p>

<pre>    my ($scalar, $listref, $hashref) = @_;
</pre>
<p>In this case no &quot;&lt;%args&gt;&quot; section is necessary.</p>
<p>We generally recommend named parameters for the benefits of readability, syntax checking, and default value automation. However using @_ may be convenient for very small components, especially subcomponents created with &quot;&lt;%def&gt;&quot;.</p>
<p>Before Mason 1.21, @_ contained <i>copies</i> of the caller's arguments. In Mason 1.21 and beyond, this unnecessary copying was eliminated and @_ now contains <i>aliases</i> to the caller's arguments, just as with regular Perl subroutines. For example, if a component updates $_[0], the corresponding argument is updated (or an error occurs if it is not updateable).</p>
<p>Most users won't notice this change because &quot;&lt;%args&gt;&quot; variables and the %ARGS hash always contain copies of arguments.</p>
<p>See perlsub for more information on @_ aliasing.</p> <h2>INITIALIZATION AND CLEANUP</h2>
<p>The following sections contain blocks of Perl to execute at specific times.</p> <h3>&lt;%init&gt;</h3>
<p>This section contains initialization code that executes as soon as the component is called. For example: checking that a user is logged in; selecting rows from a database into a list; parsing the contents of a file into a data structure.</p>
<p>Technically an &quot;&lt;%init&gt;&quot; block is equivalent to a &quot;&lt;%perl&gt;&quot; block at the beginning of the component. However, there is an aesthetic advantage of placing this block at the end of the component rather than the beginning.</p>
<p>We've found that the most readable components (especially for non-programmers) contain HTML in one continuous block at the top, with simple substitutions for dynamic elements but no distracting blocks of Perl code. At the bottom an &quot;&lt;%init&gt;&quot; block sets up the substitution variables. This organization allows non-programmers to work with the HTML without getting distracted or discouraged by Perl code. For example:</p>

<pre>    &lt;html&gt;
    &lt;head&gt;&lt;title&gt;&lt;% $headline %&gt;&lt;/title&gt;&lt;/head&gt;
    &lt;body&gt;
    &lt;h2&gt;&lt;% $headline %&gt;&lt;/h2&gt;
    &lt;p&gt;By &lt;% $author %&gt;, &lt;% $date %&gt;&lt;/p&gt;
    &lt;% $body %&gt;
    &lt;/body&gt;
    &lt;/html&gt;
    &lt;%init&gt;
    # Fetch article from database
    my $dbh = DBI::connect ...;
    my $sth = $dbh-&gt;prepare(&quot;select * from articles where id = ?&quot;);
    $sth-&gt;execute($article_id);
    my ($headline, $date, $author, $body) = $sth-&gt;fetchrow_array;
    # Massage the fields
    $headline = uc($headline);
    my ($year, $month, $day) = split('-', $date);
    $date = &quot;$month/$day&quot;;
    &lt;/%init&gt;
    &lt;%args&gt;
    $article_id
    &lt;/%args&gt;
</pre> <h3>&lt;%cleanup&gt;</h3>
<p>This section contains cleanup code that executes just before the component exits. For example: closing a database connection or closing a file handle.</p>
<p>A &quot;&lt;%cleanup&gt;&quot; block is equivalent to a &quot;&lt;%perl&gt;&quot; block at the end of the component. This means it will NOT execute if the component explicitly returns, or if an abort or error occurs in that component or one of its children. Because of this limitation, and because Perl is usually so good about cleaning up at the end of a lexical scope (e.g. component), &quot;&lt;%cleanup&gt;&quot; sections are rarely needed.</p>
<p>If you need code that is guaranteed to run when the component or request exits, consider using a mod_perl cleanup handler, or creating a custom class with a DESTROY method.</p> <h3>&lt;%once&gt;</h3>
<p>This code executes once when the component is loaded. Variables declared in this section can be seen in all of a component's code and persist for the lifetime of the component.</p>
<p>This section is useful for declaring persistent component-scoped lexical variables (especially objects that are expensive to create), declaring subroutines (both named and anonymous), and initializing state.</p>
<p>This code does not run inside a request context. You cannot call components or access $m or $r from this section. Also, do not attempt to return() from a &quot;&lt;%once&gt;&quot; section; the current compiler cannot properly handle it.</p>
<p>Normally this code will execute individually from every HTTP child that uses the component. However, if the component is preloaded, this code will only execute once in the parent. Unless you have total control over what components will be preloaded, it is safest to avoid initializing variables that can't survive a <b>fork()</b>, e.g. DBI handles. Use code like this to initialize such variables in the &quot;&lt;%init&gt;&quot; section:</p>

<pre>    &lt;%once&gt;
    my $dbh;      # declare but don't assign
    ...
    &lt;/%once&gt;
    &lt;%init&gt;
    $dbh ||= DBI::connect ...
    ...
    &lt;/%init&gt;
</pre>
<p>In addition, using $m or $r in this section will not work in a preloaded component, because neither of those variable exist when a component is preloaded.</p> <h3>&lt;%shared&gt;</h3>
<p>As with &quot;&lt;%once&gt;&quot;, lexical (&quot;my&quot;) variables declared in this section can be seen in all the rest of a component's code: the main body, subcomponents, and methods. However, unlike &quot;&lt;%once&gt;&quot;, the code runs once per request (whenever the component is used) and its variables last only until the end of the request.</p>
<p>A &quot;&lt;%shared&gt;&quot; section is useful for initializing variables needed in, say, the main body and one more subcomponents or methods. See Object-Oriented Techniques for an example of usage.</p>
<p>It's important to realize that you do not have access to the %ARGS hash or variables created via an &quot;&lt;%args&gt;&quot; block inside a shared section. However, you can access arguments via $m-&gt;request_args.</p>
<p>Additionally, you cannot call a components' own methods or subcomponents from inside a &quot;&lt;%shared&gt;&quot;, though you can call other components.</p>
<p>Avoid using &quot;&lt;%shared&gt;&quot; for side-effect code that needs to run at a predictable time during page generation. You may assume only that &quot;&lt;%shared&gt;&quot; runs just before the first code that needs it and runs at most once per request.</p>
<p>In the current implementation, the scope sharing is done with closures, so variables will only be shared if they are visible at compile-time in the other parts of the component. In addition, you can't rely on the specific destruction time of the shared variables, because they may not be destroyed until the first time the &quot;&lt;%shared&gt;&quot; section executes in a future request. &quot;&lt;%init&gt;&quot; offers a more predictable execution and destruction time.</p>
<p>Currently any component with a &quot;&lt;%shared&gt;&quot; section incurs an extra performance penalty, because Mason must recreate its anonymous subroutines the first time each new request uses the component. The exact penalty varies between systems and for most applications will be unnoticeable. However, one should avoid using &quot;&lt;%shared&gt;&quot; when patently unnecessary, e.g. when an &quot;&lt;%init&gt;&quot; would work just as well.</p>
<p>Do not attempt to return() from a &quot;&lt;%shared&gt;&quot; section; the current compiler cannot properly handle it.</p> <h2>EMBEDDED COMPONENTS</h2> <h3>&lt;%def <i>name</i>&gt;</h3>
<p>Each instance of this section creates a <i>subcomponent</i> embedded inside the current component. Inside you may place anything that a regular component contains, with the exception of &quot;&lt;%def&gt;&quot;, &quot;&lt;%method&gt;&quot;, &quot;&lt;%once&gt;&quot;, and &quot;&lt;%shared&gt;&quot; tags.</p>
<p>The <i>name</i> consists of characters in the set &quot;[\w._-]&quot;. To call a subcomponent simply use its name in &lt;&amp; &amp;&gt; or &quot;$m-&gt;comp&quot;. A subcomponent can only be seen from the surrounding component.</p>
<p>If you define a subcomponent with the same name as a file-based component in the current directory, the subcomponent takes precedence. You would need to use an absolute path to call the file-based component. To avoid this situation and for general clarity, we recommend that you pick a unique way to name all of your subcomponents that is unlikely to interfere with file-based components. A commonly accepted practice is to start subcomponent names with &quot;.&quot;.</p>
<p>While inside a subcomponent, you may use absolute or relative paths to call file-based components and also call any of your &quot;sibling&quot; subcomponents.</p>
<p>The lexical scope of a subcomponent is separate from the main component. However a subcomponent can declare its own &quot;&lt;%args&gt;&quot; section and have relevant values passed in. You can also use a &quot;&lt;%shared&gt;&quot; section to declare variables visible from both scopes.</p>
<p>In the following example, we create a &quot;.link&quot; subcomponent to produce a standardized hyperlink:</p>

<pre>    &lt;%def .link&gt;
    &lt;a href=&quot;http://www.&lt;% $site %&gt;.com&quot;&gt;&lt;% $label %&gt;&lt;/a&gt;
    &lt;%args&gt;
    $site
    $label=&gt;ucfirst($site)
    &lt;/%args&gt;
    &lt;/%def&gt;
    Visit these sites:
    &lt;ul&gt;
     &lt;li&gt;&lt;&amp; .link, site=&gt;'yahoo' &amp;&gt;&lt;/li&gt;
     &lt;li&gt;&lt;&amp; .link, site=&gt;'cmp', label=&gt;'CMP Media' &amp;&gt;&lt;/li&gt;
     &lt;li&gt;&lt;&amp; .link, site=&gt;'excite' &amp;&gt;&lt;/li&gt;
    &lt;/ul&gt;
</pre> <h3>&lt;%method <i>name</i>&gt;</h3>
<p>Each instance of this section creates a <i>method</i> embedded inside the current component. Methods resemble subcomponents in terms of naming, contents, and scope. However, while subcomponents can only be seen from the parent component, methods are meant to be called from other components.</p>
<p>There are two ways to call a method. First, via a path of the form &quot;comp:method&quot;:</p>

<pre>    &lt;&amp; /foo/bar:method1 &amp;&gt;
    $m-&gt;comp('/foo/bar:method1');
</pre>
<p>Second, via the call_method component method:</p>

<pre>    my $comp = $m-&gt;fetch_comp('/foo/bar');
    ...
    $comp-&gt;call_method('method1');
</pre>
<p>Methods are commonly used in conjunction with autohandlers to make templates more flexible. See Object-Oriented Techniques for more information.</p>
<p>You cannot create a subcomponent and method with the same name. This is mostly to prevent obfuscation and accidental errors.</p> <h2>FLAGS AND ATTRIBUTES</h2>
<p>The &quot;&lt;%flags&gt;&quot; and &quot;&lt;%attr&gt;&quot; sections consist of key/value pairs, one per line, joined by '=&gt;'. In each pair, the key must be any valid Perl &quot;bareword identifier&quot; (made of letters, numbers, and the underscore character), and the value may be any scalar value, including references. An optional comment may follow each line.</p> <h3>&lt;%flags&gt;</h3>
<p>Use this section to set official Mason flags that affect the current component's behavior.</p>
<p>Currently there is only one flag, &quot;inherit&quot;, which specifies the component's <i>parent</i> in the form of a relative or absolute component path. A component inherits methods and attributes from its parent; see Object-Oriented Techniques for examples.</p>

<pre>    &lt;%flags&gt;
    inherit=&gt;'/site_handler'
    &lt;/%flags&gt;
</pre> <h3>&lt;%attr&gt;</h3>
<p>Use this section to assign static key/value attributes that can be queried from other components.</p>

<pre>    &lt;%attr&gt;
    color =&gt; 'blue'
    fonts =&gt; [qw(arial geneva helvetica)]
    &lt;/%attr&gt;
</pre>
<p>To query an attribute of a component, use the &quot;attr&quot; method:</p>

<pre>    my $color = $comp-&gt;attr('color')
</pre>
<p>where $comp is a component object.</p>
<p>Mason evaluates attribute values once when loading the component. This makes them faster but less flexible than methods.</p> <h2>FILTERING</h2>
<p>This section describes several ways to apply filtering functions over the results of the current component. By separating out and hiding a filter that, say, changes HTML in a complex way, we allow non-programmers to work in a cleaner HTML environment.</p> <h3>&lt;%filter&gt; section</h3>
<p>The &quot;&lt;%filter&gt;&quot; section allows you to arbitrarily filter the output of the current component. Upon entry to this code, $_ contains the component output, and you are expected to modify it in place. The code has access to component arguments and can invoke subroutines, call other components, etc.</p>
<p>This simple filter converts the component output to UPPERCASE:</p>

<pre>    &lt;%filter&gt;
    tr/a-z/A-Z/
    &lt;/%filter&gt;
</pre>
<p>The following navigation bar uses a filter to &quot;unlink&quot; and highlight the item corresponding to the current page:</p>

<pre>    &lt;a href=&quot;/&quot;&gt;Home&lt;/a&gt; | &lt;a href=&quot;/products/&quot;&gt;Products&lt;/a&gt; |
    &lt;a href=&quot;/bg.html&quot;&gt;Background&lt;/a&gt; | &lt;a href=&quot;/finance/&quot;&gt;Financials&lt;/a&gt; |
    &lt;a href=&quot;/support/&quot;&gt;Tech Support&lt;/a&gt; | &lt;a href=&quot;/contact.html&quot;&gt;Contact Us&lt;/a&gt;
    &lt;%filter&gt;
    my $uri = $r-&gt;uri;
    s{&lt;a href=&quot;$uri/?&quot;&gt;(.*?)&lt;/a&gt;} {&lt;b&gt;$1&lt;/b&gt;}i;
    &lt;/%filter&gt;
</pre>
<p>This allows a designer to code such a navigation bar intuitively without &quot;if&quot; statements surrounding each link! Note that the regular expression need not be very robust as long as you have control over what will appear in the body.</p>
<p>A filter block does not have access to variables declared in a component's &quot;&lt;%init&gt;&quot; section, though variables declared in the &quot;&lt;%args&gt;&quot;, &quot;&lt;%once&gt;&quot; or &quot;&lt;%shared&gt;&quot; blocks are usable in a filter.</p>
<p>It should be noted that a filter cannot rely on receiving all of a component's output at once, and so may be called multiple times with different chunks of output. This can happen if autoflush is on, or if a filter-containing component, or the components it calls, call the &quot;$m-&gt;flush_buffer()&quot; method.</p>
<p>You should never call Perl's return() function inside a filter section, or you will not see any output at all.</p>
<p>You can use Component Calls with Content if you want to filter specific parts of a component rather than the entire component.</p> <h2>COMMENT MARKERS</h2>
<p>There are several ways to place comments in components, i.e. arbitrary text that is ignored by the parser.</p> <h3>&lt;%doc&gt;</h3>
<p>Text in this section is treated as a comment and ignored. Most useful for a component's main documentation. One can easily write a program to sift through a set of components and pull out their &quot;&lt;%doc&gt;&quot; blocks to form a reference page.</p> <h3>&lt;% # comment... %&gt;</h3>
<p>A &quot;&lt;% %&gt;&quot; tag is considered a comment if all of its lines are either whitespace, or begin with a '#' optionally preceded by whitespace. For example,</p>

<pre>    &lt;% # This is a single-line comment %&gt;
    &lt;%
       # This is a
       # multi-line comment
    %&gt;
</pre> <h3>%# comment</h3>
<p>Because a line beginning with &quot;%&quot; is treated as Perl, &quot;%#&quot; automatically works as a comment. However we prefer the &quot;&lt;% # comment %&gt;&quot; form over &quot;%#&quot;, because it stands out a little more as a comment and because it is more flexible with regards to preceding whitespace.</p> <h3>% if (0) { }</h3>
<p>Anything between these two lines</p>

<pre>   % if (0) {
   ...
   % }
</pre>
<p>will be skipped by Mason, including component calls. While we don't recommend this for comments per se, it is a useful notation for &quot;commenting out&quot; code that you don't want to run.</p> <h3>HTML/XML/... comments</h3>
<p>HTML and other markup languages will have their own comment markers, for example &quot;&lt;!-- --&gt;&quot;. Note two important differences with these comments versus the above comments:</p>
<ul> <li>They will be sent to the client and appear in the source of the page.</li> <li>They do not block component calls and other code from running, so don't try to use them to comment out code!  <pre>   &lt;!-- Oops, the code below will still run
      &lt;&amp; /shared/expensive.mhtml &amp;&gt;
   --&gt;
    </pre> </li>
</ul> <h2>OTHER SYNTAX</h2> <h3>&lt;%text&gt;</h3>
<p>Text in this section is printed as-is with all Mason syntax ignored. This is useful, for example, when documenting Mason itself from a component:</p>

<pre>    &lt;%text&gt;
    % This is an example of a Perl line.
    &lt;% This is an example of an expression block. %&gt;
    &lt;/%text&gt;
</pre>
<p>This works for almost everything, but doesn't let you output &quot;&lt;/%text&gt;&quot; itself! When all else fails, use &quot;$m-&gt;print&quot;:</p>

<pre>    % $m-&gt;print('The tags are &lt;%text&gt; and &lt;/%text&gt;.');
</pre> <h3>Escaping expressions</h3>
<p>Mason has facilities for <i>escaping</i> the output from &quot;&lt;% %&gt;&quot; tags, on either a site-wide or a per-expression basis.</p>
<p>Any &quot;&lt;% %&gt;&quot; expression may be terminated by a '|' and one or more escape flags (plus arbitrary whitespace), separated by commas:</p>

<pre>    &lt;% $file_data |h %&gt;
</pre>
<p>The current valid flags are:</p>
<ul> <li>h <p>Escape HTML ('&lt;' =&gt; '&amp;lt;', etc.) using HTML::Entities::encode(). Before Perl 5.8.0 this module assumes that text is in the ISO-8859-1 character set; see the next section for how to override this escaping. After 5.8.0, the encoding assumes that text is in Unicode.</p> </li> <li>u <p>Escape a URL query string (':' =&gt; '%3A', etc.) - all but [a-zA-Z0-9_.-]</p> </li> <li>n <p>This is a special flag indicating that the default escape flags should <i>not</i> be used for this substitution.</p> </li>
</ul>
<p>The administrator may specify a set of default escape flags via the default_escape_flags parameter. For example, if the administrator sets default_escape_flags to &quot;['h']&quot;, then all &lt;% %&gt; expressions will automatically be HTML-escaped. In this case you would use the &quot;n&quot; flag to turn off HTML-escaping for a specific expression:</p>

<pre>    &lt;% $html_block |n %&gt;
</pre>
<p>Multiple escapes can be specified as a comma-separated list:</p>

<pre>    &lt;% $uri | u, n %&gt;
</pre>
<p>The old pre-defined escapes, 'h', 'u', and 'n', can be used <i>without</i> commas, so that this is legal:</p>

<pre>    &lt;% $uri | un %&gt;
</pre>
<p>However, this only works for these three escapes, and no others. If you are using user-defined escapes as well, you <i>must</i> use a comma:</p>

<pre>    &lt;% $uri | u, add_session %&gt;
</pre>
<p><i>User-defined Escapes</i></p>
<p>Besides the default escapes mentioned above, it is possible for the user to define their own escapes or to override the built-in 'h' and 'u' escapes.</p>
<p>This is done via the Interp object's escape_flags parameter or <b>set_escape()</b> method. Escape names may be any number of characters as long as it matches the regex &quot;/^[\w-]+$/&quot;. The one exception is that you cannot override the 'n' flag.</p>
<p>Each escape flag is associated with a subroutine reference. The subroutine should expect to receive a scalar reference, which should be manipulated in place. Any return value from this subroutine is ignored.</p>
<p>Escapes can be defined at any time but using an escape that is not defined will cause an error when executing that component.</p>
<p>A common use for this feature is to override the built-in HTML escaping, which will not work with non-ISO-8559-1 encodings. If you are using such an encoding and want to switch the 'h' flag to do escape just the minimal set of characters (&quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&amp;&quot;, &quot;&quot;&quot;), put this in your Apache configuration:</p>

<pre>   PerlSetVar  MasonEscapeFlags  &quot;h =&gt; \&amp;HTML::Mason::Escapes::basic_html_escape&quot;
</pre>
<p>Or, in a top-level autohandler:</p>

<pre>    $m-&gt;interp-&gt;set_escape( h =&gt; \&amp;HTML::Mason::Escapes::basic_html_escape );
</pre>
<p>Or you could write your own escape function for a particular encoding:</p>

<pre>    $ah-&gt;interp-&gt;set_escape( h =&gt; \&amp;my_html_escape );
</pre>
<p>And of course this can be used for all sorts of other things, like a naughty words filter for the easily offended:</p>

<pre>    $interp-&gt;set_escape( 'no-naughty' =&gt; \&amp;remove_naughty_words );
</pre>
<p><i>Manually applying escapes</i></p>
<p>You can manually apply one or more escapes to text using the Interp object's apply_escapes() method. e.g.</p>

<pre>    $m-&gt;interp-&gt;apply_escapes( 'some html content', 'h' );
</pre> <h3>Backslash at end of line</h3>
<p>A backslash (\) at the end of a line suppresses the newline. In HTML components, this is mostly useful for fixed width areas like &quot;&lt;pre&gt;&quot; tags, since browsers ignore white space for the most part. An example:</p>

<pre>    &lt;pre&gt;
    foo
    % if (1) {
    bar
    % }
    baz
    &lt;/pre&gt;
</pre>
<p>outputs</p>

<pre>    foo
    bar
    baz
</pre>
<p>because of the newlines on lines 2 and 4. (Lines 3 and 5 do not generate a newline because the entire line is taken by Perl.) To suppress the newlines:</p>

<pre>    &lt;pre&gt;
    foo\
    % if (1) {
    bar\
    % }
    baz
    &lt;/pre&gt;
</pre>
<p>which prints</p>

<pre>    foobarbaz
</pre> <h2>DATA CACHING</h2>
<p>Mason's data caching interface allows components to cache the results of computation for improved performance. Anything may be cached, from a block of HTML to a complex data structure.</p>
<p>Each component gets its own private, persistent data cache. Except under special circumstances, one component does not access another component's cache. Each cached value may be set to expire at a certain time.</p>
<p>Data caching is implemented on top of one of two external caching APIs: &quot;Cache::Cache&quot;, which is stable but has not changed in years, or &quot;CHI&quot;, which has picked up where &quot;Cache::Cache&quot; has left off and is actively maintained. You control which one Mason uses with the data_cache_api parameter. &quot;Cache::Cache&quot; is the default for backward compatibility reasons, but we recommend &quot;CHI&quot; for anyone doing serious caching. The APIs are very similar for Mason users, so that most of the information below applies to both; any differences are noted.</p> <h3>Basic Usage</h3>
<p>The &quot;$m-&gt;cache&quot; method returns a cache object representing the cache for this component. Here's the typical usage of &quot;$m-&gt;cache&quot;:</p>

<pre>    my $result = $m-&gt;cache-&gt;get('key');
    if (!defined($result)) {
        ... compute $result ...
        $m-&gt;cache-&gt;set('key', $result);
    }
</pre>
<p>&quot;$m-&gt;cache-&gt;get&quot; attempts to retrieve this component's cache value. If the value is available it is placed in $result. If the value is not available, $result is computed and stored in the cache by &quot;$m-&gt;cache-&gt;set&quot;.</p> <h3>Multiple Keys/Values</h3>
<p>A cache can store multiple key/value pairs. A value can be anything serializable by &quot;Storable&quot;, from a simple scalar to an arbitrary complex list or hash reference:</p>

<pre>    $m-&gt;cache-&gt;set(name =&gt; $string);
    $m-&gt;cache-&gt;set(friends =&gt; \@list);
    $m-&gt;cache-&gt;set(map =&gt; \%hash);
</pre>
<p>You can fetch all the keys in a cache with</p>

<pre>    my @idents = $m-&gt;cache-&gt;get_keys;
</pre>
<p>It should be noted that Mason reserves all keys beginning with &quot;__mason&quot; for its own use.</p> <h3>Expiration</h3>
<p>You can pass an optional third argument to &quot;$m-&gt;cache-&gt;set&quot; indicating when the item should expire:</p>

<pre>    $m-&gt;cache-&gt;set('name1', $string1, '5 min');  # Expire in 5 minutes
    $m-&gt;cache-&gt;set('name2', $string2, '3h');     # Expire in 3 hours
</pre>
<p>To change the expiration time for a piece of data, call &quot;set&quot; again with the new expiration. To expire an item immediately, use &quot;$m-&gt;cache-&gt;remove&quot;.</p>
<p>You can also specify an expiration condition when you fetch the item, using the <i>expire_if</i> option:</p>

<pre>    my $result = $m-&gt;cache-&gt;get('key',
        expire_if=&gt;sub { $_[0]-&gt;get_created_at &lt; (stat($file))[9] });
</pre>
<p><i>expire_if</i> takes an anonymous subroutine, which is called with the cache object as its only parameter. If the subroutine returns a true value, the item is expired. In the example above, we expire the item whenever a certain file changes.</p>
<p>Finally, you can expire a cache item from an external script; see Accessing a Cache Externally below.</p> <h3>Avoiding Concurrent Recomputation</h3>
<p>The code shown in &quot;Basic Usage&quot; above,</p>

<pre>   my $result = $m-&gt;cache-&gt;get('key');
   if (!defined($result)) {
       ... compute $result ...
       $m-&gt;cache-&gt;set('key', $result);
   }
</pre>
<p>can suffer from a kind of race condition for caches that are accessed frequently and take a long time to recompute.</p>
<p>Suppose that a particular cache value is accessed five times a second and takes three seconds to recompute. When the cache expires, the first process comes in, sees that it is expired, and starts to recompute the value. The second process comes in and does the same thing. This sequence continues until the first process finishes and stores the new value. On average, the value will be recomputed and written to the cache 15 times!</p>
<p>One solution is the <i>busy_lock</i> flag:</p>

<pre>   my $result = $m-&gt;cache-&gt;get('key', busy_lock=&gt;'30 sec');
</pre>
<p>In this case, when the value cannot be retrieved, get() sets the expiration time of the value 30 seconds in the future before returning &quot;undef&quot;. This tells the first process to compute the new value while causing subsequent processes to use the old value for 30 seconds.</p>
<p>Should the 30 seconds expire before the first process is done, a second process will start computing the new value while setting the expiration time yet another 30 seconds in the future, and so on.</p>
<p>The disadvantage of this solution is that multiple writes to the cache will be performed for each set().</p>
<p>Another solution, available only if you are using &quot;CHI&quot;, is &quot;expires_variance&quot; which will create a variable time window during which expiration may occur. See the &quot;CHI&quot; documentation for details.</p> <h3>Caching All Output</h3>
<p>Occasionally you will need to cache the complete output of a component. For this purpose, Mason offers the &quot;$m-&gt;cache_self&quot; method. This method causes Mason to check to see if this component has already been run and its output cached. If this is the case, this output is simply sent as output. Otherwise, the component run normally and its output and return value cached.</p>
<p>It is typically used right at the top of an &quot;&lt;%init&gt;&quot; section:</p>

<pre>    &lt;%init&gt;
    return if $m-&gt;cache_self(key =&gt; 'fookey', expires_in =&gt; '3 hours',
                             ... &lt;other cache options&gt; ...);
     ... &lt;rest of init&gt; ...
    &lt;/%init&gt;
</pre>
<p>A full list of parameters and examples are available in the cache_self section of the Request manual.</p> <h3>Cache Object</h3>
<p>&quot;$m-&gt;cache-&gt;get_object&quot; returns a &quot;Cache::Object&quot; or &quot;CHI::CacheObject&quot; associated with a particular key. You can use this to retrieve useful meta-data:</p>

<pre>    my $co = $m-&gt;cache-&gt;get_object('name1');
    $co-&gt;get_created_at();    # when was object stored in cache
    $co-&gt;get_expires_at();    # when does object expire
</pre> <h3>Choosing a Cache Subclass - with Cache::Cache</h3>
<p>The &quot;Cache::Cache&quot; API is implemented by a variety of backend subclasses. For example, &quot;FileCache&quot; implements the interface with a set of directories and files, &quot;MemoryCache&quot; implements the interface in process memory, and &quot;SharedMemoryCache&quot; implements the interface in shared memory.</p>
<p>By default &quot;$m-&gt;cache&quot; uses &quot;FileCache&quot;, but you can override this with the <i>cache_class</i> keyword. The value must be the name of a &quot;Cache::Cache&quot; subclass; the prefix &quot;Cache::&quot; need not be included. For example:</p>

<pre>    my $result = $m-&gt;cache(cache_class =&gt; 'MemoryCache')-&gt;get('key');
    $m-&gt;cache(cache_class =&gt; 'MemoryCache')-&gt;set(key =&gt; $result);
</pre>
<p>You can even specify different subclasses for different keys in the same component. Just make sure the correct value is passed to all calls to &quot;$m-&gt;cache&quot;; Mason does not remember which subclass you have used for a given component or key.</p>
<p>The administrator can set the default cache subclass used by all components with the data_cache_defaults parameter.</p> <h3>Choosing a Cache Subclass - with CHI</h3>
<p>The &quot;CHI&quot; API is implemented by a variety of drivers, for example &quot;CHI::Driver::File&quot;, &quot;CHI::Driver::FastMmap&quot;, and &quot;CHI::Driver::Memcached&quot;.</p>
<p>&quot;CHI::Driver::File&quot; is the default, but you can override this with the <i>driver</i> keyword. The value must be the name of a &quot;CHI::Driver&quot; subclass; the prefix &quot;CHI::Driver::&quot; need not be included. For example:</p>

<pre>    my $cache = $m-&gt;cache(driver =&gt; 'Memcached', servers =&gt; [ ... ]);
    my $result = $cache-&gt;get('key');
    $cache-&gt;set(key =&gt; $result);
</pre>
<p>You can even specify different subclasses for different keys in the same component. Just make sure the correct value is passed to all calls to &quot;$m-&gt;cache&quot;; Mason does not remember which subclass you have used for a given component or key.</p>
<p>The administrator can set the default cache subclass used by all components with the data_cache_defaults parameter.</p> <h3>Accessing a Cache Externally</h3>
<p>To access a component's cache from outside the component (e.g. in an external Perl script), you'll need have the following information:</p>
<ul> <li>the namespace associated with the component. For &quot;Cache::Cache&quot;, the function &quot;HTML::Mason::Utils::data_cache_namespace&quot;, given a component id (usually just the component path), returns the namespace. For &quot;CHI&quot;, the component id/path itself is the namespace.</li> <li>the cache_root, for file-based caches only. Defaults to the &quot;cache&quot; subdirectory under the Mason data directory.</li>
</ul>
<p>Given this information you can get a handle on the component's cache. For example, the following code removes a cache item for component <i>/foo/bar</i>, assuming the data directory is <i>/usr/local/www/mason</i> and you are using the default file backend:</p>

<pre>    use HTML::Mason::Utils qw(data_cache_namespace);
    # With Cache::Cache
    my $cache = new Cache::FileCache
        ( { namespace =&gt; data_cache_namespace(&quot;/foo/bar&quot;),
            cache_root =&gt; &quot;/usr/local/www/mason/cache&quot; } );
    # With CHI
    my $cache = CHI-&gt;new
        ( driver =&gt; 'File',
          namespace =&gt; &quot;/foo/bar&quot;,
          cache_root =&gt; &quot;/usr/local/www/mason/cache&quot; );
    # Remove one key
    $cache-&gt;remove('key1');
    # Remove all keys
    $cache-&gt;clear;
</pre> <h3>Mason 1.0x Cache API</h3>
<p>For users upgrading from 1.0x and earlier, any existing $m-&gt;cache code will be incompatible with the new API. However, if you wish to continue using the 1.0x cache API for a while, you (or your administrator) can set data_cache_api to '1.0'. All of the $m-&gt;cache options with the exception of &quot;tie_class&quot; should be supported.</p>
<p>The &quot;access_data_cache&quot; function is no longer available; this will need to be converted to use &quot;Cache::Cache&quot; directly, as described in the previous section.</p> <h2>WEB-SPECIFIC FEATURES</h2> <h3>Sending HTTP Headers</h3>
<p>Mason automatically sends HTTP headers via &quot;$r-&gt;send_http_header&quot; but it will not send headers if they've already been sent manually.</p>
<p>To determine the exact header behavior on your system, you need to know whether your server's default is to have autoflush on or off. Your administrator should have this information. If your administrator doesn't know then it is probably off, the default.</p>
<p>With autoflush off the header situation is extremely simple: Mason waits until the very end of the request to send headers. Any component can modify or augment the headers.</p>
<p>With autoflush on the header situation is more complex. Mason will send headers just before sending the first output. This means that if you want to affect the headers with autoflush on, you must do so before any component sends any output. Generally this takes place in an &quot;&lt;%init&gt;&quot; section.</p>
<p>For example, the following top-level component calls another component to see whether the user has a cookie; if not, it inserts a new cookie into the header.</p>

<pre>    &lt;%init&gt;
    my $cookie = $m-&gt;comp('/shared/get_user_cookie');
    if (!$cookie) {
        $cookie = new CGI::Cookie (...);
        $r-&gt;header_out('Set-cookie' =&gt; $cookie);
    }
    ...
    &lt;/%init&gt;
</pre>
<p>With autoflush off this code will always work. Turn autoflush on and this code will only work as long as <i>/shared/get_user_cookie</i> doesn't output anything (given its functional nature, it shouldn't).</p>
<p>The administrator can turn off automatic header sending via the auto_send_headers parameter. You can also turn it off on individual pages with</p>

<pre>    $m-&gt;auto_send_headers(0);
</pre> <h3>Returning HTTP Status</h3>
<p>The value returned from the top-most component becomes the status code of the request. If no value is explicitly returned, it defaults to OK (0).</p>
<p>Simply returning an error status (such as 404) from the top-most component has two problems in practice. First, the decision to return an error status often resides further down in the component stack. Second, you may have generated some content by the time this decision is made. (Both of these are more likely to be true when using autohandlers.)</p>
<p>Thus the safer way to generate an error status is</p>

<pre>   $m-&gt;clear_buffer;
   $m-&gt;abort($status);
</pre>
<p>&quot;$m-&gt;abort&quot; bypasses the component stack and ensures that $status is returned from the top-most component. It works by throwing an exception. If you wrapped this code (directly or indirectly) in an eval, you must take care to rethrow the exception, or the status will not make it out:</p>

<pre>   eval { $m-&gt;comp('...') };
   if (my $err = $@) {
      if ($m-&gt;aborted) {
          die $err;
      } else {
          # deal with non-abort exceptions
      }
   }
</pre>
<p><i>Filters and </i><i>$m</i><i>-&gt;abort</i></p>
<p>A filter section will still be called after a component aborts with &quot;$m-&gt;abort&quot;. You can always check &quot;$m-&gt;aborted&quot; in your &quot;&lt;%filter&gt;&quot; block if you don't want to run the filter after an abort.</p>

<pre>  &lt;%filter&gt;
  unless ( $m-&gt;aborted ) {
      $_ .= ' filter stuff';
  }
  &lt;/%filter&gt;
</pre> <h3>External Redirects</h3>
<p>Because it is so commonly needed, Mason 1.1x and on provides an external redirect method:</p>

<pre>    $m-&gt;redirect($url);    # Redirects with 302 status
</pre>
<p>This method uses the clear_buffer/abort technique mentioned above, so the same warnings apply regarding evals.</p>
<p>Also, if you generate any output <i>after</i> calling &quot;$m-&gt;redirect&quot;, then this output will be sent, and will break the redirect. For example:</p>

<pre>  % eval { $m-&gt;comp('redirect', ...) };
  % die $@ if $@;
</pre>
<p>The blank line between the two Perl lines is new output generated after the redirect. Either remove it or call &quot;$m-&gt;clear_buffer&quot; immediately before calling die().</p> <h3>Internal Redirects</h3>
<p>There are two ways to perform redirects that are invisible to the client.</p>
<p>First, you can use a Mason subrequest (see &quot;Subrequests&quot;). This only works if you are redirecting to another Mason page.</p>
<p>Second, you can use Apache's internal_redirect method, which works whether or not the new URL will be handled by Mason. Use it this way:</p>

<pre>    $r-&gt;internal_redirect($url);
    $m-&gt;auto_send_headers(0);
    $m-&gt;clear_buffer;
    $m-&gt;abort;
</pre>
<p>The last three lines prevent the original request from accidentally generating extra headers or content.</p> <h2>USING THE PERL DEBUGGER</h2>
<p>You can use the perl debugger in conjunction with a live mod_perl/Mason server with the help of Apache::DB, available from CPAN. Refer to the Apache::DB documentation for details.</p>
<p>The only tricky thing about debugging Mason pages is that components are implemented by anonymous subroutines, which are not easily breakpoint'able. To remedy this, Mason calls the dummy subroutine &quot;debug_hook&quot; at the beginning of each component. You can breakpoint this subroutine like so:</p>

<pre>    b HTML::Mason::Request::debug_hook
</pre>
<p>debug_hook is called with two parameters: the current Request object and the full component path. Thus you can breakpoint specific components using a conditional on $_[1]:</p>

<pre>    b HTML::Mason::Request::debug_hook $_[1] =~ /component name/
</pre>
<p>You can avoid all that typing by adding the following to your ~/.perldb file:</p>

<pre>    # Perl debugger aliases for Mason
    $DB::alias{mb} = 's/^mb\b/b HTML::Mason::Request::debug_hook/';
</pre>
<p>which reduces the previous examples to just:</p>

<pre>    mb
    mb $_[1] =~ /component name/
</pre>
<p>Mason normally inserts '#line' directives into compiled components so that line numbers are reported relative to the source file. Depending on your task, this can be a help or a hindrance when using the debugger. The administrator can turn off '#line' directives with the use_source_line_numbers parameter.</p> <h2>LOGGING</h2>
<p>Mason uses &quot;Log::Any&quot; to log various events, such as the start and end of each request and each component call. You can also log to &quot;Log::Any&quot; from a component with the &quot;$m-&gt;log&quot; method. e.g.</p>

<pre>    $m-&gt;log-&gt;error(&quot;Something bad happened!&quot;);
    $m-&gt;log-&gt;debugf(&quot;Arguments for '%s' were '%s'&quot;, $func, \%args)
        if $m-&gt;log-&gt;is_debug;
</pre>
<p>See &quot;Log::Any::Adapter&quot; for how to direct these logs to an output of your choice.</p> <h2>OBJECT-ORIENTED TECHNIQUES</h2>
<p>Earlier you learned how to assign a common template to an entire hierarchy of pages using <i>autohandlers</i>. The basic template looks like:</p>

<pre>    header HTML
    % $m-&gt;call_next;
    footer HTML
</pre>
<p>However, sometimes you'll want a more flexible template that adjusts to the requested page. You might want to allow each page or subsection to specify a title, background color, or logo image while leaving the rest of the template intact. You might want some pages or subsections to use a different template, or to ignore templates entirely.</p>
<p>These issues can be addressed with the object-oriented style primitives introduced in Mason 0.85.</p>
<p>Note: we use the term object-oriented loosely. Mason borrows concepts like inheritance, methods, and attributes from object methodology but implements them in a shallow way to solve a particular set of problems. Future redesigns may incorporate a deeper object architecture if the current prototype proves successful.</p> <h3>Determining inheritance</h3>
<p>Every component may have a single <i>parent</i>. The default parent is a component named &quot;autohandler&quot; in the closest parent directory. This rule applies to autohandlers too: an autohandler may not have itself as a parent but may have an autohandler further up the tree as its parent.</p>
<p>You can use the &quot;inherit&quot; flag to override a component's parent:</p>

<pre>    &lt;%flags&gt;
    inherit =&gt; '/foo/bar'
    &lt;/%flags&gt;
</pre>
<p>If you specify undef as the parent, then the component inherits from no one. This is how to suppress templates.</p>
<p>Currently there is no way to specify a parent dynamically at run-time, or to specify multiple parents.</p> <h3>Content wrapping</h3>
<p>At page execution time, Mason builds a chain of components from the called component, its parent, its parent's parent, and so on. Execution begins with the top-most component; calling &quot;$m-&gt;call_next&quot; passes control to the next component in the chain. This is the familiar autohandler &quot;wrapping&quot; behavior, generalized for any number of arbitrarily named templates.</p> <h3>Accessing methods and attributes</h3>
<p>A template can access methods and/or attributes of the requested page. First, use &quot;$m-&gt;request_comp&quot; to get a handle on the appropriate component:</p>

<pre>    my $self = $m-&gt;request_comp;
</pre>
<p>$self now refers to the component corresponding to the requested page (the component at the end of the chain).</p>
<p>To access a method for the page, use &quot;call_method&quot;:</p>

<pre>    $self-&gt;call_method('header');
</pre>
<p>This looks for a method named 'header' in the page component. If no such method exists, the chain of parents is searched upwards, until ultimately a &quot;method not found&quot; error occurs. Use 'method_exists' to avoid this error for questionable method calls:</p>

<pre>    if ($self-&gt;method_exists('header')) { ...
</pre>
<p>The component returned by the &quot;$m-&gt;request_comp&quot; method never changes during request execution. In contrast, the component returned by &quot;$m-&gt;base_comp&quot; may change several times during request execution.</p>
<p>When execution starts, the base component is the same as the requested component. Whenever a component call is executed, the base component may become the component that was called. The base component will change for all component calls <b>except</b> in the following cases:</p>
<ul> <li>A component is called via its component object rather than its path, for example:  <pre>  &lt;&amp; $m-&gt;fetch_comp('/some/comp'), foo =&gt; 1 &amp;&gt;
    </pre> </li> <li>A subcomponent (defined with &quot;&lt;%def&gt;&quot;) is called.</li> <li>A method is called via the use of &quot;SELF:&quot;, &quot;PARENT:&quot;, or &quot;REQUEST:&quot;. These are covered in more detail below.</li>
</ul>
<p>In all other cases, the base component is the called component or the called component's owner component if that called component is a method.</p>
<p>As hinted at above, Mason provides a shortcut syntax for method calls.</p>
<p>If a component call path starts with &quot;SELF:&quot;, then Mason will start looking for the method (the portion of the call after &quot;SELF:&quot;), in the base component.</p>

<pre>    &lt;&amp; SELF:header &amp;&gt;
    $m-&gt;comp('SELF:header')
</pre>
<p>If the call path starts with &quot;PARENT:&quot;, then Mason will start looking in the current component's parent for the named method.</p>

<pre>    &lt;&amp; PARENT:header &amp;&gt;
    $m-&gt;comp('PARENT:header')
</pre>
<p>In the context of a component path, PARENT is shorthand for &quot;$m-&gt;current_comp-&gt;parent&quot;.</p>
<p>If the call path begins with &quot;REQUEST:&quot;, then Mason looks for the method in the requested component. REQUEST is shorthand for &quot;$m-&gt;request_comp&quot;.</p>
<p>The rules for attributes are similar. To access an attribute for the page, use &quot;attr&quot;:</p>

<pre>    my $color = $self-&gt;attr('color')
</pre>
<p>This looks for an attribute named 'color' in the $self component. If no such attribute exists, the chain of parents is searched upwards, until ultimately an &quot;attribute not found&quot; error occurs. Use &quot;attr_exists&quot; or &quot;attr_if_exist&quot; to avoid this error for questionable attributes:</p>

<pre>    if ($self-&gt;attr_exists('color')) { ...
    my $color = $self-&gt;attr_if_exists('color'); # if it doesn't exist $color is undef
</pre> <h3>Sharing data</h3>
<p>A component's main body and its methods occupy separate lexical scopes. Variables declared, say, in the &quot;&lt;%init&gt;&quot; section of the main component cannot be seen from methods.</p>
<p>To share variables, declare them either in the &quot;&lt;%once&gt;&quot; or &quot;&lt;%shared&gt;&quot; section. Both sections have an all-inclusive scope. The &quot;&lt;%once&gt;&quot; section runs once when the component loads; its variables are persistent for the lifetime of the component. The &quot;&lt;%shared&gt;&quot; section runs once per request (when needed), just before any code in the component runs; its variables last only til the end of the request.</p>
<p>In the following example, various sections of code require information about the logged-in user. We use a &quot;&lt;%shared&gt;&quot; section to fetch these in a single request.</p>

<pre>    &lt;%attr&gt;
    title=&gt;sub { &quot;Account for $full_name&quot; }
    &lt;/%attr&gt;
    &lt;%method lefttoc&gt;
    &lt;i&gt;&lt;% $full_name %&gt;&lt;/i&gt;
    (&lt;a href=&quot;logout.html&quot;&gt;Log out&lt;/a&gt;)&lt;br /&gt;
    ...
    &lt;/%method&gt;
    Welcome, &lt;% $fname %&gt;. Here are your options:
    &lt;%shared&gt;
    my $dbh = DBI::connect ...;
    my $user = $r-&gt;connection-&gt;user;
    my $sth = $dbh-&gt;prepare(&quot;select lname,fname, from users where user_id = ?&quot;);
    $sth-&gt;execute($user);
    my ($lname, $fname) = $sth-&gt;fetchrow_array;
    my $full_name = &quot;$first $last&quot;;
    &lt;/%shared&gt;
</pre>
<p>&quot;&lt;%shared&gt;&quot; presents a good alternative to &quot;&lt;%init&gt;&quot; when data is needed across multiple scopes. Outside these situations, &quot;&lt;%init&gt;&quot; is preferred for its slightly greater speed and predictable execution model.</p> <h3>Example</h3>
<p>Let's say we have three components:</p>

<pre>    /autohandler
    /products/autohandler
    /products/index.html
</pre>
<p>and that a request comes in for /products/index.html.</p>
<p><i>/autohandler</i> contains a general template for the site, referring to a number of standard methods and attributes for each page:</p>

<pre>    &lt;head&gt;
    &lt;title&gt;&lt;&amp; SELF:title &amp;&gt;&lt;/title&gt;
    &lt;/head&gt;
    &lt;body style=&quot;&lt;% $self-&gt;attr('body_style') %&gt;&quot;&gt;
    &lt;&amp; SELF:header &amp;&gt;
    &lt;div id=&quot;main&quot;&gt;
    % $m-&gt;call_next;
    &lt;/div&gt;
    &lt;&amp; SELF:footer &amp;&gt;
    &lt;/body&gt;
    &lt;%init&gt;
    my $self = $m-&gt;base_comp;
    ...
    &lt;/%init&gt;
    &lt;%attr&gt;
    body_style =&gt; 'standard'
    &lt;/%attr&gt;
    &lt;%method title&gt;
    McGuffey Inc.
    &lt;/%method&gt;
    &lt;%method header&gt;
    &lt;h2&gt;&lt;&amp; SELF:title &amp;&gt;&lt;/h2&gt;
    &lt;/%method&gt;
    &lt;%method footer&gt;
    &lt;/%method&gt;
</pre>
<p>Notice how we provide defaults for each method and attribute, even if blank.</p>
<p><i>/products/autohandler</i> overrides some attributes and methods for the <i>/products</i> section of the site.</p>

<pre>    &lt;%attr&gt;
    body_style =&gt; 'plain'
    &lt;/%attr&gt;
    &lt;%method title&gt;
    McGuffey Inc.: Products
    &lt;/%method&gt;
    % $m-&gt;call_next;
</pre>
<p>Note that this component, though it only defines attributes and methods, must call &quot;$m-&gt;call_next&quot; if it wants the rest of the chain to run.</p>
<p><i>/products/index.html</i> might override a few attributes, but mainly provides a primary section for the body.</p> <h2>COMMON TRAPS</h2>
<dl> 
<dt>Do not call $r-&gt;content or &quot;new CGI&quot;</dt> 
<dd>Mason calls &quot;$r-&gt;content&quot; itself to read request input, emptying the input buffer and leaving a trap for the unwary: subsequent calls to &quot;$r-&gt;content&quot; hang the server. This is a mod_perl &quot;feature&quot; that may be fixed in an upcoming release. <p>For the same reason you should not create a CGI object like</p>  <pre>  my $query = new CGI;
    </pre> <p>when handling a POST; the CGI module will try to reread request input and hang. Instead, create an empty object:</p>  <pre>  my $query = new CGI (&quot;&quot;);
    </pre> <p>such an object can still be used for all of CGI's useful HTML output functions. Or, if you really want to use CGI's input functions, initialize the object from %ARGS:</p>  <pre>  my $query = new CGI (\%ARGS);
    </pre> </dd>
</dl> <h2>MASON AND SOURCE FILTERS</h2>
<p>Modules which work as source filters, such as &quot;Switch.pm&quot;, will only work when you are using object files. This is because of how source filters are implemented, and cannot be changed by the Mason authors.</p>
