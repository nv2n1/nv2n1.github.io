---
title: "Template::Manual::Intro(3)"
name: "template-manual-intro"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-manual-intro/"
description: "Template::Manual::Intro – Introduction to the Template Toolkit"
---

<p>Template::Manual::Intro – Introduction to the Template Toolkit</p> <h2>Introduction</h2>
<p>The Template Toolkit is a collection of Perl modules which implement a fast, flexible, powerful and extensible template processing system. It is most often used for generating dynamic web content, although it can be used equally well for processing any kind of text documents.</p>
<p>At the simplest level it provides an easy way to process template files, filling in embedded variable references with their equivalent values. Here's an example of a template.</p>

<pre>    Dear [% name %],
    It has come to our attention that your account is in
    arrears to the sum of [% debt %].
    Please settle your account before [% deadline %] or we
    will be forced to revoke your Licence to Thrill.
    The Management.
</pre>
<p>By default, template directives are embedded within the character sequences &quot;[%&quot; ... &quot;%]&quot; but you can change these and various other options to configure how the Template Toolkit looks, feels and works. You can set the &quot;INTERPOLATE&quot; option, for example, if you prefer to embed your variables in Perl style:</p>

<pre>    Dear $name,
    It has come to our attention that your account is in
    arrears to the sum of $debt.
    ...etc...
</pre> <h2>The Template Perl Module</h2>
<p>The Template Perl module is the front end to the Template Toolkit for Perl programmers, providing access to the full range of functionality through a single module with a simple interface. It loads the other modules as required and instantiates a default set of objects to handle subsequent template processing requests. Configuration parameters may be passed to the Template constructor method, <b>new()</b>, which are then used to configure the generate object.</p>

<pre>    use Template;
    my $tt = Template-&gt;new({
        INCLUDE_PATH =&gt; '/usr/local/templates',
        INTERPOLATE  =&gt; 1,
    }) || die &quot;$Template::ERROR\n&quot;;
</pre>
<p>The Template object implements a <b>process()</b> method for processing template files or text. The name of the input template (or various other sources) is passed as the first argument, followed by a reference to a hash array of variable definitions for substitution in the template.</p>

<pre>    my $vars = {
        name     =&gt; 'Count Edward van Halen',
        debt     =&gt; '3 riffs and a solo',
        deadline =&gt; 'the next chorus',
    };
    $tt-&gt;process('letters/overdrawn', $vars)
        || die $tt-&gt;error(), &quot;\n&quot;;
</pre>
<p>The <b>process()</b> method returns a true value (1) on success and prints the template output to &quot;STDOUT&quot;, by default. On error, the <b>process()</b> method returns a false value (&quot;undef&quot;). The <b>error()</b> method can then be called to retrieve details of the error.</p> <h2>Component Based Content Construction</h2>
<p>A number of special directives are provided, such as &quot;INSERT&quot;, &quot;INCLUDE&quot; and &quot;PROCESS&quot;, which allow content to be built up from smaller template components. This permits a modular approach to building a web site or other content repository, promoting reusability, cross-site consistency, ease of construction and subsequent maintenance. Common elements such as headers, footers, menu bars, tables, and so on, can be created as separate template files which can then be processed into other documents as required. All defined variables are inherited by these templates along with any additional &quot;local&quot; values specified.</p>

<pre>    [% PROCESS header
         title = &quot;The Cat Sat on the Mat&quot;
    %]
    [% PROCESS menu %]
    The location of the missing feline has now been established.
    Thank you for your assistance.
    [% INSERT legal/disclaimer %]
    [% PROCESS footer %]
</pre>
<p>You can also define a template as a BLOCK within the same file and PROCESS it just like any other template file. This can be invaluable for building up repetitive elements such as tables, menus, etc.</p>

<pre>    [% BLOCK tabrow %]
       &lt;tr&gt;&lt;td&gt;[% name %]&lt;/td&gt;&lt;td&gt;[% email %]&lt;/td&gt;&lt;/tr&gt;
    [% END %]
    &lt;table&gt;
    [% PROCESS tabrow name=&quot;tom&quot;   email=&quot;tom@here.org&quot;    %]
    [% PROCESS tabrow name=&quot;dick&quot;  email=&quot;disk@there.org&quot;  %]
    [% PROCESS tabrow name=&quot;larry&quot; email=&quot;larry@where.org&quot; %]
    &lt;/table&gt;
</pre> <h2>Data and Code Binding</h2>
<p>One of the key features that sets the Template Toolkit apart from other template processors is the ability to bind template variables to any kind of Perl data: scalars, lists, hash arrays, sub-routines and objects.</p>

<pre>    my $vars = {
        root   =&gt; 'http://here.com/there',
        menu   =&gt; [ 'modules', 'authors', 'scripts' ],
        client =&gt; {
            name =&gt; 'Doctor Joseph von Satriani',
            id   =&gt; 'JVSAT',
        },
        checkout =&gt; sub { my $total = shift; ...; return $something },
        shopcart =&gt; My::Cool::Shopping::Cart-&gt;new(),
    };
</pre>
<p>The Template Toolkit will automatically Do The Right Thing to access the data in an appropriate manner to return some value which can then be output. The dot operator '&quot;.&quot;' is used to access into lists and hashes or to call object methods. The &quot;FOREACH&quot; directive is provided for iterating through lists, and various logical tests are available using directives such as &quot;IF&quot;, &quot;UNLESS&quot;, &quot;ELSIF&quot;, &quot;ELSE&quot;, &quot;SWITCH&quot;, &quot;CASE&quot;, etc.</p>

<pre>    [% FOREACH section = menu %]
       &lt;a href=&quot;[% root %]/[% section %]/index.html&quot;&gt;[% section %]&lt;/a&gt;
    [% END %]
    &lt;b&gt;Client&lt;/b&gt;: [% client.name %] (id: [% client.id %])
    [% IF shopcart.nitems %]
       Your shopping cart contains the following items:
       &lt;ul&gt;
       [% FOREACH item = shopcart.contents %]
         &lt;li&gt;[% item.name %] : [% item.qty %] @ [% item.price %]
       [% END %]
       &lt;/ul&gt;
       [% checkout(shopcart.total) %]
    [% ELSE %]
       No items currently in shopping cart.
    [% END %]
</pre> <h2>Advanced Features: Filters, Macros, Exceptions, Plugins</h2>
<p>The Template Toolkit also provides a number of additional directives for advanced processing and programmatical functionality. It supports output filters (FILTER), allows custom macros to be defined (MACRO), has a fully-featured exception handling system (TRY, THROW, CATCH, FINAL) and supports a plugin architecture (USE) which allows special plugin modules and even regular Perl modules to be loaded and used with the minimum of fuss. The Template Toolkit is &quot;just&quot; a template processor but you can trivially extend it to incorporate the functionality of any Perl module you can get your hands on. Thus, it is also a scalable and extensible template framework, ideally suited for managing the presentation layer for application servers, content management systems and other web applications.</p> <h2>Separating Presentation and Application Logic</h2>
<p>Rather than embedding Perl code or some other scripting language directly into template documents, it encourages you to keep functional components (i.e. Perl code) separate from presentation components (e.g. HTML templates). The template variables provide the interface between the two layers, allowing data to be generated in code and then passed to a template component for displaying (pipeline model) or for sub-routine or object references to be bound to variables which can then be called from the template as and when required (callback model).</p>
<p>The directives that the Template Toolkit provide implement their own mini programming language, but they're not really designed for serious, general purpose programming. Perl is a far more appropriate language for that. If you embed application logic (e.g. Perl or other scripting language fragments) in HTML templates then you risk losing the clear separation of concerns between functionality and presentation. It becomes harder to maintain the two elements in isolation and more difficult, if not impossible, to reuse code or presentation elements by themselves. It is far better to write your application code in separate Perl modules, libraries or scripts and then use templates to control how the resulting data is presented as output. Thus you should think of the Template Toolkit language as a set of layout directives for displaying data, not calculating it.</p>
<p>Having said that, the Template Toolkit doesn't force you into one approach or the other. It attempts to be pragmatic rather than dogmatic in allowing you to do whatever best gets the job done. Thus, if you enable the EVAL_PERL option then you can happily embed real Perl code in your templates within PERL ... END directives.</p> <h2>Performance</h2>
<p>The Template Toolkit uses a fast YACC-like parser which compiles templates into Perl code for maximum runtime efficiency. It also has an advanced caching mechanism which manages in-memory and on-disk (i.e. persistent) versions of compiled templates. The modules that comprise the toolkit are highly configurable and the architecture around which they're built is designed to be extensible. The Template Toolkit provides a powerful framework around which content creation and delivery systems can be built while also providing a simple interface through the Template front-end module for general use.</p>
