---
title: "Template::Declare::Tags(3)"
name: "template-declare-tags"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-declare-tags/"
description: "Template::Declare::Tags – Build and install XML Tag subroutines for Template::Declare"
---

<p>Template::Declare::Tags – Build and install XML Tag subroutines for Template::Declare</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Templates;
    use base 'Template::Declare';
    use Template::Declare::Tags 'HTML';
    template main =&gt; sub {
        link {}
        table {
            row {
                cell { "Hello, world!" }
            }
        }
        img { attr { src =&gt; 'cat.gif' } }
        img { src is 'dog.gif' }
    };</code></pre><p>Produces:</p><pre><code> &lt;link /&gt;
 &lt;table&gt;
  &lt;tr&gt;
   &lt;td&gt;Hello, world!&lt;/td&gt;
  &lt;/tr&gt;
 &lt;/table&gt;
 &lt;img src="cat.gif" /&gt;
 &lt;img src="dog.gif" /&gt;</code></pre><p>Using XUL templates with a namespace:</p><pre><code>    package MyApp::Templates;
    use base 'Template::Declare';
    use Template::Declare::Tags
        'XUL', HTML =&gt; { namespace =&gt; 'html' };
    template main =&gt; sub {
        groupbox {
            caption { attr { label =&gt; 'Colors' } }
            html::div { html::p { 'howdy!' } }
            html::br {}
        }
    };</code></pre><p>Produces:</p><pre><code> &lt;groupbox&gt;
  &lt;caption label="Colors" /&gt;
  &lt;html:div&gt;
   &lt;html:p&gt;howdy!&lt;/html:p&gt;
  &lt;/html:div&gt;
  &lt;html:br&gt;&lt;/html:br&gt;
 &lt;/groupbox&gt;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Template::Declare::Tags&quot; is used to generate templates and install subroutines for tag sets into the calling namespace.</p>
<p>You can specify the tag sets to install by providing a list of tag modules in the &quot;use&quot; statement:</p>

<pre>    use Template::Declare::Tags qw/ HTML XUL /;
</pre>
<p>By default, Template::Declare::Tags uses the tag set provided by Template::Declare::TagSet::HTML. So</p>

<pre>    use Template::Declare::Tags;
</pre>
<p>is equivalent to</p>

<pre>    use Template::Declare::Tags 'HTML';
</pre>
<p>Currently Template::Declare bundles the following tag sets: Template::Declare::TagSet::HTML, Template::Declare::TagSet::XUL, Template::Declare::TagSet::RDF, and Template::Declare::TagSet::RDF::EM.</p>
<p>You can specify your own tag set classes, as long as they subclass Template::Declare::TagSet and implement the corresponding methods (e.g. &quot;get_tag_list&quot;).</p>
<p>If you implement a custom tag set module named &quot;Template::Declare::TagSet::Foo&quot;, you can load it into a template module like so:</p>

<pre>    use Template::Declare::Tags 'Foo';
</pre>
<p>If your tag set module is not under the Template::Declare::TagSet namespace, use the &quot;from&quot; option to load it. Fore example, if you created a tag set named &quot;MyTag::Foo&quot;, then you could load it like so:</p>

<pre>    use Template::Declare::Tags Foo =&gt; { from =&gt; 'MyTag::Foo' };
</pre>
<p>XML namespaces are emulated by Perl packages. For example, to embed HTML tags within XUL using the &quot;html&quot; namespace:</p>

<pre>    package MyApp::Templates;
    use base 'Template::Declare';
    use Template::Declare::Tags 'XUL', HTML =&gt; { namespace =&gt; 'html' };
    template main =&gt; sub {
        groupbox {
            caption { attr { label =&gt; 'Colors' } }
            html::div { html::p { 'howdy!' } }
            html::br {}
        }
    };
</pre>
<p>This will output:</p>

<pre> &lt;groupbox&gt;
  &lt;caption label=&quot;Colors&quot; /&gt;
  &lt;html:div&gt;
   &lt;html:p&gt;howdy!&lt;/html:p&gt;
  &lt;/html:div&gt;
  &lt;html:br&gt;&lt;/html:br&gt;
 &lt;/groupbox&gt;
</pre>
<p>Behind the scenes, &quot;Template::Declare::Tags&quot; generates a Perl package named &quot;html&quot; and installs the HTML tag subroutines into that package. On the other hand, XUL tag subroutines are installed into the current package, namely, &quot;MyApp::Templates&quot; in the previous example.</p>
<p>There may be cases when you want to specify a different Perl package for a particular XML namespace. For instance, if the &quot;html&quot; Perl package has already been used for other purposes in your application and you don't want to install subs there and mess things up, use the &quot;package&quot; option to install them elsewhere:</p>

<pre>    package MyApp::Templates;
    use base 'Template::Declare';
    use Template::Declare::Tags 'XUL', HTML =&gt; {
        namespace =&gt; 'htm',
        package   =&gt; 'MyHtml'
    };
    template main =&gt; sub {
        groupbox {
            caption { attr { label =&gt; 'Colors' } }
            MyHtml::div { MyHtml::p { 'howdy!' } }
            MyHtml::br {}
        }
    };
</pre>
<p>This code will generate something like the following:</p>

<pre> &lt;groupbox&gt;
  &lt;caption label=&quot;Colors&quot; /&gt;
  &lt;htm:div&gt;
   &lt;htm:p&gt;howdy!&lt;/htm:p&gt;
  &lt;/htm:div&gt;
  &lt;htm:br&gt;&lt;/htm:br&gt;
 &lt;/groupbox&gt;
</pre> <h2>METHODS AND SUBROUTINES</h2> <h3>Declaring templates</h3>
<p><i>template TEMPLATENAME =&gt; sub { 'Implementation' };</i></p>

<pre>    template select_list =&gt; sub {
        my $self = shift;
        select {
            option { $_ } for @_;
        }
    };
</pre>
<p>Declares a template in the current package. The first argument to the template subroutine will always be a &quot;Template::Declare&quot; object. Subsequent arguments will be all those passed to &quot;show()&quot;. For example, to use the above example to output a select list of colors, you'd call it like so:</p>

<pre>    Template::Declare-&gt;show('select_list', qw(red yellow green purple));
</pre>
<p>You can use any URL-legal characters in the template name; &quot;Template::Declare&quot; will encode the template as a Perl subroutine and stash it where &quot;show()&quot; can find it.</p>
<p>(Did you know that you can have characters like &quot;:&quot; and &quot;/&quot; in your Perl subroutine names? The easy way to get at them is with &quot;can&quot;).</p>
<p><i>private template TEMPLATENAME =&gt; sub { 'Implementation' };</i></p>

<pre>    private template select_list =&gt; sub {
        my $self = shift;
        select {
            option { $_ } for @_;
        }
    };
</pre>
<p>Declares that a template isn't available to be called directly from client code. The resulting template can instead only be called from the package in which it's created.</p> <h3>Showing templates</h3>
<p><i>show [$template_name or </i><i>$template_coderef</i><i>], args</i></p>

<pre>    show( main =&gt; { user =&gt; 'Bob' } );
</pre>
<p>Displays templates. The first argument is the name of the template to be displayed. Any additional arguments will be passed directly to the template.</p>
<p>&quot;show&quot; can either be called with a template name or a package/object and a template. (It's both functional and OO.)</p>
<p>If called from within a Template::Declare subclass, then private templates are accessible and visible. If called from something that isn't a Template::Declare, only public templates will be visible.</p>
<p>From the outside world, users can either call &quot;Template::Declare-&gt;show()&quot;, &quot;show()&quot; exported from Template::Declare::Tags or &quot;Template::Declare::Tags::show()&quot; directly to render a publicly visible template.</p>
<p>Private templates may only be called from within the &quot;Template::Declare&quot; package.</p>
<p><i>show_page</i></p>

<pre>    show_page( main =&gt; { user =&gt; 'Bob' } );
</pre>
<p>Like &quot;show()&quot;, but does not dispatch to private templates. It's used internally by &quot;show()&quot; when when that method is called from outside a template class.</p> <h3>Attributes</h3>
<p><i>attr HASH</i></p>

<pre>    attr { src =&gt; 'logo.png' };
</pre>
<p>Specifies attributes for the element tag in which it appears. For example, to add a class and ID to an HTML paragraph:</p>

<pre>    p {
       attr {
           class =&gt; 'greeting text',
           id    =&gt; 'welcome',
       };
       'This is a welcoming paragraph';
    }
</pre>
<p><i>ATTR is VALUE</i></p>
<p>Attributes can also be specified by using &quot;is&quot;, as in</p>

<pre>    p {
       class is 'greeting text';
       id    is 'welcome';
       'This is a welcoming paragraph';
    }
</pre>
<p>A few tricks work for 'is':</p>

<pre>    http_equiv is 'foo'; # =&gt; http-equiv=&quot;foo&quot;
    xml__lang is 'foo';  # =&gt; xml:lang=&quot;foo&quot;
</pre>
<p>So double underscore replaced with colon and single underscore with dash.</p>
<p><i>with</i></p>

<pre>    with ( id =&gt; 'greeting', class =&gt; 'foo' ),
        p { 'Hello, World wide web' };
</pre>
<p>An alternative way to specify attributes for a tag, just for variation. The standard way to do the same as this example using &quot;attr&quot; is:</p>

<pre>    p { attr { id =&gt; 'greeting', class =&gt; 'foo' }
        'Hello, World wide web' };
</pre> <h3>Displaying text and raw data</h3>
<p><i>outs STUFF</i></p>

<pre>    p { outs 'Grettings &amp; welcome pyoonie hyoomon.' }
</pre>
<p>HTML-encodes its arguments and appends them to &quot;Template::Declare&quot;'s output buffer. This is similar to simply returning a string from a tag function call, but is occasionally useful when you need to output a mix of things, as in:</p>

<pre>    p { outs 'hello'; em { 'world' } }
</pre>
<p><i>outs_raw STUFF</i></p>

<pre>   p { outs_raw &quot;That's what &lt;em&gt;I'm&lt;/em&gt; talking about!' }
</pre>
<p>Appends its arguments to &quot;Template::Declare&quot;'s output buffer without HTML escaping.</p> <h3>Installing tags and wrapping stuff</h3>
<p><i>install_tag TAGNAME, TAGSET</i></p>

<pre>    install_tag video =&gt; 'Template::Declare::TagSet::HTML';
</pre>
<p>Sets up TAGNAME as a tag that can be used in user templates. TAGSET is an instance of a subclass for Template::Declare::TagSet.</p>
<p><i>smart_tag_wrapper</i></p>

<pre>    # create a tag that has access to the arguments set with L&lt;/with&gt;.
    sub sample_smart_tag (&amp;) {
        my $code = shift;
        smart_tag_wrapper {
            my %args = @_; # set using 'with'
            outs( 'keys: ' . join( ', ', sort keys %args) . &quot;\n&quot; );
            $code-&gt;();
        };
    }
    # use it
    with ( foo =&gt; 'bar', baz =&gt; 'bundy' ), sample_smart_tag {
        outs( &quot;Hello, World!\n&quot; );
    };
</pre>
<p>The output would be</p>

<pre>    keys: baz, foo
    Hello, World!
</pre>
<p>The smart tag wrapper allows you to create code that has access to the attribute arguments specified via &quot;with&quot;. It passes those arguments in to the wrapped code in @_. It also takes care of putting the output in the right place and tidying up after itself. This might be useful to change the behavior of a template based on attributes passed to &quot;with&quot;.</p>
<p><i>create_wrapper WRAPPERNAME =&gt; sub { 'Implementation' };</i></p>

<pre>    create_wrapper basics =&gt; sub {
        my $code = shift;
        html {
            head { title { 'Welcome' } };
            body { $code-&gt;() }
        }
    };
</pre>
<p>&quot;create_wrapper&quot; declares a wrapper subroutine that can be called like a tag sub, but can optionally take arguments to be passed to the wrapper sub. For example, if you wanted to wrap all of the output of a template in the usual HTML headers and footers, you can do something like this:</p>

<pre>    package MyApp::Templates;
    use Template::Declare::Tags;
    use base 'Template::Declare';
    BEGIN {
        create_wrapper wrap =&gt; sub {
            my $code = shift;
            my %params = @_;
            html {
                head { title { outs &quot;Hello, $params{user}!&quot;} };
                body {
                    $code-&gt;();
                    div { outs 'This is the end, my friend' };
                };
            }
        };
    }
    template inner =&gt; sub {
        wrap {
            h1 { outs &quot;Hello, Jesse, s'up?&quot; };
        } user =&gt; 'Jesse';
    };
</pre>
<p>Note how the &quot;wrap&quot; wrapper function is available for calling after it has been declared in a &quot;BEGIN&quot; block. Also note how you can pass arguments to the function after the closing brace (you don't need a comma there!).</p>
<p>The output from the &quot;inner&quot; template will look something like this:</p>

<pre> &lt;html&gt;
  &lt;head&gt;
   &lt;title&gt;Hello, Jesse!&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
   &lt;h1&gt;Hello, Jesse, s&amp;#39;up?&lt;/h1&gt;
   &lt;div&gt;This is the end, my friend&lt;/div&gt;
  &lt;/body&gt;
 &lt;/html&gt;
</pre> <h3>Helpers</h3>
<p><i>xml_decl HASH</i></p>

<pre>    xml_decl { 'xml', version =&gt; '1.0' };
</pre>
<p>Emits an XML declaration. For example:</p>

<pre>    xml_decl { 'xml', version =&gt; '1.0' };
    xml_decl { 'xml-stylesheet',  href =&gt; &quot;chrome://global/skin/&quot;, type =&gt; &quot;text/css&quot; };
</pre>
<p>Produces:</p>

<pre> &lt;?xml version=&quot;1.0&quot;?&gt;
 &lt;?xml-stylesheet href=&quot;chrome://global/skin/&quot; type=&quot;text/css&quot;?&gt;
</pre>
<p><i>current_template</i></p>

<pre>    my $path = current_template();
</pre>
<p>Returns the absolute path of the current template</p>
<p><i>current_base_path</i></p>

<pre>    my $path = current_base_path();
</pre>
<p>Returns the absolute base path of the current template</p>
<p><i>under</i></p>
<p>&quot;under&quot; is a helper function providing semantic sugar for the &quot;mix&quot; method of Template::Declare.</p>
<p><i>setting</i></p>
<p>&quot;setting&quot; is a helper function providing semantic sugar for the &quot;mix&quot; method of Template::Declare.</p> <h2>VARIABLES</h2>
<dl> 
<dt>@Template::Declare::Tags::EXPORT</dt> 
<dd>Holds the names of the static subroutines exported by this class. Tag subroutines generated by tag sets, however, are not included here.</dd> 
<dt>@Template::Declare::Tags::TAG_SUB_LIST</dt> 
<dd>Contains the names of the tag subroutines generated from a tag set. <p>Note that this array won't get cleared automatically before another &quot;use Template::Decalre::Tags&quot; statement.</p> <p>@Template::Declare::Tags::TagSubs is aliased to this variable for backward-compatibility.</p> </dd> 
<dt>$Template::Declare::Tags::TAG_NEST_DEPTH</dt> 
<dd>Controls the indentation of the XML tags in the final outputs. For example, you can temporarily disable a tag's indentation by the following lines of code:  <pre>    body {
        pre {
          local $Template::Declare::Tags::TAG_NEST_DEPTH = 0;
          script { attr { src =&gt; 'foo.js' } }
        }
    }
    </pre> <p>It generates</p>  <pre> &lt;body&gt;
  &lt;pre&gt;
 &lt;script src=&quot;foo.js&quot;&gt;&lt;/script&gt;
  &lt;/pre&gt;
 &lt;/body&gt;
    </pre> <p>Note that now the &quot;script&quot; tag has <i>no</i> indentation and we've got what we want. ;)</p> </dd> 
<dt>$Template::Declare::Tags::SKIP_XML_ESCAPING</dt> 
<dd>Disables XML escape postprocessing entirely. Use at your own risk.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Template::Declare::TagSet::HTML, Template::Declare::TagSet::XUL, Template::Declare.</p> <h2>AUTHORS</h2>
<p>Jesse Vincent &lt;jesse@bestpractical.com&gt;</p>
<p>Agent Zhang &lt;agentzh@yahoo.cn&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2009 Best Practical Solutions, LLC.</p>
