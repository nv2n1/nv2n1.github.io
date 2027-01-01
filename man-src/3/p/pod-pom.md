---
title: "Pod::POM(3)"
name: "pod-pom"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-pom/"
description: "Pod::POM – POD Object Model"
---

<p>Pod::POM – POD Object Model</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::POM;
    my $parser = Pod::POM-&gt;new(\%options);
    # parse from a text string
    my $pom = $parser-&gt;parse_text($text)
        || die $parser-&gt;error();
    # parse from a file specified by name or filehandle
    my $pom = $parser-&gt;parse_file($file)
        || die $parser-&gt;error();
    # parse from text or file 
    my $pom = $parser-&gt;parse($text_or_file)
        || die $parser-&gt;error();
    # examine any warnings raised
    foreach my $warning ($parser-&gt;warnings()) {
        warn $warning, "\n";
    }
    # print table of contents using each =head1 title
    foreach my $head1 ($pom-&gt;head1()) {
        print $head1-&gt;title(), "\n";
    }
    # print each section
    foreach my $head1 ($pom-&gt;head1()) {
        print $head1-&gt;title(), "\n";
        print $head1-&gt;content();
    }
    # print the entire document as HTML
    use Pod::POM::View::HTML;
    print Pod::POM::View::HTML-&gt;print($pom);
    # create custom view
    package My::View;
    use parent qw( Pod::POM::View::HTML );
    sub view_head1 {
        my ($self, $item) = @_;
        return '&lt;h1&gt;', 
               $item-&gt;title-&gt;present($self), 
               "&lt;/h1&gt;\n",
               $item-&gt;content-&gt;present($self);
    }
    
    package main;
    print My::View-&gt;print($pom);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a parser to convert Pod documents into a simple object model form known hereafter as the Pod Object Model. The object model is generated as a hierarchical tree of nodes, each of which represents a different element of the original document. The tree can be walked manually and the nodes examined, printed or otherwise manipulated. In addition, Pod::POM supports and provides view objects which can automatically traverse the tree, or section thereof, and generate an output representation in one form or another.</p>
<p>Let's look at a typical Pod document by way of example.</p>

<pre>    =head1 NAME
    My::Module - just another My::Module
    =head1 DESCRIPTION
    This is My::Module, a deeply funky piece of Perl code.
    =head2 METHODS
    My::Module implements the following methods
    =over 4
    =item new(\%config)
    This is the constructor method.  It accepts the following 
    configuration options:
    =over 4
    =item name
    The name of the thingy.
    =item colour
    The colour of the thingy.
    =back
    =item print()
    This prints the thingy.
    =back
    =head1 AUTHOR
    My::Module was written by me E&lt;lt&gt;me@here.orgE&lt;gt&gt;
</pre>
<p>This document contains 3 main sections, NAME, DESCRIPTION and AUTHOR, each of which is delimited by an opening &quot;=head1&quot; tag. NAME and AUTHOR each contain only a single line of text, but DESCRIPTION is more interesting. It contains a line of text followed by the &quot;=head2&quot; subsection, METHODS. This contains a line of text and a list extending from the &quot;=over 4&quot; to the final &quot;=back&quot; just before the AUTHOR section starts. The list contains 2 items, &quot;new(\%config)&quot;, which itself contains some text and a list of 2 items, and &quot;print()&quot;.</p>
<p>Presented as plain text and using indentation to indicate the element nesting, the model then looks something like this :</p>

<pre>    NAME
        My::Module - just another My::Module
    DESCRIPTION
        This is My::Module, a deeply funky piece of Perl code.
        METHODS
            My::Module implements the following methods
            * new(\%config)
                This is the constructor method.  It accepts the 
                following configuration options:
                * name
                    The name of the thingy.
                * colour
                    The colour of the thingy.
            * item print()
                This prints the thingy.
    AUTHOR
        My::Myodule was written by me &lt;me@here.org&gt;
</pre>
<p>Those of you familiar with XML may prefer to think of it in the following way:</p>

<pre>    &lt;pod&gt;
      &lt;head1 title=&quot;NAME&quot;&gt;
        &lt;p&gt;My::Module - just another My::Module&lt;/p&gt;
      &lt;/head1&gt;
      &lt;head1 title=&quot;DESCRIPTION&quot;&gt;
        &lt;p&gt;This is My::Module, a deeply funky piece of 
           Perl code.&lt;/p&gt;
        &lt;head2 title=&quot;METHODS&quot;&gt;
          &lt;p&gt;My::Module implements the following methods&lt;/p&gt;
          &lt;over indent=4&gt;
            &lt;item title=&quot;item new(\%config)&quot;&gt;
              &lt;p&gt;This is the constructor method.  It accepts
                 the following configuration options:&lt;/p&gt;
              &lt;over indent=4&gt;
                &lt;item title=&quot;name&quot;&gt;
                  &lt;p&gt;The name of the thingy.&lt;/p&gt;
                &lt;/item&gt;
                &lt;item title=&quot;colour&quot;&gt;
                  &lt;p&gt;The colour of the thingy.&lt;/p&gt;
                &lt;/item&gt;
              &lt;/over&gt;
            &lt;/item&gt;
            &lt;item title=&quot;print()&quot;&gt;
              &lt;p&gt;This prints the thingy.&lt;/p&gt;
            &lt;/item&gt;
          &lt;/over&gt;
        &lt;/head2&gt;
      &lt;/head1&gt;
      &lt;head1 title=&quot;AUTHOR&quot;&gt;
        &lt;p&gt;My::Myodule was written by me &amp;lt;me@here.org&amp;gt;
      &lt;/head1&gt;
    &lt;/pod&gt;
</pre>
<p>Notice how we can make certain assumptions about various elements. For example, we can assume that any &quot;=head1&quot; section we find begins a new section and implicitly ends any previous section. Similarly, we can assume an &quot;=item&quot; ends when the next one begins, and so on. In terms of the XML example shown above, we are saying that we're smart enough to add a &quot;&lt;/head1&gt;&quot; element to terminate any previously opened &quot;&lt;head1&gt;&quot; when we find a new &quot;=head1&quot; tag in the input document.</p>
<p>However you like to visualise the content, it all comes down to the same underlying model. The job of the Pod::POM module is to read an input Pod document and build an object model to represent it in this structured form.</p>
<p>Each node in the tree (i.e. element in the document) is represented by a Pod::POM::Node::* object. These encapsulate the attributes for an element (such as the title for a &quot;=head1&quot; tag) and also act as containers for further Pod::POM::Node::* objects representing the content of the element. Right down at the leaf nodes, we have simple object types to represent formatted and verbatim text paragraphs and other basic elements like these.</p> <h3>Parsing Pod</h3>
<p>The Pod::POM module implements the methods parse_file($file), parse_text($text) and parse($file_or_text) to parse Pod files and input text. They return a Pod::POM::Node::Pod object to represent the root of the Pod Object Model, effectively the &quot;&lt;pod&gt;&quot; element in the XML tree shown above.</p>

<pre>    use Pod::POM;
    my $parser = Pod::POM-&gt;new();
    my $pom = $parser-&gt;parse_file($filename)
        || die $parser-&gt;error();
</pre>
<p>The <b>parse()</b>, <b>parse_text()</b> and <b>parse_file()</b> methods return undef on error. The <b>error()</b> method can be called to retrieve the error message generated. Parsing a document may also generate non-fatal warnings. These can be retrieved via the <b>warnings()</b> method which returns a reference to a list when called in scalar context or a list of warnings when called in list context.</p>

<pre>    foreach my $warn ($parser-&gt;warnings()) {
        warn $warn, &quot;\n&quot;;
    }
</pre>
<p>Alternatively, the 'warn' configuration option can be set to have warnings automatically raised via &quot;warn()&quot; as they are encountered.</p>

<pre>    my $parser = Pod::POM-&gt;new( warn =&gt; 1 );
</pre> <h3>Walking the Object Model</h3>
<p>Having parsed a document into an object model, we can then select various items from it. Each node implements methods (via AUTOLOAD) which correspond to the attributes and content elements permitted within in.</p>
<p>So to fetch the list of '=head1' sections within our parsed document, we would do the following:</p>

<pre>    my $sections = $pom-&gt;head1();
</pre>
<p>Methods like this will return a list of further Pod::POM::Node::* objects when called in list context or a reference to a list when called in scalar context. In the latter case, the list is blessed into the Pod::POM::Node::Content class which gives it certain magical properties (more on that later).</p>
<p>Given the list of Pod::POM::Node::Head1 objects returned by the above, we can print the title attributes of each like this:</p>

<pre>    foreach my $s (@$sections) {
        print $s-&gt;title();
    }
</pre>
<p>Let's look at the second section, DESCRIPTION.</p>

<pre>    my $desc = $sections-&gt;[1];
</pre>
<p>We can print the title of each subsection within it:</p>

<pre>    foreach my $ss ($desc-&gt;head2()) {
        print $ss-&gt;title();
    }
</pre>
<p>Hopefully you're getting the idea by now, so here's a more studly example to print the title for each item contained in the first list within the METHODS section:</p>

<pre>    foreach my $item ($desc-&gt;head2-&gt;[0]-&gt;over-&gt;[0]-&gt;item) {
        print $item-&gt;title(), &quot;\n&quot;;
    }
</pre> <h3>Element Content</h3>
<p>This is all well and good if you know the precise structure of a document in advance. For those more common cases when you don't, each node that can contain other nodes provides a 'content' method to return a complete list of all the other nodes that it contains. The 'type' method can be called on any node to return its element type (e.g. 'head1', 'head2', 'over', item', etc).</p>

<pre>    foreach my $item ($pom-&gt;content()) {
        my $type = $item-&gt;type();
        if ($type eq 'head1') {
            ...
        }
        elsif ($type eq 'head2') {
            ...
        }
        ...
    }
</pre>
<p>The content for an element is represented by a reference to a list, blessed into the Pod::POM::Node::Content class. This provides some magic in the form of an overloaded stringification operator which will automatically print the contents of the list if you print the object itself. In plain English, or rather, in plain Perl, this means you can do things like the following:</p>

<pre>    foreach my $head1 ($pom-&gt;head1()) {
        print '&lt;h1&gt;', $head1-&gt;title(), &quot;&lt;/h1&gt;\n\n&quot;;
        print $head1-&gt;content();
    }
    # print all the root content
    foreach my $item ($pom-&gt;content()) {
        print $item;
    }
    # same as above
    print $pom-&gt;content();
</pre>
<p>In fact, all Pod::POM::Node::* objects provide this same magic, and will attempt to Do The Right Thing to present themselves in the appropriate manner when printed. Thus, the following are all valid.</p>

<pre>    print $pom;                 # entire document
    print $pom-&gt;content;        # content of document
    print $pom-&gt;head1-&gt;[0];     # just first section
    print $pom-&gt;head1;          # print all sections
    foreach my $h1 ($pom-&gt;head1()) {
        print $h1-&gt;head2();     # print all subsections
    }
</pre> <h3>Output Views</h3>
<p>To understand how the different elements go about presenting themselves in &quot;the appropriate manner&quot;, we must introduce the concept of a view. A view is quite simply a particular way of looking at the model. In real terms, we can think of a view as being some kind of output type generated by a pod2whatever converter. Notionally we can think in terms of reading in an input document, building a Pod Object Model, and then generating an HTML view of the document, and/or a LaTeX view, a plain text view, and so on.</p>
<p>A view is represented in this case by an object class which contains methods for displaying each of the different element types that could be encountered in any Pod document. There's a method for displaying &quot;=head1&quot; sections (<b>view_head1()</b>), another method for displaying &quot;=head2&quot; sections (<b>view_head2()</b>), one for &quot;=over&quot; (<b>view_over()</b>), another for &quot;=item&quot; (<b>view_item()</b>) and so on.</p>
<p>If we happen to have a reference to a $node and we know it's a 'head1' node, then we can directly call the right view method to have it displayed properly:</p>

<pre>    $view = 'Pod::POM::View::HTML';
    $view-&gt;view_head1($node);
</pre>
<p>Thus our earlier example can be modified to be <i>slightly</i> less laborious and <i>marginally</i> more flexible.</p>

<pre>    foreach my $node ($pom-&gt;content) {
        my $type = $node-&gt;type();
        if ($type eq 'head1') {
            print $view-&gt;view_head1($node);
        }
        elsif ($type eq 'head2') {
            print $view-&gt;view_head2($node);
        }
        ...
    }
</pre>
<p>However, this is still far from ideal. To make life easier, each Pod::POM::Node::* class inherits (or possibly redefines) a &quot;present($view)&quot; method from the Pod::POM::Node base class. This method expects a reference to a view object passed as an argument, and it simply calls the appropriate <b>view_xxx()</b> method on the view object, passing itself back as an argument. In object parlance, this is known as &quot;double dispatch&quot;. The beauty of it is that you don't need to know what kind of node you have to be able to print it. You simply pass it a view object and leave it to work out the rest.</p>

<pre>    foreach my $node ($pom-&gt;content) {
        print $node-&gt;present($view);
    }
</pre>
<p>If $node is a Pod::POM::Node::Head1 object, then the view_head1($node) method gets called against the $view object. Otherwise, if it's a Pod::POM::Node::Head2 object, then the view_head2($node) method is dispatched. And so on, and so on, with each node knowing what it is and where it's going as if determined by some genetically pre-programmed instinct. Fulfilling their destinies, so to speak.</p>
<p>Double dispatch allows us to do away with all the explicit type checking and other nonsense and have the node objects themselves worry about where they should be routed to. At the cost of an extra method call per node, we get programmer convenience, and that's usually a Good Thing.</p>
<p>Let's have a look at how the view and node classes might be implemented.</p>

<pre>    package Pod::POM::View::HTML;
    sub view_pod {
        my ($self, $node) = @_;
        return $node-&gt;content-&gt;present($self);
    }
    sub view_head1 {
        my ($self, $node) = @_;
        return &quot;&lt;h1&gt;&quot;, $node-&gt;title-&gt;present($self), &quot;&lt;/h1&gt;\n\n&quot;
             . $node-&gt;content-&gt;present($self);
    }
    sub view_head2 {
        my ($self, $node) = @_;
        return &quot;&lt;h2&gt;&quot;, $node-&gt;title-&gt;present($self), &quot;&lt;/h2&gt;\n\n&quot;
             . $node-&gt;content-&gt;present($self);
    }
    ...
    package Pod::POM::Node::Pod;
    sub present {
        my ($self, $view) = @_;
        $view-&gt;view_pod($self);
    }
    package Pod::POM::Node::Head1;
    sub present {
        my ($self, $view) = @_;
        $view-&gt;view_head1($self);
    }
    package Pod::POM::Node::Head2;
    sub present {
        my ($self, $view) = @_;
        $view-&gt;view_head2($self);
    }
    ...
</pre>
<p>Some of the view_xxx methods make calls back against the node objects to display their attributes and/or content. This is shown in, for example, the <b>view_head1()</b> method above, where the method prints the section title in &quot;&lt;h1&gt;&quot;...&quot;&lt;h1&gt;&quot; tags, followed by the remaining section content.</p>
<p>Note that the <b>title()</b> attribute is printed by calling its <b>present()</b> method, passing on the reference to the current view. Similarly, the content <b>present()</b> method is called giving it a chance to Do The Right Thing to present itself correctly via the view object.</p>
<p>There's a good chance that the title attribute is going to be regular text, so we might be tempted to simply print the title rather than call its present method.</p>

<pre>    sub view_head1 {
        my ($self, $node) = @_;
        # not recommended, prefer $node-&gt;title-&gt;present($self)
        return &quot;&lt;h1&gt;&quot;, $node-&gt;title(), &quot;&lt;/h1&gt;\n\n&quot;, ...
    }
</pre>
<p>However, it is entirely valid for titles and other element attributes, as well as regular, formatted text blocks to contain code sequences, such like &quot;B&lt;this&gt;&quot; and &quot;I&lt;this&gt;&quot;. These are used to indicate different markup styles, mark external references or index items, and so on. What's more, they can be &quot;B&lt;nested I&lt;indefinitely&gt;&gt;&quot;. Pod::POM takes care of all this by parsing such text, along with any embedded sequences, into Yet Another Tree, the root node of which is a Pod::POM::Node::Text object, possibly containing other Pod::POM::Node::Sequence objects. When the text is presented, the tree is automatically walked and relevant callbacks made against the view for the different sequence types. The methods called against the view are all prefixed 'view_seq_', e.g. 'view_seq_bold', 'view_seq_italic'.</p>
<p>Now the real magic comes into effect. You can define one view to render bold/italic text in one style:</p>

<pre>    package My::View::Text;
    use parent qw( Pod::POM::View::Text );
    sub view_seq_bold {
        my ($self, $text) = @_;
        return &quot;*$text*&quot;;
    }
    sub view_seq_italic {
        my ($self, $text) = @_;
        return &quot;_$text_&quot;;
    }
</pre>
<p>And another view to render it in a different style:</p>

<pre>    package My::View::HTML;
    use parent qw( Pod::POM::View::HTML );
    sub view_seq_bold {
        my ($self, $text) = @_;
        return &quot;&lt;b&gt;$text&lt;/b&gt;&quot;;
    }
    sub view_seq_italic {
        my ($self, $text) = @_;
        return &quot;&lt;i&gt;$text&lt;/i&gt;&quot;;
    }
</pre>
<p>Then, you can easily view a Pod Object Model in either style:</p>

<pre>    my $text = 'My::View::Text';
    my $html = 'My::View::HTML';
    print $pom-&gt;present($text);
    print $pom-&gt;present($html);
</pre>
<p>And you can apply this technique to any node within the object model.</p>

<pre>    print $pom-&gt;head1-&gt;[0]-&gt;present($text);
    print $pom-&gt;head1-&gt;[0]-&gt;present($html);
</pre>
<p>In these examples, the view passed to the <b>present()</b> method has been a class name. Thus, the view_xxx methods get called as class methods, as if written:</p>

<pre>    My::View::Text-&gt;view_head1(...);
</pre>
<p>If your view needs to maintain state then you can create a view object and pass that to the <b>present()</b> method.</p>

<pre>    my $view = My::View-&gt;new();
    $node-&gt;present($view);
</pre>
<p>In this case the view_xxx methods get called as object methods.</p>

<pre>    sub view_head1 {
        my ($self, $node) = @_;
        my $title = $node-&gt;title();
        if ($title eq 'NAME' &amp;&amp; ref $self) {
            $self-&gt;{ title } = $title();
        }
        $self-&gt;SUPER::view_head1($node);
    }
</pre>
<p>Whenever you print a Pod::POM::Node::* object, or do anything to cause Perl to stringify it (such as including it another quoted string &quot;like $this&quot;), then its <b>present()</b> method is automatically called. When called without a view argument, the <b>present()</b> method uses the default view specified in $Pod::POM::DEFAULT_VIEW, which is, by default, 'Pod::POM::View::Pod'. This view regenerates the original Pod document, although it should be noted that the output generated may not be exactly the same as the input. The parser is smart enough to detect some common errors (e.g. not terminating an &quot;=over&quot; with a &quot;=back&quot;) and correct them automatically. Thus you might find a &quot;=back&quot; correctly placed in the output, even if you forgot to add it to the input. Such corrections raise non-fatal warnings which can later be examined via the <b>warnings()</b> method.</p>
<p>You can update the $Pod::POM::DEFAULT_VIEW package variable to set the default view, or call the <b>default_view()</b> method. The <b>default_view()</b> method will automatically load any package you specify. If setting the package variable directly, you should ensure that any packages required have been pre-loaded.</p>

<pre>    use My::View::HTML;
    $Pod::POM::DEFAULT_VIEW = 'My::View::HTML';
</pre>
<p>or</p>

<pre>    Pod::POM-&gt;default_view('My::View::HTML');
</pre> <h3>Template Toolkit Views</h3>
<p>One of the motivations for writing this module was to make it easier to customise Pod documentation to your own look and feel or local formatting conventions. By clearly separating the content (represented by the Pod Object Model) from the presentation style (represented by one or more views) it becomes much easier to achieve this.</p>
<p>The latest version of the Template Toolkit (2.06 at the time of writing) provides a Pod plugin to interface to this module. It also implements a new (but experimental) VIEW directive which can be used to build different presentation styles for converting Pod to other formats. The Template Toolkit is available from CPAN:</p>

<pre>    http://www.cpan.org/modules/by-module/Template/
</pre>
<p>Template Toolkit views are similar to the Pod::POM::View objects described above, except that they allow the presentation style for each Pod component to be written as a template file or block rather than an object method. The precise syntax and structure of the VIEW directive is subject to change (given that it's still experimental), but at present it can be used to define a view something like this:</p>

<pre>    [% VIEW myview %]
       [% BLOCK view_head1 %]
          &lt;h1&gt;[% item.title.present(view) %]&lt;/h1&gt;
          [% item.content.present(view) %]
       [% END %]
 
       [% BLOCK view_head2 %]
          &lt;h2&gt;[% item.title.present(view) %]&lt;/h2&gt;
          [% item.content.present(view) %]
       [% END %]
       ...
    [% END %]
</pre>
<p>A plugin is provided to interface to the Pod::POM module:</p>

<pre>    [% USE pod %]
    [% pom = pod.parse('/path/to/podfile') %]
</pre>
<p>The returned Pod Object Model instance can then be navigated and presented via the view in almost any way imaginable:</p>

<pre>    &lt;h1&gt;Table of Contents&lt;/h1&gt;
    &lt;ul&gt;
    [% FOREACH section = pom.head1 %]
       &lt;li&gt;[% section.title.present(view) %]
    [% END %]
    &lt;/ul&gt;
    &lt;hr&gt;
    [% FOREACH section = pom.head1 %]
       [% section.present(myview) %]
    [% END %]
</pre>
<p>You can either pass a reference to the VIEW (myview) to the <b>present()</b> method of a Pod::POM node:</p>

<pre>    [% pom.present(myview) %]       # present entire document
</pre>
<p>Or alternately call the <b>print()</b> method on the VIEW, passing the Pod::POM node as an argument:</p>

<pre>    [% myview.print(pom) %]
</pre>
<p>Internally, the view calls the <b>present()</b> method on the node, passing itself as an argument. Thus it is equivalent to the previous example.</p>
<p>The Pod::POM node and the view conspire to &quot;Do The Right Thing&quot; to process the right template block for the node. A reference to the node is available within the template as the 'item' variable.</p>

<pre>   [% BLOCK view_head2 %]
      &lt;h2&gt;[% item.title.present(view) %]&lt;/h2&gt;
      [% item.content.present(view) %]
   [% END %]
</pre>
<p>The Template Toolkit documentation contains further information on defining and using views. However, as noted above, this may be subject to change or incomplete pending further development of the VIEW directive.</p> <h2>METHODS</h2> <h3>new(\%config)</h3>
<p>Constructor method which instantiates and returns a new Pod::POM parser object.</p>

<pre>    use Pod::POM;
    my $parser = Pod::POM-&gt;new();
</pre>
<p>A reference to a hash array of configuration options may be passed as an argument.</p>

<pre>    my $parser = Pod::POM-&gt;new( { warn =&gt; 1 } );
</pre>
<p>For convenience, configuration options can also be passed as a list of (key =&gt; value) pairs.</p>

<pre>    my $parser = Pod::POM-&gt;new( warn =&gt; 1 );
</pre>
<p>The following configuration options are defined:</p>
<dl> 
<dt>code</dt> 
<dd>This option can be set to have all non-Pod parts of the input document stored within the object model as 'code' elements, represented by objects of the Pod::POM::Node::Code class. It is disabled by default and code sections are ignored.  <pre>    my $parser = Pod::POM-&gt;new( code =&gt; 1 );
    my $podpom = $parser-&gt;parse(\*DATA);
    foreach my $code ($podpom-&gt;code()) {
        print &quot;&lt;pre&gt;$code&lt;/pre&gt;\n&quot;;
    }
    __DATA__
    This is some program code.
    =head1 NAME
    ...
    </pre> <p>This will generate the output:</p>  <pre>    &lt;pre&gt;This is some program code.&lt;/pre&gt;
    </pre> <p>Note that code elements are stored within the POM element in which they are encountered. For example, the code element below embedded within between Pod sections is stored in the array which can be retrieved by calling &quot;$podpom-&gt;head1-&gt;[0]-&gt;code()&quot;.</p>  <pre>    =head1 NAME
    My::Module::Name;
    =cut
    Some program code embedded in Pod.
    =head1 SYNOPSIS
    ...
    </pre> </dd> 
<dt>warn</dt> 
<dd>Non-fatal warnings encountered while parsing a Pod document are stored internally and subsequently available via the <b>warnings()</b> method.  <pre>    my $parser = Pod::POM-&gt;new();
    my $podpom = $parser-&gt;parse_file($filename);
    foreach my $warning ($parser-&gt;warnings()) {
        warn $warning, &quot;\n&quot;;
    }
    </pre> <p>The 'warn' option can be set to have warnings raised automatically via &quot;warn()&quot; as and when they are encountered.</p>  <pre>    my $parser = Pod::POM-&gt;new( warn =&gt; 1 );
    my $podpom = $parser-&gt;parse_file($filename);
    </pre> <p>If the configuration value is specified as a subroutine reference then the code will be called each time a warning is raised, passing the warning message as an argument.</p>  <pre>    sub my_warning {
        my $msg = shift;
        warn $msg, &quot;\n&quot;;
    };
    my $parser = Pod::POM-&gt;new( warn =&gt; \&amp;my_warning );
    my $podpom = $parser-&gt;parse_file($filename);
    </pre> </dd> 
<dt>meta</dt> 
<dd>The 'meta' option can be set to allow &quot;=meta&quot; tags within the Pod document.  <pre>    my $parser = Pod::POM-&gt;new( meta =&gt; 1 );
    my $podpom = $parser-&gt;parse_file($filename);
    </pre> <p>This is an experimental feature which is not part of standard POD. For example:</p>  <pre>    =meta author Andy Wardley
    </pre> <p>These are made available as metadata items within the root node of the parsed POM.</p>  <pre>    my $author = $podpom-&gt;metadata('author');
    </pre> <p>See the METADATA section below for further information.</p> </dd>
</dl> <h3>parse_file($file)</h3>
<p>Parses the file specified by name or reference to a file handle. Returns a reference to a Pod::POM::Node::Pod object which represents the root node of the Pod Object Model on success. On error, undef is returned and the error message generated can be retrieved by calling <b>error()</b>.</p>

<pre>    my $podpom = $parser-&gt;parse_file($filename)
        || die $parser-&gt;error();
    my $podpom = $parser-&gt;parse_file(\*STDIN)
        || die $parser-&gt;error();
</pre>
<p>Any warnings encountered can be examined by calling the <b>warnings()</b> method.</p>

<pre>    foreach my $warn ($parser-&gt;warnings()) {
        warn $warn, &quot;\n&quot;;
    }
</pre> <h3>parse_text($text)</h3>
<p>Parses the Pod text string passed as an argument into a Pod Object Model, as per <b>parse_file()</b>.</p> <h3>parse($text_or_$file)</h3>
<p>General purpose method which attempts to Do The Right Thing in calling <b>parse_file()</b> or <b>parse_text()</b> according to the argument passed.</p>
<p>A hash reference can be passed as an argument that contains a 'text' or 'file' key and corresponding value.</p>

<pre>    my $podpom = $parser-&gt;parse({ file =&gt; $filename })
        || die $parser-&gt;error();
</pre>
<p>Otherwise, the argument can be a reference to an input handle which is passed off to <b>parse_file()</b>.</p>

<pre>    my $podpom = $parser-&gt;parse(\*DATA)
        || die $parser-&gt;error();
</pre>
<p>If the argument is a text string that looks like Pod text (i.e. it contains '=' at the start of any line) then it is passed to <b>parse_text()</b>.</p>

<pre>    my $podpom = $parser-&gt;parse($podtext)
        || die $parser-&gt;error();
</pre>
<p>Otherwise it is assumed to be a filename and is passed to <b>parse_file()</b>.</p>

<pre>    my $podpom = $parser-&gt;parse($podfile)
        || die $parser-&gt;error();
</pre> <h2>NODE TYPES, ATTRIBUTES AND ELEMENTS</h2>
<p>This section lists the different nodes that may be present in a Pod Object Model. These are implemented as Pod::POM::Node::* object instances (e.g. head1 =&gt; Pod::POM::Node::Head1). To present a node, a view should implement a method which corresponds to the node name prefixed by 'view_' (e.g. head1 =&gt; <b>view_head1()</b>).</p>
<dl> 
<dt>pod</dt> 
<dd>The &quot;pod&quot; node is used to represent the root node of the Pod Object Model. <p>Content elements: head1, head2, head3, head4, over, begin, for, verbatim, text, code.</p> </dd> 
<dt>head1</dt> 
<dd>A &quot;head1&quot; node contains the Pod content from a &quot;=head1&quot; tag up to the next &quot;=head1&quot; tag or the end of the file. <p>Attributes: title</p> <p>Content elements: head2, head3, head4, over, begin, for, verbatim, text, code.</p> </dd> 
<dt>head2</dt> 
<dd>A &quot;head2&quot; node contains the Pod content from a &quot;=head2&quot; tag up to the next &quot;=head1&quot; or &quot;=head2&quot; tag or the end of the file. <p>Attributes: title</p> <p>Content elements: head3, head4, over, begin, for, verbatim, text, code.</p> </dd> 
<dt>head3</dt> 
<dd>A &quot;head3&quot; node contains the Pod content from a &quot;=head3&quot; tag up to the next &quot;=head1&quot;, &quot;=head2&quot; or &quot;=head3&quot; tag or the end of the file. <p>Attributes: title</p> <p>Content elements: head4, over, begin, for, verbatim, text, code.</p> </dd> 
<dt>head4</dt> 
<dd>A &quot;head4&quot; node contains the Pod content from a &quot;=head4&quot; tag up to the next &quot;=head1&quot;, &quot;=head2&quot;, &quot;=head3&quot; or &quot;=head4&quot; tag or the end of the file. <p>Attributes: title</p> <p>Content elements: over, begin, for, verbatim, text, code.</p> </dd> 
<dt>over</dt> 
<dd>The &quot;over&quot; node encloses the Pod content in a list starting at an &quot;=over&quot; tag and continuing up to the matching &quot;=back&quot; tag. Lists may be nested indefinitely. <p>Attributes: indent (default: 4)</p> <p>Content elements: over, item, begin, for, verbatim, text, code.</p> </dd> 
<dt>item</dt> 
<dd>The &quot;item&quot; node encloses the Pod content in a list item starting at an &quot;=item&quot; tag and continuing up to the next &quot;=item&quot; tag or a &quot;=back&quot; tag which terminates the list. <p>Attributes: title (default: *)</p> <p>Content elements: over, begin, for, verbatim, text, code.</p> </dd> 
<dt>begin</dt> 
<dd>A &quot;begin&quot; node encloses the Pod content in a conditional block starting with a &quot;=begin&quot; tag and continuing up to the next &quot;=end&quot; tag. <p>Attributes: format</p> <p>Content elements: verbatim, text, code.</p> </dd> 
<dt>for</dt> 
<dd>A &quot;for&quot; node contains a single paragraph containing text relevant to a particular format. <p>Attributes: format, text</p> </dd> 
<dt>verbatim</dt> 
<dd>A &quot;verbatim&quot; node contains a verbatim text paragraph which is prefixed by whitespace in the source Pod document (i.e. indented). <p>Attributes: text</p> </dd> 
<dt>text</dt> 
<dd>A &quot;text&quot; node contains a regular text paragraph. This may include embedded inline sequences. <p>Attributes: text</p> </dd> 
<dt>code</dt> 
<dd>A &quot;code&quot; node contains Perl code which is by default, not considered to be part of a Pod document. The &quot;code&quot; configuration option must be set for Pod::POM to generate code blocks, otherwise they are ignored. <p>Attributes: text</p> </dd>
</dl> <h2>INLINE SEQUENCES</h2>
<p>Embedded sequences are permitted within regular text blocks (i.e. not verbatim) and title attributes. To present these sequences, a view should implement methods corresponding to the sequence name, prefixed by 'view_seq_' (e.g. bold =&gt; <b>view_seq_bold()</b>).</p>
<dl> 
<dt>code</dt> 
<dd>Code extract, e.g. C&lt;my code&gt;</dd> 
<dt>bold</dt> 
<dd>Bold text, e.g. B&lt;bold text&gt;</dd> 
<dt>italic</dt> 
<dd>Italic text, e.g. I&lt;italic text&gt;</dd> 
<dt>link</dt> 
<dd>A link (cross reference), e.g. L&lt;My::Module&gt;</dd> 
<dt>space</dt> 
<dd>Text contains non-breaking space, e.g.S&lt;Buffy The Vampire Slayer&gt;</dd> 
<dt>file</dt> 
<dd>A filename, e.g. F&lt;/etc/lilo.conf&gt;</dd> 
<dt>index</dt> 
<dd>An index entry, e.g. X&lt;Angel&gt;</dd> 
<dt>zero</dt> 
<dd>A zero-width character, e.g. Z&lt;&gt;</dd> 
<dt>entity</dt> 
<dd>An entity escape, e.g. E&lt;lt&gt;</dd>
</dl> <h2>BUNDLED MODULES AND TOOLS</h2>
<p>The Pod::POM module distribution includes a number of sample view objects for rendering Pod Object Models into particular formats. These are incomplete and may require some further work, but serve at present to illustrate the principal and can be used as the basis for your own view objects.</p>
<dl> 
<dt>Pod::POM::View::Pod</dt> 
<dd>Regenerates the model as Pod.</dd> 
<dt>Pod::POM::View::Text</dt> 
<dd>Presents the model as plain text.</dd> 
<dt>Pod::POM::View::HTML</dt> 
<dd>Presents the model as HTML.</dd>
</dl>
<p>A script is provided for converting Pod documents to other format by using the view objects provided. The &quot;pom2&quot; script should be called with two arguments, the first specifying the output format, the second the input filename. e.g.</p>

<pre>    $ pom2 text My/Module.pm &gt; README
    $ pom2 html My/Module.pm &gt; ~/public_html/My/Module.html
</pre>
<p>You can also create symbolic links to the script if you prefer and leave it to determine the output format from its own name.</p>

<pre>    $ ln -s pom2 pom2text       
    $ ln -s pom2 pom2html
    $ pom2text My/Module.pm &gt; README
    $ pom2html My/Module.pm &gt; ~/public_html/My/Module.html
</pre>
<p>The distribution also contains a trivial script, &quot;podlint&quot; (previously &quot;pomcheck&quot;), which checks a Pod document for well-formedness by simply parsing it into a Pod Object Model with warnings enabled. Warnings are printed to STDERR.</p>

<pre>    $ podlint My/Module.pm
</pre>
<p>The &quot;-f&quot; option can be set to have the script attempt to fix any problems it encounters. The regenerated Pod output is printed to STDOUT.</p>

<pre>    $ podlint -f My/Module.pm &gt; newfile
</pre> <h2>METADATA</h2>
<p>This module includes support for an experimental new &quot;=meta&quot; tag. This is disabled by default but can be enabled by loading Pod::POM with the &quot;meta&quot; option.</p>

<pre>    use Pod::POM qw( meta );
</pre>
<p>Alternately, you can specify the &quot;meta&quot; option to be any true value when you instantiate a Pod::POM parser:</p>

<pre>    my $parser = Pod::POM-&gt;new( meta =&gt; 1 );
    my $pom    = $parser-&gt;parse_file($filename);
</pre>
<p>Any &quot;=meta&quot; tags in the document will be stored as metadata items in the root node of the Pod model created.</p>
<p>For example:</p>

<pre>    =meta module Foo::Bar
    =meta author Andy Wardley
</pre>
<p>You can then access these items via the <b>metadata()</b> method.</p>

<pre>    print &quot;module: &quot;, $pom-&gt;metadata('module'), &quot;\n&quot;;
    print &quot;author: &quot;, $pom-&gt;metadata('author'), &quot;\n&quot;;
</pre>
<p>or</p>

<pre>    my $metadata = $pom-&gt;metadata();
    print &quot;module: $metadata-&gt;{ module }\n&quot;;
    print &quot;author: $metadata-&gt;{ author }\n&quot;;
</pre>
<p>Please note that this is an experimental feature which is not supported by other POD processors and is therefore likely to be most incompatible. Use carefully.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@kfs.org&gt;</p>
<p>Andrew Ford &lt;A.Ford@ford-mason.co.uk&gt; (co-maintainer as of 03/2009)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>For the definitive reference on Pod, see perlpod.</p>
<p>For an overview of Pod::POM internals and details relating to subclassing of POM nodes, see Pod::POM::Node.</p>
<p>There are numerous other fine Pod modules available from CPAN which perform conversion from Pod to other formats. In many cases these are likely to be faster and quite possibly more reliable and/or complete than this module. But as far as I know, there aren't any that offer the same kind of flexibility in being able to customise the generated output. But don't take my word for it - see your local CPAN site for further details:</p>

<pre>    http://www.cpan.org/modules/by-module/Pod/
</pre>
