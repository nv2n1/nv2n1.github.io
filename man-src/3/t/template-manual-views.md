---
title: "Template::Manual::Views(3)"
name: "template-manual-views"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-manual-views/"
description: "Template::Manual::Views – Template Toolkit views (experimental)"
---

<p>Template::Manual::Views – Template Toolkit views (experimental)</p> <h2>Overview</h2>
<p>A view is effectively a collection of templates and/or variable definitions which can be passed around as a self-contained unit. This then represents a particular interface or presentation style for other objects or items of data.</p>
<p>You can use views to implement custom &quot;skins&quot; for an application or content set. You can use them to help simplify the presentation of common objects or data types. You can even use then to automate the presentation of complex data structures such as that generated in an &quot;XML::DOM&quot; tree or similar. You let an iterator do the walking, and the view does the talking (or in this case, the presenting). Voila - you have view independent, structure shy traversal using templates.</p>
<p>In general, views can be used in a number of different ways to achieve several different things. They elegantly solve some problems which were otherwise difficult or complicated, and make easy some things that were previously hard.</p>
<p>At the moment, they're still very experimental. The directive syntax and underlying API are likely to change quite considerably over the next version or two. Please be very wary about building your multi-million dollar e-commerce solutions based around this feature.</p> <h2>Views as Template Collectors/Providers</h2>
<p>The &quot;VIEW&quot; directive starts a view definition and includes a name by which the view can be referenced. The view definition continues up to the matching &quot;END&quot; directive.</p>

<pre>    [% VIEW myview %]
       ...
    [% END %]
</pre>
<p>The first role of a view is to act as a collector and provider of templates. The include() method can be called on a view to effectively do the same thing as the &quot;INCLUDE&quot; directive. The template name is passed as the first argument, followed by any local variable definitions for the template.</p>

<pre>    [% myview.include('header', title='The Title') %]
    # equivalent to
    [% INCLUDE header  title='The Title' %]
</pre>
<p>Views accept a number of configuration options which can be used to control different aspects of their behaviour. The '&quot;prefix&quot;' and '&quot;suffix&quot;' options can be specified to add a fixed prefix and/or suffix to the name of each template.</p>

<pre>    [% VIEW myview
         prefix = 'my/'
         suffix = '.tt2' ;
       END
    %]
</pre>
<p>Now the call</p>

<pre>    [% myview.include('header', title='The Title') %]
</pre>
<p>is equivalent to</p>

<pre>    [% INCLUDE my/header.tt2  title='The Title' %]
</pre>
<p>Views provide an &quot;AUTOLOAD&quot; method which maps method names to the include() method. Thus, the following are all equivalent:</p>

<pre>    [% myview.include('header', title='Hello World') %]
    [% myview.include_header(title='Hello World') %]
    [% myview.header(title='Hello World') %]
</pre> <h2>Local BLOCK Definitions</h2>
<p>A &quot;VIEW&quot; definition can include &quot;BLOCK&quot; definitions which remain local to the view. A request for a particular template will return a &quot;BLOCK&quot;, if defined, in preference to any other template of the same name.</p>

<pre>    [% BLOCK foo %]
       public foo block
    [% END %]
    [% VIEW plain %]
       [% BLOCK foo %]
       plain foo block
       [% END %]
    [% END %]
    [% VIEW fancy %]
       [% BLOCK foo %]
       fancy foo block
       [% END %]
    [% END %]
    [% INCLUDE foo %]       # public foo block
    [% plain.foo %]         # plain foo block
    [% fancy.foo %]         # fancy foo block
</pre>
<p>In addition to &quot;BLOCK&quot; definitions, a &quot;VIEW&quot; can contain any other template directives. The entire &quot;VIEW&quot; definition block is processed to initialise the view but no output is generated (this may change RSN - and get stored as '&quot;output&quot;' item, subsequently accessible as &quot;[% view.output %]&quot;). However, directives that have side-effects, such as those that update a variable, will have noticeable consequences.</p> <h2>Preserving Variable State within Views</h2>
<p>Views can also be used to save the values of any existing variables, or to create new ones at the point at which the view is defined. Unlike simple template metadata (&quot;META&quot;) which can only contain static string values, the view initialisation block can contain any template directives and generate any kind of dynamic output and/or data items.</p>

<pre>    [% VIEW my_web_site %]
       [% view.title   = title or 'My Cool Web Site' %]
       [% view.author  = &quot;$abw.name, $abw.email&quot; %]
       [% view.sidebar = INCLUDE my/sidebar.tt2 %]
    [% END %]
</pre>
<p>Note that additional data items can be specified as arguments to the &quot;VIEW&quot; directive. Anything that doesn't look like a configuration parameter is assumed to be a data item. This can be a little hazardous, of course, because you never know when a new configuration item might get added which interferes with your data.</p>

<pre>    [% VIEW my_web_site
            # config options
            prefix = 'my/'
            # misc data
            title   = title or 'My Cool Web Site'
            author  = &quot;$abw.name, $abw.email&quot;
            sidebar = INCLUDE my/sidebar.tt2
    %]
       ...
    [% END %]
</pre>
<p>Outside of the view definition you can access the view variables as, for example:</p>

<pre>    [% my_web_site.title %]
</pre>
<p>One important feature is the equivalence of simple variables and templates. You can implement the view item '&quot;title&quot;' as a simple variable, a template defined in an external file, possibly with a prefix/suffix automatically appended, or as a local &quot;BLOCK&quot; definition within the &quot;[% VIEW %] ... [% END %]&quot; definition. If you use the syntax above then the view will Do The Right Thing to return the appropriate output.</p>
<p>At the &quot;END&quot; of the &quot;VIEW&quot; definition the view is &quot;sealed&quot; to prevent you from accidentally updating any variable values. If you attempt to change the value of a variable after the &quot;END&quot; of the &quot;VIEW&quot; definition block then a &quot;view&quot; error will be thrown.</p>

<pre>    [% TRY;
         my_web_site.title = 'New Title';
       CATCH;
         error;
       END
    %]
</pre>
<p>The error above will be reported as:</p>

<pre>    view error - cannot update item in sealed view: title
</pre>
<p>The same is true if you pass a parameter to a view variable. This is interpreted as an attempt to update the variable and will raise the same warning.</p>

<pre>    [% my_web_site.title('New Title') %]    # view error!
</pre>
<p>You can set the &quot;silent&quot; parameter to have the view ignore these parameters and simply return the variable value.</p>

<pre>    [% VIEW my_web_site
            silent = 1
            title  = title or 'My Cool Web Site'
            # ... ;
       END
    %]
    [% my_web_site.title('Blah Blah') %]   # My Cool Web Site
</pre>
<p>Alternately, you can specify that a view is unsealed allowing existing variables to be updated and new variables defined.</p>

<pre>    [% VIEW my_web_site
            sealed = 0
            title  = title or 'My Cool Web Site'
            # ... ;
       END
    %]
    [% my_web_site.title('Blah Blah') %]   # Blah Blah
    [% my_web_site.title %]                # Blah Blah
</pre> <h3>Inheritance, Delegation and Reuse</h3>
<p>Views can be inherited from previously defined views by use of the &quot;base&quot; parameter. This example shows how a base class view is defined which applies a &quot;view/default/&quot; prefix to all template names.</p>

<pre>    [% VIEW my.view.default
            prefix = 'view/default/';
       END
    %]
</pre>
<p>Thus the directive:</p>

<pre>    [% my.view.default.header(title='Hello World') %]
</pre>
<p>is now equivalent to:</p>

<pre>    [% INCLUDE view/default/header title='Hello World' %]
</pre>
<p>A second view can be defined which specifies the default view as a base.</p>

<pre>    [% VIEW my.view.fancy
            base   = my.view.default
            prefix = 'view/fancy/';
       END
    %]
</pre>
<p>Now the directive:</p>

<pre>    [% my.view.fancy.header(title='Hello World') %]
</pre>
<p>will resolve to:</p>

<pre>    [% INCLUDE view/fancy/header title='Hello World' %]
</pre>
<p>or if that doesn't exist, it will be handled by the base view as:</p>

<pre>    [% INCLUDE view/default/header title='Hello World' %]
</pre>
<p>When a parent view is specified via the &quot;base&quot; parameter, the delegation of a view to its parent for fetching templates and accessing user defined variables is automatic. You can also implement your own inheritance, delegation or other reuse patterns by explicitly delegating to other views.</p>

<pre>    [% BLOCK foo %]
       public foo block
    [% END %]
    [% VIEW plain %]
       [% BLOCK foo %]
       &lt;plain&gt;[% PROCESS foo %]&lt;/plain&gt;
       [% END %]
    [% END %]
    [% VIEW fancy %]
       [% BLOCK foo %]
       [% plain.foo | replace('plain', 'fancy') %]
       [% END %]
    [% END %]
    [% plain.foo %]     # &lt;plain&gt;public foo block&lt;/plain&gt;
    [% fancy.foo %]     # &lt;fancy&gt;public foo block&lt;/fancy&gt;
</pre>
<p>Note that the regular &quot;INCLUDE/PROCESS/WRAPPER&quot; directives work entirely independently of views and will always get the original, unaltered template name rather than any local per-view definition.</p> <h3>Self-Reference</h3>
<p>A reference to the view object under definition is available with the &quot;VIEW ... END&quot; block by its specified name and also by the special name '&quot;view&quot;' (similar to the &quot;my $self = shift;&quot; in a Perl method or the '&quot;this&quot;' pointer in C++, etc). The view is initially unsealed allowing any data items to be defined and updated within the &quot;VIEW ... END&quot; block. The view is automatically sealed at the end of the definition block, preventing any view data from being subsequently changed.</p>
<p>(NOTE: sealing should be optional. As well as sealing a view to prevent updates (&quot;SEALED&quot;), it should be possible to set an option in the view to allow external contexts to update existing variables (&quot;UPDATE&quot;) or even create totally new view variables (&quot;CREATE&quot;)).</p>

<pre>    [% VIEW fancy %]
       [% fancy.title  = 'My Fancy Title' %]
       [% fancy.author = 'Frank Open' %]
       [% fancy.col    = { bg =&gt; '#ffffff', bar =&gt; '#a0a0ff' } %]
    [% END %]
</pre>
<p>or</p>

<pre>    [% VIEW fancy %]
       [% view.title  = 'My Fancy Title' %]
       [% view.author = 'Frank Open' %]
       [% view.col    = { bg =&gt; '#ffffff', bar =&gt; '#a0a0ff' } %]
    [% END %]
</pre>
<p>It makes no real difference in this case if you refer to the view by its name, '&quot;fancy&quot;', or by the general name, '&quot;view&quot;'. Outside of the view block, however, you should always use the given name, '&quot;fancy&quot;':</p>

<pre>    [% fancy.title  %]
    [% fancy.author %]
    [% fancy.col.bg %]
</pre>
<p>The choice of given name or '&quot;view&quot;' is much more important when it comes to &quot;BLOCK&quot; definitions within a &quot;VIEW&quot;. It is generally recommended that you use '&quot;view&quot;' inside a &quot;VIEW&quot; definition because this is guaranteed to be correctly defined at any point in the future when the block gets called. The original name of the view might have long since been changed or reused but the self-reference via '&quot;view&quot;' should always be intact and valid.</p>
<p>Take the following VIEW as an example:</p>

<pre>    [% VIEW foo %]
       [% view.title = 'Hello World' %]
       [% BLOCK header %]
       Title: [% view.title %]
       [% END %]
    [% END %]
</pre>
<p>Even if we rename the view, or create a new &quot;foo&quot; variable, the header block still correctly accesses the &quot;title&quot; attribute of the view to which it belongs. Whenever a view &quot;BLOCK&quot; is processed, the &quot;view&quot; variable is always updated to contain the correct reference to the view object to which it belongs.</p>

<pre>    [% bar = foo %]
    [% foo = { title =&gt; &quot;New Foo&quot; } %]  # no problem
    [% bar.header %]                    # =&gt; Title: Hello World
</pre> <h3>Saving References to External Views</h3>
<p>When it comes to view inheritance, it's always a good idea to take a local copy of a parent or delegate view and store it as an attribute within the view for later use. This ensures that the correct view reference is always available, even if the external name of a view has been changed.</p>

<pre>    [% VIEW plain %]
       ...
    [% END %]
    [% VIEW fancy %]
       [% view.plain = plain %]
       [% BLOCK foo %]
       [% view.plain.foo | replace('plain', 'fancy') %]
       [% END %]
    [% END %]
    [% plain.foo %]         # =&gt; &lt;plain&gt;public foo block&lt;/plain&gt;
    [% plain = 'blah' %]    # no problem
    [% fancy.foo %]         # =&gt; &lt;fancy&gt;public foo block&lt;/fancy&gt;
</pre> <h3>Views as Data Presenters</h3>
<p>Another key role of a view is to act as a dispatcher to automatically apply the correct template to present a particular object or data item. This is handled via the print() method.</p>
<p>Here's an example:</p>

<pre>    [% VIEW foo %]
       [% BLOCK text %]
          Some text: [% item %]
       [% END %]
       [% BLOCK hash %]
          a hash:
          [% FOREACH key = item.keys.sort -%]
             [% key %] =&gt; [% item.$key %]
          [% END -%]
       [% END %]
       [% BLOCK list %]
          a list: [% item.sort.join(', ') %]
       [% END %]
    [% END %]
</pre>
<p>We can now use the view to print text, hashes or lists. The print() method includes the right template depending on the typing of the argument (or arguments) passed.</p>

<pre>    [% some_text = 'I read the news today, oh boy.' %]
    [% a_hash    = { house =&gt; 'Lords', hall =&gt; 'Albert' } %]
    [% a_list    = [ 'sure', 'Nobody', 'really' ] %]
    [% view.print(some_text) %]
                        # Some text: I read the news today, oh boy.
    [% view.print(a_hash) %]
                        # a hash:
                             hall =&gt; Albert
                             house =&gt; Lords
    [% view.print(a_list) %]
                        # a list: Nobody, really, sure
</pre>
<p>You can also provide templates to print objects of any other class. The class name is mapped to a template name with all non-word character sequences such as '&quot;::&quot;' converted to a single '&quot;_&quot;'.</p>

<pre>    [% VIEW foo %]
       [% BLOCK Foo_Bar %]
          a Foo::Bar object:
              thingies: [% view.print(item.thingies) %]
               doodahs: [% view.print(item.doodahs)  %]
       [% END %]
    [% END %]
    [% USE fubar = Foo::Bar(...) %]
    [% foo.print(fubar) %]
</pre>
<p>Note how we use the view object to display various items within the objects ('&quot;thingies&quot;' and '&quot;doodahs&quot;'). We don't need to worry what kind of data these represent (text, list, hash, etc) because we can let the view worry about it, automatically mapping the data type to the correct template.</p>
<p>Views may define their own type =&gt; template map.</p>

<pre>    [% VIEW foo
         map = { TEXT  =&gt; 'plain_text',
                 ARRAY =&gt; 'show_list',
                 HASH  =&gt; 'show_hash',
                 My::Module =&gt; 'template_name'
                 default    =&gt; 'any_old_data'
               }
    %]
        [% BLOCK plain_text %]
           ...
        [% END %]
        ...
    [% END %]
</pre>
<p>They can also provide a &quot;default&quot; map entry, specified as part of the &quot;map&quot; hash or as a parameter by itself.</p>

<pre>    [% VIEW foo
         map     = { ... },
         default = 'whatever'
    %]
       ...
    [% END %]
</pre>
<p>or</p>

<pre>    [% VIEW foo %]
       [% view.map     = { ... }
          view.default = 'whatever'
       %]
       ...
    [% END %]
</pre>
<p>The print() method provides one more piece of magic. If you pass it a reference to an object which provides a present() method, then the method will be called passing the view as an argument. This then gives any object a chance to determine how it should be presented via the view.</p>

<pre>    package Foo::Bar;
    ...
    sub present {
        my ($self, $view) = @_;
        return &quot;a Foo::Bar object:\n&quot;
             . &quot;thingies: &quot; . $view-&gt;print($self-&gt;{ _THINGIES }) . &quot;\n&quot;
             . &quot;doodahs: &quot; . $view-&gt;print($self-&gt;{ _DOODAHS }) . &quot;\n&quot;;
    }
</pre>
<p>The object is free to delve deeply into its innards and mess around with its own private data, before presenting the relevant data via the view. In a more complex example, a present() method might walk part of a tree making calls back against the view to present different nodes within the tree. We may not want to expose the internal structure of the tree (because that would break encapsulation and make our presentation code dependant on it) but we want to have some way of walking the tree and presenting items found in a particular manner.</p>
<p>This is known as <i>Structure Shy Traversal</i>. Our view object doesn't require prior knowledge about the internal structure of any data set to be able to traverse it and present the data contained therein. The data items themselves, via the present() method, can implement the internal iterators to guide the view along the right path to presentation happiness.</p>
<p>The upshot is that you can use views to greatly simplify the display of data structures like &quot;XML::DOM&quot; trees. The documentation for the &quot;Template::Plugin::XML::DOM&quot; module contains an example of this. In essence, it looks something like this:</p>
<p>XML source:</p>

<pre>    &lt;user name=&quot;Andy Wardley&quot;&gt;
        &lt;project id=&quot;iCan&quot; title=&quot;iCan, but theyCan't&quot;/&gt;
        &lt;project id=&quot;p45&quot;  title=&quot;iDid, but theyDidn't&quot;/&gt;
    &lt;/user&gt;
</pre>
<p>TT View:</p>

<pre>    [% VIEW fancy %]
       [% BLOCK user %]
          User: [% item.name %]
                [% item.content(myview) %]
       [% END %]
       [% BLOCK project %]
            Project: [% project.id %] - [% project.name %]
       [% END %]
    [% END %]
</pre>
<p>Generate view:</p>

<pre>    [% USE dom = XML.DOM %]
    [% fancy.print(dom.parse(xml_source)) %]
</pre>
<p>Output:</p>

<pre>          User: Andy Wardley
            Project: iCan - iCan, but theyCan't
            Project: p45 - iDid, but theyDidn't
</pre>
<p>The same approach can be applied to many other areas. Here's an example from the &quot;File&quot;/&quot;Directory&quot; plugins.</p>

<pre>    [% VIEW myview %]
       [% BLOCK file %]
          - [% item.name %]
       [% END %]
       [% BLOCK directory %]
          * [% item.name %]
            [% item.content(myview) FILTER indent %]
       [% END %]
    [% END %]
    [% USE dir = Directory(dirpath) %]
    [% myview.print(dir) %]
</pre>
<p>And here's the same approach use to convert POD documentation to any other format via template.</p>

<pre>    [%  # load Pod plugin and parse source file into Pod Object Model
        USE Pod;
        pom = Pod.parse_file(my_pod_file);
        # define view to map all Pod elements to &quot;pod/html/xxx&quot; templates
        VIEW pod2html
            prefix='pod/html';
        END;
        # now print document via view (i.e. as HTML)
        pod2html.print(pom)
    %]
</pre>
<p>Here we simply define a template prefix for the view which causes the view to look for &quot;pod/html/head1&quot;, &quot;pod/html/head2&quot;, &quot;pod/html/over&quot; as templates to present the different sections of the parsed Pod document.</p>
<p>There are some examples in the Template Toolkit test suite: <i>t/pod.t</i> and <i>t/view.t</i> which may shed some more light on this. See the distribution sub-directory <i>examples/pod/html</i> for examples of Pod -&gt; HTML templates.</p>
