---
title: "Mason::Manual::Components(3)"
name: "mason-manual-components"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-manual-components/"
description: "Mason::Manual::Components – The building blocks of Mason"
---

<p>Mason::Manual::Components – The building blocks of Mason</p> <h2>DESCRIPTION</h2>
<p>The <i>component</i> - a file with a mix of Perl and HTML - is Mason's basic building block. Pages are usually formed by combining the output from multiple components. An article page for a online magazine, for example, might call separate components for the company masthead, ad banner, left table of contents, and article body.</p>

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
<p>The top level component decides the overall page layout. Individual cells are then filled by the output of subordinate components. Pages might be built up from as few as one, to as many as hundreds of components, with each component contributing a chunk of HTML.</p>
<p>Splitting up a page into multiple components gives you roughly the same benefits as splitting up an application into multiple classes: encapsulation, reusability, development concurrency, separation of concerns, etc.</p>
<p>Mason actually compiles components down to Perl/Moose classes, which means that many of the tools you use to develop regular classes - profilers, debuggers, and the like - can be used with Mason components with slight tweaking.</p> <h2>COMPONENT FILES</h2> <h3>The component root and component paths</h3>
<p>When you use Mason, you specify a component root that all component files live under. Thereafter, any component will be referred to by its virtual <i>path</i> relative to the root, rather than its full filename.</p>
<p>For example, if the component root is '/opt/web/comps', then the component path '/foo/bar.mc' refers to the file '/opt/web/comps/foo/bar.mc'.</p>
<p>It is also possible to specify multiple component roots, ala Perl's @INC, in which case a component path might refer to one of several files.</p> <h3>Component file extensions</h3>
<p>By default Mason facilitates and enforces standard file extensions for components.</p>
<dl> 
<dt>.mc - top-level component</dt> 
<dd>A top-level component can serve as the page component in a request.</dd> 
<dt>.mi - internal component</dt> 
<dd>An internal component can only be accessed from other components.</dd> 
<dt>.mp - pure-perl component</dt> 
<dd>A pure-perl component contains only code; it is parsed as if its entire content was within a %class block. You do not need to (and are not allowed to) include Mason tags in this component, and it will not produce any output if called. This is just a way of defining a class that other components can easily interact with and extend. Some applications include: controller logic, web form handlers, and autobase components.</dd>
</dl>
<p>These extensions are configurable via &quot;pure_perl_extensions&quot; in Mason::Interp and &quot;top_level_extensions&quot; in Mason::Interp.</p> <h2>CALLING COMPONENTS</h2>
<p>The initial component in a request, called the page component, is called from run, which in turn may be called from a PSGI handler or an web framework view depending on your setup. See Mason::Manual::RequestDispatch for more information about how the page component is chosen.</p>
<p>A component can call another component with the &lt;&amp; &amp;&gt; tag:</p>

<pre>    &lt;&amp; /path/to/comp.mi, name=&gt;value, ... &amp;&gt;
</pre>
<p>or via the comp or scomp methods:</p>

<pre>    &lt;%init&gt;
    $m-&gt;comp('/some/component.mi', foo =&gt; 5);
    my $output = $m-&gt;scomp('/some/other/component.mi');
    &lt;/%init&gt;
</pre>
<p>From the implementation perspective, calling a component means creating a new instance of the component's class with the specified parameters, and then calling method &quot;handle&quot; (for the page component) or &quot;main&quot; (for an internal component) on the instance.</p> <h2>ATTRIBUTES</h2>
<p>You can declare attributes in components and pass them when calling components.</p> <h3>Declaring attributes</h3>
<p>Use Moose 'has' syntax to declare attributes within a &quot;&lt;%class&gt;&quot; section:</p>

<pre>    &lt;%class&gt;
    has 'foo';
    has 'bar' =&gt; (required =&gt; 1);
    has 'baz' =&gt; (isa =&gt; 'Int', default =&gt; 17);
    &lt;/%class&gt;
</pre> <h3>Attributes are read-write by default</h3>
<p>Mason::Component::Moose imports MooseX::HasDefaults::RW into all components, which makes attributes read-write unless stated otherwise. This is not considered best practice for general OO programming, but component instances are short-lived and not usually accessed outside of their class so we feel the convenience is warranted.</p> <h3>Accessing attributes</h3>
<p>A declared attribute 'foo' can be accessed inside the component via the Perl6-ish syntax</p>

<pre>    $.foo
</pre>
<p>which is transformed by DollarDot to</p>

<pre>    $self-&gt;foo
</pre>
<p>In the rest of this documentation we will use $. notation, but feel free to substitute &quot;$self-&gt;&quot; conceptually and/or in reality.</p>
<p>To set the attribute, you must use:</p>

<pre>    $.foo(5);
</pre>
<p>unless you're using LvalueAttributes, in which case you can say</p>

<pre>    $.foo = 5;
</pre>
<p>&quot;$.args&quot; will return a hashref of all of the parameters passed to the component when it was created/called, regardless of whether they correspond to declared attributes.</p> <h2>METHODS</h2>
<p>The base component class, Mason::Component, has but a few built-in methods: handle, render, wrap, main, m, and cmeta.</p>
<p>The &quot;main&quot; method contains the mix of HTML and Perl in the main part of the component.</p>
<p>You can add other methods that output HTML via the &quot;&lt;$method&gt;&quot; section; these methods automatically have access to $self and $m.</p>

<pre>    &lt;%method leftcol&gt;
      &lt;table&gt;&lt;tr&gt;
        &lt;td&gt;&lt;% $foo %&gt;&lt;/td&gt;
        ...
      &lt;/tr&gt;&lt;/table&gt;
    &lt;/%method&gt;
    ...
    &lt;% # call leftcol method and insert HTML here %&gt;
    &lt;% $.leftcol %&gt;
</pre>
<p>Methods can also take argument lists:</p>

<pre>    &lt;%method list ($style, $items)&gt;
    &lt;ul style=&quot;&lt;% $style %&gt;&quot;&gt;
    % foreach my $item (@$items) {
    ...
    % }
    &lt;/ul&gt;
    &lt;/%method&gt;
</pre>
<p>Both &quot;main&quot; and other methods defined with &quot;&lt;%method&gt;&quot; automatically get a &quot;return undef&quot; at their end, so that they don't accidentally return values.</p>
<p>Pure-Perl methods that return a value can be added within the &lt;&lt; &lt;%class&gt; &gt;&gt; section.</p>

<pre>    &lt;%class&gt;
    method multiply ($a, $b) {
        return $a * $b;
    }
    &lt;/%class&gt;
    ...
    &lt;%init&gt;
    my $value = $.multiply(5, 6);
    &lt;/%init&gt;
</pre>
<p>Note that Method::Signatures::Simple provides the &quot;method&quot; keyword and argument lists; this is used throughout Mason internals as well. If you prefer straight-up Perl subroutines:</p>

<pre>    &lt;%class&gt;
    sub multiply {
        my ($self, $a, $b) = @_;
        return $a * $b;
    }
    &lt;/%class&gt;
</pre> <h3>Output versus return value</h3>
<p>Most Mason methods output content such as HTML. The content is not actually returned, but is instead appended to an implicit buffer. This is slightly more complicated but is necessary for supporting streaming applications.</p>
<p>When Mason generates &quot;main&quot; and other methods declared with &quot;&lt;%method&gt;&quot;, it puts an implicit</p>

<pre>    return undef;
</pre>
<p>at the bottom of the method, so that unless you specify otherwise, there will be no return value. This is important because of syntactical shortcuts like</p>

<pre>    &lt;% inner() %&gt;
    &lt;% $.leftcol %&gt;
</pre>
<p>which would (undesirably) print the return value if it existed.</p> <h2>INHERITANCE</h2>
<p>Each component class naturally inherits from (or 'extends') a superclass. The default superclass for components is Mason::Component, but this may be overridden in two ways: the <i>extends flag</i> and <i>autobase</i> <i>components</i>.</p> <h3>Extends flag</h3>
<p>A component can declare its superclass via the &quot;extends&quot; flag:</p>

<pre>    &lt;%flags&gt;
    extends =&gt; '/some/other/component'
    &lt;/%flags&gt;
</pre>
<p>The path may be absolute as shown above, or relative to the component's path.</p>
<p>Note that including a raw &quot;extends&quot; keyword in a &quot;&lt;%class&gt;&quot; section will not work reliably.</p> <h3>Autobase components</h3>
<p>Autobase components are specially named components that automatically become the superclass of all components in their directory and subdirectories. The default names are &quot;Base.mp&quot; and &quot;Base.mc&quot; - you can customize this with the &quot;autobase_names&quot; parameter.</p>
<p>For example, in this directory hierarchy,</p>

<pre>    Base.mp
    main.mc
    colors/
       red.mc
       blue.mc
    flavors/
       Base.mc
       vanilla.mc
       chocolate.mc
</pre>
<p>assuming that no components have &quot;extends&quot; flags,</p>
<ul> <li>/Base.mp is the superclass of /main.mc, /colors/red.mc, /colors/blue.mc, and /flavors/Base.mc.</li> <li>/flavors/Base.mc is the superclass of vanilla.mc and chocolate.mc.</li>
</ul>
<p>If &quot;Base.mp&quot; and &quot;Base.mc&quot; appear in the same directory, they will both be recognized; everything below will inherit from &quot;Base.mc&quot;, and &quot;Base.mc&quot; will inherit from &quot;Base.mp&quot;. This might be useful for separating content wrapping from shared method definitions, for example.</p> <h2>GENERATED CLASS</h2>
<p>It can be helpful to understand how Mason generates component classes, especially for troubleshooting unexpected component behavior.</p> <h3>Object files</h3>
<p>Mason writes the generated class into an <i>object file</i>, located in</p>

<pre>    &lt;mason_data_directory&gt;/obj/&lt;component_path&gt;.mobj
</pre>
<p>For example if your data directory is <i>/home/myapp/data</i> and the component path is <i>/foo/bar.mc</i>, the corresponding object file will be</p>

<pre>    /home/myapp/data/obj/foo/bar.mc.mobj
</pre>
<p>The object file is rewritten whenever Mason detects a change in the source file.</p>
<p>Object files aren't generated in a particularly clean way, so if you're going to be peeking at them, consider using the TidyObjectfiles plugin.</p> <h3>Class name</h3>
<p>The class name is determined at load time by prepending the &quot;Mason::Interp/component_class_prefix&quot; to the component path, which slashes replaced with '::'. Two different Interp objects loading the same object file will thus create two separate classes.</p> <h3>A simple example</h3>
<p>Here's a simple component:</p>

<pre>    Hello world! The local time is &lt;% scalar(localtime) %&gt;.
</pre>
<p>and here's the class that gets generated for it, filtered with &quot;TidyObjectFiles&quot;:</p>

<pre>     1  use Mason::Component::Moose;
     2  our ( $m, $_m_buffer );
     3  *m         = \$Mason::Request::current_request;
     4  *_m_buffer = \$Mason::Request::current_buffer;
     5  sub _inner { inner() }
     6  my $_class_cmeta;
     7  
     8  method _set_class_cmeta ($interp) {
     9      $_class_cmeta = $interp-&gt;component_class_meta_class-&gt;new(
    10          'class'        =&gt; CLASS,
    11          'dir_path'     =&gt; '/',
    12          'interp'       =&gt; $interp,
    13          'is_top_level' =&gt; '1',
    14          'object_file'  =&gt; __FILE__,
    15          'path'         =&gt; '/hi.mc',
    16          'source_file'  =&gt; '/home/myapp/comps/hi.mc',
    17      );
    18  }
    19  sub _class_cmeta { $_class_cmeta }
    20  
    21  method main {
    22  #line 1 &quot;/home/myapp/comps/hi.mc&quot;
    23      $$_m_buffer .= 'Hi there! The time is ';
    24  #line 1 &quot;/home/myapp/comps/hi.mc&quot;
    25      for ( scalar( scalar(localtime) ) ) { $$_m_buffer .= $_ if defined }
    26  #line 1 &quot;/home/myapp/comps/hi.mc&quot;
    27      $$_m_buffer .= '.
    28  ';
    29  
    30      return;
    31  }
</pre>
<p>(Caveat: the above is as of time of writing and may well be out of date with the current code generator, but it is accurate enough for explanatory purposes.)</p>
<p>Line 1 brings in Mason::Component::Moose, which imports Moose, CLASS, Method::Signatures::Simple and other things into the current package.</p>
<p>Lines 2-4 defines two dynamic globals, $m (the current request) and $_m_buffer (the current output buffer). These are aliased so that they can be changed for every component from a single place.</p>
<p>Lines 6-19 create the Mason::Component::ClassMeta object returned from cmeta.</p>
<p>Lines 21-31 contain the main method, which encapsulates all the output and Perl statements in the component that aren't explicitly inside a &quot;&lt;%method&gt;&quot; or &quot;&lt;%class&gt;&quot; block.</p>
<p>Lines 22, 24, and 26 contain '#line' statements which make error messages appear to come from the source file rather than the object file (and hence more useful). This can be disabled with no_source_line_numbers.</p>
<p>Lines 23, 25, and 27 output plain strings or the results of code by appending them to the current output buffer. The current output buffer can change within a request, for example when capture or scomp is called.</p>
<p>Two things that would be in a normal class are missing above: the &quot;package&quot; and &quot;extends&quot; declarations. These are added dynamically when the object file is evaluated.</p> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
