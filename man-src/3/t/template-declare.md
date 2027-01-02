---
title: "Template::Declare(3)"
name: "template-declare"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-declare/"
description: "Template::Declare – Perlish declarative templates"
---

<p>Template::Declare – Perlish declarative templates</p> <h2>SYNOPSIS</h2>
<p>Here's an example of basic HTML usage:</p><pre><code>    package MyApp::Templates;
    use Template::Declare::Tags; # defaults to 'HTML'
    use base 'Template::Declare';
    template simple =&gt; sub {
        html {
            head {}
            body {
                p { 'Hello, world wide web!' }
            }
        }
    };
    package main;
    use Template::Declare;
    Template::Declare-&gt;init( dispatch_to =&gt; ['MyApp::Templates'] );
    print Template::Declare-&gt;show( 'simple' );</code></pre><p>And here's the output:</p><pre><code> &lt;html&gt;
  &lt;head&gt;&lt;/head&gt;
  &lt;body&gt;
   &lt;p&gt;Hello, world wide web!
   &lt;/p&gt;
  &lt;/body&gt;
 &lt;/html&gt;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Template::Declare&quot; is a pure-Perl declarative HTML/XUL/RDF/XML templating system.</p>
<p>Yes. Another one. There are many others like it, but this one is ours.</p>
<p>A few key features and buzzwords:</p>
<ul> <li>All templates are 100% pure Perl code</li> <li>Simple declarative syntax</li> <li>No angle brackets</li> <li>&quot;Native&quot; XML namespace and declaration support</li> <li>Mixins</li> <li>Inheritance</li> <li>Delegation</li> <li>Public and private templates</li>
</ul> <h2>GLOSSARY</h2>
<dl> 
<dt>template class</dt> 
<dd>A subclass of Template::Declare in which one or more templates are defined using the &quot;template&quot; keyword, or that inherits templates from a super class.</dd> 
<dt>template</dt> 
<dd>Created with the &quot;template&quot; keyword, a template is a subroutine that uses &quot;tags&quot; to generate output.</dd> 
<dt>attribute</dt> 
<dd>An XML element attribute. For example, in &quot;&lt;img src=&quot;foo.png&quot; /&gt;&quot;, &quot;src&quot; is an attribute of the &quot;img&quot; element.</dd> 
<dt>tag</dt> 
<dd>A subroutine that generates XML element-style output. Tag subroutines execute blocks that generate the output, and can call other tags to generate a properly hierarchical structure.</dd> 
<dt>tag set</dt> 
<dd>A collection of related tags defined in a subclass of Template::Declare::TagSet for a particular purpose, and which can be imported into a template class. For example, Template::Declare::TagSet::HTML defines tags for emitting HTML elements.</dd> 
<dt>wrapper</dt> 
<dd>A subroutine that wraps the output from a template. Useful for wrapping template output in common headers and footers, for example.</dd> 
<dt>dispatch class</dt> 
<dd>A template class that has been passed to &quot;init()&quot; via the &quot;dispatch_to&quot; parameter. When show is called, only templates defined in or mixed into the dispatch classes will be executed.</dd> 
<dt>path</dt> 
<dd>The name specified for a template when it is created by the &quot;template&quot; keyword, or when a template is mixed into a template class.</dd> 
<dt>mixin</dt> 
<dd>A template mixed into a template class via &quot;mix&quot;. Mixed-in templates may be mixed in under prefix paths to distinguish them from the templates defined in the dispatch classes.</dd> 
<dt>alias</dt> 
<dd>A template aliased into a template class via &quot;alias&quot;. Aliased templates may be added under prefix paths to distinguish them from the templates defined in the dispatch classes.</dd> 
<dt>package variable</dt> 
<dd>Variables defined when mixing templates into a template class. These variables are available only to the mixed-in templates; they are not even accessible from the template class in which the templates were defined.</dd> 
<dt>helper</dt> 
<dd>A subroutine used in templates to assist in the generation of output, or in template classes to assist in the mixing-in of templates. Output helpers include &quot;outs()&quot; for rending text output and &quot;xml_decl()&quot; for rendering XML declarations. Mixin helpers include &quot;into&quot; for specifying a template class to mix into, and &quot;under&quot; for specifying a path prefix under which to mix templates.</dd>
</dl> <h2>USAGE</h2>
<p>Like other Perl templating systems, there are two parts to Template::Declare: the templates and the code that loads and executes the templates. Unlike other template systems, the templates are written in Perl classes. A simple HTML example is in the &quot;SYNOPSIS&quot;.</p> <h3>A slightly more advanced example</h3>
<p>In this example, we'll show off how to set attributes on HTML tags, how to call other templates, and how to declare a <i>private</i> template that can't be called directly. We'll also show passing arguments to templates. First, the template class:</p>

<pre>    package MyApp::Templates;
    use base 'Template::Declare';
    use Template::Declare::Tags;
    private template 'util/header' =&gt; sub {
        head {
            title { 'This is a webpage' };
            meta  {
                attr { generator =&gt; &quot;This is not your father's frontpage&quot; }
            }
        }
    };
    private template 'util/footer' =&gt; sub {
        my $self = shift;
        my $time = shift || gmtime;
        div {
            attr { id =&gt; &quot;footer&quot;};
            &quot;Page last generated at $time.&quot;
        }
    };
    template simple =&gt; sub {
        my $self = shift;
        my $user = shift || 'world wide web';
        html {
            show('util/header');
            body {
                img { src is 'hello.jpg' }
                p {
                    attr { class =&gt; 'greeting'};
                    &quot;Hello, $user!&quot;
                };
            };
            show('util/footer', 'noon');
        }
    };
</pre>
<p>A few notes on this example:</p>
<ul> <li>Since no parameter was passed to &quot;use Template::Declare::Tags&quot;, the HTML tags are imported by default.</li> <li>The &quot;private&quot; keyword indicates that a template is private. That means that it can only be executed by other templates within the template class in which it's declared. By default, &quot;Template::Declare-&gt;show&quot; will not dispatch to it.</li> <li>The two private templates have longer paths than we've seen before: &quot;util/header&quot; and &quot;util/footer&quot;. They must of course be called by their full path names. You can put any characters you like into template names, but the use of Unix filesystem-style paths is the most common (following on the example of HTML::Mason).</li> <li>The first argument to a template is a class name. This can be useful for calling methods defined in the class.</li> <li>The &quot;show&quot; sub executes another template. In this example, the &quot;simple&quot; template calls &quot;show('util/header')&quot; and &quot;show('util/footer')&quot; in order to execute those private templates in the appropriate places.</li> <li>Additional arguments to &quot;show&quot; are passed on to the template being executed. Here, &quot;show('util/footer', 'noon')&quot; is passing &quot;noon&quot; to the &quot;util/footer&quot; template, with the result that the &quot;last generated at&quot; string will display &quot;noon&quot; instead of the default &quot;gmtime&quot;.</li> <li>In the same way, note that the &quot;simple&quot; template expects an additional argument, a user name.</li> <li>In addition to using &quot;attr&quot; to declare attributes for an element, you can use &quot;is&quot;, as in  <pre>    img { src is 'hello.jpg' }
    </pre> </li>
</ul>
<p>Now for executing the template:</p>

<pre>    package main;
    use Template::Declare;
    Template::Declare-&gt;init( dispatch_to =&gt; ['MyApp::Templates'] );
    print Template::Declare-&gt;show( '/simple', 'TD user');
</pre>
<p>We've told Template::Declare to dispatch to templates defined in our template class. And note how an additional argument is passed to &quot;show()&quot;; that argument, &quot;TD user&quot;, will be passed to the &quot;simple&quot; template, where it will be used in the $user variable.</p>
<p>The output looks like this:</p>

<pre> &lt;html&gt;
  &lt;head&gt;
   &lt;title&gt;This is a webpage&lt;/title&gt;
   &lt;meta generator=&quot;This is not your father&amp;#39;s frontpage&quot; /&gt;
  &lt;/head&gt;
  &lt;body&gt;
   &lt;img src=&quot;hello.jpg&quot; /&gt;
   &lt;p class=&quot;greeting&quot;&gt;Hello, TD user!&lt;/p&gt;
  &lt;/body&gt;
  &lt;div id=&quot;footer&quot;&gt;Page last generated at Thu Sep  3 20:56:14 2009.&lt;/div&gt;
 &lt;/html&gt;
</pre>
<p>Note that the single quote in &quot;father's&quot; was quoted for you. We sanitize your output for you to help prevent cross-site scripting attacks.</p> <h3>XUL</h3>
<p>Template::Declare isn't limited to just HTML. Let's do XUL!</p>

<pre>    package MyApp::Templates;
    use base 'Template::Declare';
    use Template::Declare::Tags 'XUL';
    template main =&gt; sub {
        xml_decl { 'xml', version =&gt; '1.0' };
        xml_decl {
            'xml-stylesheet',
            href =&gt; &quot;chrome://global/skin/&quot;,
            type =&gt; &quot;text/css&quot;
        };
        groupbox {
            caption { attr { label =&gt; 'Colors' } }
            radiogroup {
                for my $id ( qw&lt; orange violet yellow &gt; ) {
                    radio {
                        attr {
                            id    =&gt; $id,
                            label =&gt; ucfirst($id),
                            $id eq 'violet' ? (selected =&gt; 'true') : ()
                        }
                    }
                } # for
            }
        }
    };
</pre>
<p>The first thing to do in a template class is to subclass Template::Declare itself. This is required so that Template::Declare always knows that it's dealing with templates. The second thing is to &quot;use Template::Declare::Tags&quot; to import the set of tag subroutines you need to generate the output you want. In this case, we've imported tags to support the creation of XUL. Other tag sets include HTML (the default), and RDF.</p>
<p>Templates are created using the &quot;template&quot; keyword:</p>

<pre>    template main =&gt; sub { ... };
</pre>
<p>The first argument is the name of the template, also known as its <i>path</i>. In this case, the template's path is &quot;main&quot; (or &quot;/main&quot;, both are allowed (to keep both PHP and HTML::Mason fans happy). The second argument is an anonymous subroutine that uses the tag subs (and any other necessary code) to generate the output for the template.</p>
<p>The tag subs imported into your class take blocks as arguments, while a number of helper subs take other arguments. For example, the &quot;xml_decl&quot; helper takes as its first argument the name of the XML declaration to be output, and then a hash of the attributes of that declaration:</p>

<pre>    xml_decl { 'xml', version =&gt; '1.0' };
</pre>
<p>Tag subs are used by simply passing a block to them that generates the output. Said block may of course execute other tag subs in order to represent the hierarchy required in your output. Here, the &quot;radiogroup&quot; tag calls the &quot;radio&quot; tag for each of three different colors:</p>

<pre>    radiogroup {
        for my $id ( qw&lt; orange violet yellow &gt; ) {
            radio {
                attr {
                    id    =&gt; $id,
                    label =&gt; ucfirst($id),
                    $id eq 'violet' ? (selected =&gt; 'true') : ()
                }
            }
        } # for
    }
</pre>
<p>Note the &quot;attr&quot; sub. This helper function is used to add attributes to the element created by the tag in which they appear. In the previous example, the &quot;id&quot;, &quot;label&quot;, and &quot;selected&quot; attributes are added to each &quot;radio&quot; output.</p>
<p>Once you've written your templates, you'll want to execute them. You do so by telling Template::Declare what template classes to dispatch to and then asking it to show you the output from a template:</p>

<pre>    package main;
    Template::Declare-&gt;init( dispatch_to =&gt; ['MyApp::Templates'] );
    print Template::Declare-&gt;show( 'main' );
</pre>
<p>The path passed to &quot;show&quot; can be either &quot;main&quot; or &lt;/main&gt;, as you prefer. In either event, the output would look like this:</p>

<pre> &lt;?xml version=&quot;1.0&quot;?&gt;
 &lt;?xml-stylesheet href=&quot;chrome://global/skin/&quot; type=&quot;text/css&quot;?&gt;
 &lt;groupbox&gt;
  &lt;caption label=&quot;Colors&quot; /&gt;
  &lt;radiogroup&gt;
   &lt;radio id=&quot;orange&quot; label=&quot;Orange&quot; /&gt;
   &lt;radio id=&quot;violet&quot; label=&quot;Violet&quot; selected=&quot;true&quot; /&gt;
   &lt;radio id=&quot;yellow&quot; label=&quot;Yellow&quot; /&gt;
  &lt;/radiogroup&gt;
 &lt;/groupbox&gt;
</pre> <h3>Postprocessing</h3>
<p>Sometimes you just want simple syntax for inline elements. The following shows how to use a postprocessor to emphasize text _like this_.</p>

<pre>    package MyApp::Templates;
    use Template::Declare::Tags;
    use base 'Template::Declare';
    template before =&gt; sub {
        h1 {
            outs &quot;Welcome to &quot;;
            em { &quot;my&quot; };
            outs &quot; site. It's &quot;;
            em { &quot;great&quot; };
            outs &quot;!&quot;;
        };
    };
    template after =&gt; sub {
        h1  { &quot;Welcome to _my_ site. It's _great_!&quot; };
        h2  { outs_raw &quot;This is _not_ emphasized.&quot; };
        img { src is '/foo/_bar_baz.png' };
    };
</pre>
<p>Here we've defined two templates in our template class, with the paths &quot;before&quot; and &quot;after&quot;. The one new thing to note is the use of the &quot;outs&quot; and &quot;outs_raw&quot; subs. &quot;outs&quot; XML-encodes its argument and outputs it. You can also just specify a string to be output within a tag call, but if you need to mix tags and plain text within a tag call, as in the &quot;before&quot; template here, you'll need to use &quot;outs&quot; to get things to output as you would expect. &quot;outs_raw&quot; is the same, except that it does no XML encoding.</p>
<p>Now let's have a look at how we use these templates with a post-processor:</p>

<pre>    package main;
    use Template::Declare;
    Template::Declare-&gt;init(
        dispatch_to   =&gt; ['MyApp::Templates'],
        postprocessor =&gt; \&amp;emphasize,
        strict        =&gt; 1,
    );
    print Template::Declare-&gt;show( 'before' );
    print Template::Declare-&gt;show( 'after'  );
    sub emphasize {
        my $text = shift;
        $text =~ s{_(.+?)_}{&lt;em&gt;$1&lt;/em&gt;}g;
        return $text;
    }
</pre>
<p>As usual, we've told Template::Declare to dispatch to our template class. A new parameter to &quot;init()&quot; is &quot;postprocessor&quot;, which is a code reference that should expect the template output as an argument. It can then transform that text however it sees fit before returning it for final output. In this example, the &quot;emphasize&quot; subroutine looks for text that's emphasized using _underscores_ and turns them into &quot;&lt;em&gt;emphasis&lt;/em&gt;&quot; HTML elements.</p>
<p>We then execute both the &quot;before&quot; and the &quot;after&quot; templates with the output ending up as:</p>

<pre> &lt;h1&gt;Welcome to
  &lt;em&gt;my&lt;/em&gt; site. It&amp;#39;s
  &lt;em&gt;great&lt;/em&gt;!&lt;/h1&gt;
 &lt;h1&gt;Welcome to &lt;em&gt;my&lt;/em&gt; site. It&amp;#39;s &lt;em&gt;great&lt;/em&gt;!&lt;/h1&gt;
 &lt;h2&gt;This is _not_ emphasized.&lt;/h2&gt;
 &lt;img src=&quot;/foo/_bar_baz.png&quot; /&gt;
</pre>
<p>The thing to note here is that text passed to &quot;outs_raw&quot; is not passed through the postprocessor, and neither are attribute values (like the &quot;img&quot;'s &quot;src&quot;).</p> <h3>Inheritance</h3>
<p>Templates are really just methods. You can subclass your template packages to override some of those methods:</p>

<pre>    package MyApp::Templates::GenericItem;
    use Template::Declare::Tags;
    use base 'Template::Declare';
    template 'list' =&gt; sub {
        my ($self, @items) = @_;
        div {
            show('item', $_) for @items;
        }
    };
    template 'item' =&gt; sub {
        my ($self, $item) = @_;
        span { $item }
    };
    package MyApp::Templates::BlogPost;
    use Template::Declare::Tags;
    use base 'MyApp::Templates::GenericItem';
    template 'item' =&gt; sub {
        my ($self, $post) = @_;
        h1  { $post-&gt;title }
        div { $post-&gt;body }
    };
</pre>
<p>Here we have two template classes; the second, &quot;MyApp::Templates::BlogPost&quot;, inherits from the first, &quot;MyApp::Templates::GenericItem&quot;. Note also that &quot;MyApp::Templates::BlogPost&quot; overrides the &quot;item&quot; template. So execute these templates:</p>

<pre>    package main;
    use Template::Declare;
    Template::Declare-&gt;init( dispatch_to =&gt; ['MyApp::Templates::GenericItem'] );
    print Template::Declare-&gt;show( 'list', 'foo', 'bar', 'baz' );
    Template::Declare-&gt;init( dispatch_to =&gt; ['MyApp::Templates::BlogPost'] );
    my $post = My::Post-&gt;new(title =&gt; 'Hello', body =&gt; 'first post');
    print Template::Declare-&gt;show( 'item', $post );
</pre>
<p>First we execute the &quot;list&quot; template in the base class, passing in some items, and then we re-&quot;init()&quot; Template::Declare and execute <i>its</i> &quot;list&quot; template with an appropriate argument. Here's the output:</p>

<pre> &lt;div&gt;
  &lt;span&gt;foo&lt;/span&gt;
  &lt;span&gt;bar&lt;/span&gt;
  &lt;span&gt;baz&lt;/span&gt;
 &lt;/div&gt;
 &lt;h1&gt;Hello&lt;/h1&gt;
 &lt;div&gt;first post&lt;/div&gt;
</pre>
<p>So the override of the &quot;list&quot; template in the subclass works as expected. For another example, see Jifty::View::Declare::CRUD.</p> <h3>Wrappers</h3>
<p>There are two levels of wrappers in Template::Declare: template wrappers and smart tag wrappers.</p>
<p><i>Template Wrappers</i></p>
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
</pre>
<p><i>Tag Wrappers</i></p>
<p>Tag wrappers are similar to template wrappers, but mainly function as syntax sugar for creating subroutines that behave just like tags but are allowed to contain arbitrary Perl code and to dispatch to other tags. To create one, simply create a named subroutine with the prototype &quot;(&amp;)&quot; so that its interface is the same as tags. Within it, use &quot;smart_tag_wrapper&quot; to do the actual execution, like so:</p>

<pre>    package My::Template;
    use Template::Declare::Tags;
    use base 'Template::Declare';
    sub myform (&amp;) {
        my $code = shift;
        smart_tag_wrapper {
            my %params = @_; # set using 'with'
            form {
                attr { %{ $params{attr} } };
                $code-&gt;();
                input { attr { type =&gt; 'submit', value =&gt; $params{value} } };
            };
        };
    }
    template edit_prefs =&gt; sub {
        with(
            attr  =&gt; { id =&gt; 'edit_prefs', action =&gt; 'edit.html' },
            value =&gt; 'Save'
        ), myform {
            label { 'Time Zone' };
            input { type is 'text'; name is 'tz' };
        };
    };
</pre>
<p>Note in the &quot;edit_prefs&quot; template that we've used &quot;with&quot; to set up parameters to be passed to the smart wrapper. &quot;smart_tag_wrapper()&quot; is the device that allows you to receive those parameters, and also handles the magic of making sure that the tags you execute within it are properly output. Here we've used &quot;myform&quot; similarly to &quot;form&quot;, only &quot;myform&quot; does something different with the &quot;with()&quot; arguments and outputs a submit element.</p>
<p>Executing this template:</p>

<pre>    Template::Declare-&gt;init( dispatch_to =&gt; ['My::Template'] );
    print Template::Declare-&gt;show('edit_prefs');
</pre>
<p>Yields this output:</p>

<pre> &lt;form action=&quot;edit.html&quot; id=&quot;edit_prefs&quot;&gt;
  &lt;label&gt;Time Zone&lt;/label&gt;
  &lt;input type=&quot;text&quot; name=&quot;tz&quot; /&gt;
  &lt;input type=&quot;submit&quot; value=&quot;Save&quot; /&gt;
 &lt;/form&gt;
</pre> <h3>Class Search Dispatching</h3>
<p>The classes passed via the &quot;dispatch_to&quot; parameter to &quot;init()&quot; specify all of the templates that can be executed by subsequent calls to &quot;show()&quot;. Template::Declare searches through these classes in order to find those templates. Thus it can be useful, when you're creating your template classes and determining which to use for particular class to &quot;show()&quot;, to have templates that override other templates. This is similar to how an operating system will search all the paths in the $PATH environment variable for a program to run, and to HTML::Mason component roots or Template::Toolkit's &quot;INCLUDE_PATH&quot; parameter.</p>
<p>For example, say you have this template class that defines a template that you'll use for displaying images on your Web site.</p>

<pre>    package MyApp::UI::Standard;
    use Template::Declare::Tags;
    use base 'Template::Declare';
    template image =&gt; sub {
        my ($self, $src, $title) = @_;
        img {
            src is $src;
            title is $title;
        };
    };
</pre>
<p>As usual, you can use it like so:</p>

<pre>    my @template_classes = 'MyApp::UI::Standard';
    Template::Declare-&gt;init( dispatch_to =&gt; \@template_classes );
    print Template::Declare-&gt;show('image', 'foo.png', 'Foo');
</pre>
<p>We're explicitly using a reference to @template_classes so that we can manage this list ourselves.</p>
<p>The output of this will be:</p>

<pre> &lt;div class=&quot;std&quot;&gt;
  &lt;img src=&quot;foo.png&quot; title=&quot;Foo&quot; /&gt;
  &lt;p class=&quot;caption&quot;&gt;&lt;/p&gt;
 &lt;/div&gt;
</pre>
<p>But say that in some sections of your site you need to have a more formal treatment of your photos. Maybe you publish photos from a wire service and need to provide an appropriate credit. You might write the template class like so:</p>

<pre>    package MyApp::UI::Formal;
    use Template::Declare::Tags;
    use base 'Template::Declare';
    template image =&gt; sub {
        my ($self, $src, $title, $credit, $caption) = @_;
        div {
            class is 'formal';
            img {
                src is $src;
                title is $title;
            };
            p {
                class is 'credit';
                outs &quot;Photo by $credit&quot;;
            };
            p {
                class is 'caption';
                outs $caption;
            };
        };
    };
</pre>
<p>This, too, will work as expected, but the useful bit comes in when you're mixing and matching template classes to pass to &quot;dispatch_to&quot; before rendering a page. Maybe you always pass &quot;MyApp::UI::Standard&quot; to &quot;dispatch_to&quot; because it has all of your standard formatting templates. But when the code realizes that a particular page needs the more formal treatment, you can prepend the formal class to the list:</p>

<pre>    unshift @template_classes, 'MyApp::UI::Formal';
    print Template::Declare-&gt;show(
        'image',
        'ap.png',
        'AP Photo',
        'Clark Kent',
        'Big news'
    );
    shift @template_classes;
</pre>
<p>In this way, the formal &quot;image&quot; template will be found first, yielding this output:</p>

<pre> &lt;div class=&quot;formal&quot;&gt;
  &lt;img src=&quot;ap.png&quot; title=&quot;AP Photo&quot; /&gt;
  &lt;p class=&quot;credit&quot;&gt;Photo by Clark Kent&lt;/p&gt;
  &lt;p class=&quot;caption&quot;&gt;Big news&lt;/p&gt;
 &lt;/div&gt;
</pre>
<p>At the end, we've shifted the formal template class off the &quot;dispatch_to&quot; list in order to restore the template classes to the default configuration, ready for the next request.</p> <h3>Template Composition</h3>
<p>There are two methods of template composition: mixins and delegation. Their interfaces are very similar, the only difference being the template invocant.</p>
<p><i>Mixins</i></p>
<p>Let's start with a mixin.</p>

<pre>    package MyApp::UtilTemplates;
    use Template::Declare::Tags;
    use base 'Template::Declare';
    template content =&gt; sub {
        my $self  = shift;
        my @paras = @_;
        h1 { $self-&gt;get_title };
        div {
            id is 'content';
            p { $_ } for @paras;
        };
    };
    package MyApp::Templates;
    use Template::Declare::Tags;
    use base 'Template::Declare';
    mix MyApp::UtilTemplates under '/util';
    sub get_title { 'Kashmir' }
    template story =&gt; sub {
        my $self = shift;
        html {
          head {
              title { &quot;My Site: &quot; . $self-&gt;get_title };
          };
          body {
              show( 'util/content' =&gt; 'first paragraph', 'second paragraph' );
          };
        };
    };
</pre>
<p>The first template class, &quot;MyApp::UtilTemplates&quot;, defines a utility template, called &quot;content&quot;, for outputting the contents of page. Note its call to &quot;$self-&gt;get_title&quot; even though it doesn't have a &quot;get_title&quot; method. This is part of the mixin's &quot;contract&quot;: it requires that the class it's mixed into have a &quot;get_title()&quot; method.</p>
<p>The second template class, &quot;MyApp::Templates&quot;, mixes &quot;MyApp::UtilTemplates&quot; into itself under the path &quot;/util&quot; and defines a &quot;get_title()&quot; method as required by the mixin. Then, its &quot;story&quot; template calls the mixed-in template as &quot;util/content&quot;, because the &quot;content&quot; template was mixed into the current template under &quot;/util&quot;. Get it?</p>
<p>Now we can use the usual template invocation:</p>

<pre>    package main;
    Template::Declare-&gt;init( dispatch_to =&gt; ['MyApp::Templates'] );
    print Template::Declare-&gt;show('story');
</pre>
<p>To appreciate our output:</p>

<pre> &lt;html&gt;
  &lt;head&gt;
   &lt;title&gt;My Site: Kashmir&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
   &lt;h1&gt;Kashmir&lt;/h1&gt;
   &lt;div id=&quot;content&quot;&gt;
    &lt;p&gt;fist paragraph&lt;/p&gt;
    &lt;p&gt;second paragraph&lt;/p&gt;
   &lt;/div&gt;
  &lt;/body&gt;
 &lt;/html&gt;
</pre>
<p>Mixins are a very useful tool for template authors to add reusable functionality to their template classes. But it's important to pay attention to the mixin contracts so that you're sure to implement the required API in your template class (here, the &quot;get_title()&quot; method).</p>
<p><i>Aliases</i></p>
<p>Aliases are very similar to mixins, but implement delegation as a composition pattern, rather than mixins. The upshot is that there is no contract provided by an aliased class: it just works. This is because the invocant is the class from which the aliases are imported, and therefore it will dispatch to methods defined in the aliased class.</p>
<p>For example, say that you wanted to output a sidebar on pages that need one (perhaps your CMS has sidebar things). We can define a template class that has a template for that:</p>

<pre>    package MyApp::UI::Stuff;
    use Template::Declare::Tags;
    use base 'Template::Declare';
    sub img_path { '/ui/css' }
    template sidebar =&gt; sub {
        my ($self, $thing) = @_;
        div {
            class is 'sidebar';
            img { src is $self-&gt;img_path . '/sidebar.png' };
            p { $_-&gt;content } for $thing-&gt;get_things;
        };
    };
</pre>
<p>Note the use of the &quot;img_path()&quot; method defined in the template class and used by the &quot;sidebar&quot; template. Now let's use it:</p>

<pre>    package MyApp::Render;
    use Template::Declare::Tags;
    use base 'Template::Declare';
    alias MyApp::UI::Stuff under '/stuff';
    template page =&gt; sub {
        my ($self, $page) = @_;
        h1 { $page-&gt;title };
        for my $thing ($page-&gt;get_things) {
            if ($thing-&gt;is('paragraph')) {
                p { $thing-&gt;content };
            } elsif ($thing-&gt;is('sidebar')) {
                show( '/stuff/sidebar' =&gt; $thing );
            }
        }
    };
</pre>
<p>Here our rendering template class has aliased &quot;MyApp::UI::Stuff&quot; under &quot;/stuff&quot;. So the &quot;page&quot; template calls &quot;show('/stuff/sidebar')&quot; to invoke the sidebar template. If we run this:</p>

<pre>    Template::Declare-&gt;init( dispatch_to =&gt; ['MyApp::Render'] );
    print Template::Declare-&gt;show( page =&gt; $page );
</pre>
<p>We get output as you might expect:</p>

<pre> &lt;h1&gt;My page title&lt;/h1&gt;
 &lt;p&gt;Page paragraph&lt;/p&gt;
 &lt;div class=&quot;sidebar&quot;&gt;
  &lt;img src=&quot;/ui/css/sidebar.png&quot; /&gt;
  &lt;p&gt;Sidebar paragraph&lt;/p&gt;
  &lt;p&gt;Another paragraph&lt;/p&gt;
 &lt;/div&gt;
</pre>
<p>Now, let's say that you have political stuff that you want to use a different image for in the sidebar. If that's the only difference, we can subclass &quot;MyApp::UI::Stuff&quot; and just override the &quot;img_path()&quot; method:</p>

<pre>    package MyApp::UI::Stuff::Politics;
    use Template::Declare::Tags;
    use base 'MyApp::UI::Stuff';
    sub img_path { '/politics/ui/css' }
</pre>
<p>Now let's mix that into a politics template class:</p>

<pre>    package MyApp::Render::Politics;
    use Template::Declare::Tags;
    use base 'Template::Declare';
    alias MyApp::UI::Stuff::Politics under '/politics';
    template page =&gt; sub {
        my ($self, $page) = @_;
        h1 { $page-&gt;title };
        for my $thing ($page-&gt;get_things) {
            if ($thing-&gt;is('paragraph')) {
                p { $thing-&gt;content };
            } elsif ($thing-&gt;is('sidebar')) {
                show( '/politics/sidebar' =&gt; $thing );
            }
        }
    };
</pre>
<p>The only difference between this template class and &quot;MyApp::Render&quot; is that it aliases &quot;MyApp::UI::Stuff::Politics&quot; under &quot;/politics&quot;, and then calls &quot;show('/politics/sidebar')&quot; in the &quot;page&quot; template. Running this template:</p>

<pre>    Template::Declare-&gt;init( dispatch_to =&gt; ['MyApp::Render::Politics'] );
    print Template::Declare-&gt;show( page =&gt; $page );
</pre>
<p>Yields output using the value of the subclass's &quot;img_path()&quot; method -- that is, the sidebar image is now <i>/politics/ui/css/sidebar.png</i> instead of <i>/ui/css/sidebar.png</i>:</p>

<pre> &lt;h1&gt;My page title&lt;/h1&gt;
 &lt;p&gt;Page paragraph&lt;/p&gt;
 &lt;div class=&quot;sidebar&quot;&gt;
  &lt;img src=&quot;/politics/ui/css/sidebar.png&quot; /&gt;
  &lt;p&gt;Sidebar paragraph&lt;/p&gt;
  &lt;p&gt;Another paragraph&lt;/p&gt;
 &lt;/div&gt;
</pre>
<p><i>Other Tricks</i></p>
<p>The delegation behavior of &quot;alias&quot; actually makes it a decent choice for template authors to mix and match libraries of template classes as appropriate, without worrying about side effects. You can even alias templates in one template class into another template class if you're not the author of that class by using the &quot;into&quot; keyword:</p>

<pre>    alias My::UI::Widgets into Your::UI::View under '/widgets';
</pre>
<p>Now the templates defined in &quot;Your::UI::View&quot; are available in &quot;My::UI::Widgets&quot; under &quot;/widgets&quot;. The &quot;mix&quot; method supports this syntax as well, though it's not necessarily recommended, given that you would not be able to fulfill any contracts unless you re-opened the class into which you mixed the templates. But in any case, authors of framework view classes might find this functionality useful for automatically aliasing template classes into a single dispatch template class.</p>
<p>Another trick is to alias or mix your templates with package variables specific to the composition. Do so via the &quot;setting&quot; keyword:</p>

<pre>    package My::Templates;
    mix Some::Mixin under '/mymix', setting { name =&gt; 'Larry' };
</pre>
<p>The templates mixed from &quot;Some::Mixin&quot; into &quot;My::Templates&quot; have package variables set for them that are accessible <i>only</i> from their mixed-in paths. For example, if you define this template in &quot;Some::Mixin&quot;:</p>

<pre>    template howdy =&gt; sub {
        my $self = shift;
        outs &quot;Howdy, &quot; . $self-&gt;package_variable('name') || 'Jesse';
    };
</pre>
<p>Then &quot;show('mymix/howdy')&quot; called on &quot;My::Templates&quot; will output &quot;Howdy, Larry&quot;, while the output from &quot;show('howdy')&quot; will output &quot;Howdy, Jesse&quot;. In other words, package variables defined for the mixed-in templates are available only to the mixins and not to the original. The same functionality exists for &quot;alias&quot; as well.</p> <h3>Indentation configuration</h3>
<p>By default, Template::Declare renders a readable XML adding end of lines and a one column indentation. This behavior could break a webpage design or add a significant amount of chars to your XML output. This could be changed by overwriting the default values. So,</p>

<pre>    $Template::Declare::Tags::TAG_INDENTATION  = 0;
    $Template::Declare::Tags::EOL              = &quot;&quot;;
    say Template::Declare-&gt;show('main');
</pre>
<p>will render</p>

<pre>    &lt;html&gt;&lt;body&gt;&lt;p&gt;hi&lt;/p&gt;&lt;/body&gt;&lt;/html&gt;
</pre> <h2>METHODS</h2> <h3>init</h3>
<p>This <i>class method</i> initializes the &quot;Template::Declare&quot; system.</p>
<dl> 
<dt>dispatch_to</dt> 
<dd>An array reference of classes to search for templates. Template::Declare will search this list of classes in order to find a template path.</dd> 
<dt>roots</dt> 
<dd><b>Deprecated.</b> Just like &quot;dispatch_to&quot;, only the classes are searched in reverse order. Maintained for backward compatibility and for the pleasure of those who want to continue using Template::Declare the way that Jesse's &quot;crack-addled brain&quot; intended.</dd> 
<dt>postprocessor</dt> 
<dd>A coderef called to postprocess the HTML or XML output of your templates. This is to alleviate using Tags for simple text markup.</dd> 
<dt>around_template</dt> 
<dd>A coderef called <b>instead</b> of rendering each template. The coderef will receive four arguments: a coderef to invoke to render the template, the template's path, an arrayref of the arguments to the template, and the coderef of the template itself. You can use this for instrumentation. For example:  <pre>    Template::Declare-&gt;init(around_template =&gt; sub {
        my ($orig, $path, $args, $code) = @_;
        my $start = time;
        $orig-&gt;();
        warn &quot;Rendering $path took &quot; . (time - $start) . &quot; seconds.&quot;;
    });
    </pre> </dd> 
<dt>strict</dt> 
<dd>Die in exceptional situations, such as when a template can't be found, rather than just warn. False by default for backward compatibility. The default may be changed in the future, so specifying the value explicitly is recommended.</dd>
</dl> <h3>show TEMPLATE_NAME</h3>
<pre>    Template::Declare-&gt;show( 'howdy', name =&gt; 'Larry' );
    my $output = Template::Declare-&gt;show('index');
</pre>
<p>Call &quot;show&quot; with a &quot;template_name&quot; and &quot;Template::Declare&quot; will render that template. Subsequent arguments will be passed to the template. Content generated by &quot;show()&quot; can be accessed via the &quot;output()&quot; method if the output method you've chosen returns content instead of outputting it directly.</p>
<p>If called in scalar context, this method will also just return the content when available.</p> <h3>Template Composition</h3>
<p>Sometimes you want to mix templates from one class into another class, or delegate template execution to a class of templates. &quot;alias()&quot; and &quot;mix()&quot; are your keys to doing so.</p>
<p><i>mix</i></p>

<pre>    mix Some::Clever::Mixin      under '/mixin';
    mix Some::Other::Mixin       under '/otmix', setting { name =&gt; 'Larry' };
    mix My::Mixin into My::View, under '/mymix';
</pre>
<p>Mixes templates from one template class into another class. When the mixed-in template is called, its invocant will be the class into which it was mixed. This type of composition is known as a &quot;mixin&quot; in object-oriented parlance. See Template Composition for extended examples and a comparison to &quot;alias&quot;.</p>
<p>The first parameter is the name of the template class to be mixed in. The &quot;under&quot; keyword tells &quot;mix&quot; where to put the templates. For example, a &quot;foo&quot; template in &quot;Some::Clever::Mixin&quot; will be mixed in as &quot;mixin/foo&quot;.</p>
<p>The &quot;setting&quot; keyword specifies package variables available only to the mixed-in copies of templates. These are available to the templates as &quot;$self-&gt;package_variable($varname)&quot;.</p>
<p>The &quot;into&quot; keyword tells &quot;mix&quot; into what class to mix the templates. Without this keyword, &quot;mix&quot; will mix them into the calling class.</p>
<p>For those who prefer a direct OO syntax for mixins, just call &quot;mix()&quot; as a method on the class to be mixed in. To replicate the above three examples without the use of the sugar:</p>

<pre>    Some::Clever::Mixin-&gt;mix( '/mixin' );
    Some::Other::Mixin-&gt;mix( '/otmix', { name =&gt; 'Larry' } );
    My::Mixin-&gt;mix( 'My::View', '/mymix' );
</pre>
<p><i>alias</i></p>

<pre>    alias Some::Clever:Templates   under '/delegate';
    alias Some::Other::Templates   under '/send_to', { name =&gt; 'Larry' };
    alias UI::Stuff into My::View, under '/mystuff';
</pre>
<p>Aliases templates from one template class into another class. When an alias called, its invocant will be the class from which it was aliased. This type of composition is known as &quot;delegation&quot; in object-oriented parlance. See Template Composition for extended examples and a comparison to &quot;mix&quot;.</p>
<p>The first parameter is the name of the template class to alias. The &quot;under&quot; keyword tells &quot;alias&quot; where to put the templates. For example, a &quot;foo&quot; template in &quot;Some::Clever::Templates&quot; will be aliased as &quot;delegate/foo&quot;.</p>
<p>The &quot;setting&quot; keyword specifies package variables available only to the aliases. These are available to the templates as &quot;$self-&gt;package_variable($varname)&quot;.</p>
<p>The &quot;into&quot; keyword tells &quot;alias&quot; into what class to alias the templates. Without this keyword, &quot;alias&quot; will alias them into the calling class.</p>
<p>For those who prefer a direct OO syntax for mixins, just call &quot;alias()&quot; as a method on the class to be mixed in. To replicate the above three examples without the use of the sugar:</p>

<pre>    Some::Clever:Templates-&gt;alias( '/delegate' );
    Some::Other::Templates-&gt;alias( '/send_to', { name =&gt; 'Larry' } );
    UI::Stuff-&gt;alias( 'My::View', '/mystuff' );
</pre>
<p><i>package_variable( VARIABLE )</i></p>

<pre>  $td-&gt;package_variable( $varname =&gt; $value );
  $value = $td-&gt;package_variable( $varname );
</pre>
<p>Returns a value set for a mixed-in template's variable, if any were specified when the template was mixed-in. See &quot;mix&quot; for details.</p>
<p><i>package_variables( VARIABLE )</i></p>

<pre>    $td-&gt;package_variables( $variables );
    $variables = $td-&gt;package_variables;
</pre>
<p>Get or set a hash reference of variables for a mixed-in template. See &quot;mix&quot; for details.</p> <h3>Templates registration and lookup</h3>
<p><i>resolve_template TEMPLATE_PATH INCLUDE_PRIVATE_TEMPLATES</i></p>

<pre>    my $code = Template::Declare-&gt;resolve_template($template);
    my $code = Template::Declare-&gt;has_template($template, 1);
</pre>
<p>Turns a template path (&quot;TEMPLATE_PATH&quot;) into a &quot;CODEREF&quot;. If the boolean &quot;INCLUDE_PRIVATE_TEMPLATES&quot; is true, resolves private templates in addition to public ones. &quot;has_template()&quot; is an alias for this method.</p>
<p>First it looks through all the valid Template::Declare classes defined via &quot;dispatch_to&quot;. For each class, it looks to see if it has a template called $template_name directly (or via a mixin).</p>
<p><i>has_template TEMPLATE_PATH INCLUDE_PRIVATE_TEMPLATES</i></p>
<p>An alias for &quot;resolve_template&quot;.</p>
<p><i>register_template( TEMPLATE_NAME, CODEREF )</i></p>

<pre>    MyApp::Templates-&gt;register_template( howdy =&gt; sub { ... } );
</pre>
<p>This method registers a template called &quot;TEMPLATE_NAME&quot; in the calling class. As you might guess, &quot;CODEREF&quot; defines the template's implementation. This method is mainly intended to be used internally, as you use the &quot;template&quot; keyword to create templates, right?</p>
<p><i>register_private_template( TEMPLATE_NAME, CODEREF )</i></p>

<pre>    MyApp::Templates-&gt;register_private_template( howdy =&gt; sub { ... } );
</pre>
<p>This method registers a private template called &quot;TEMPLATE_NAME&quot; in the calling class. As you might guess, &quot;CODEREF&quot; defines the template's implementation.</p>
<p>Private templates can't be called directly from user code but only from other templates.</p>
<p>This method is mainly intended to be used internally, as you use the &quot;private template&quot; expression to create templates, right?</p>
<p><i>buffer</i></p>
<p>Gets or sets the String::BufferStack object; this is a class method.</p>
<p>You can use it to manipulate the output from tags as they are output. It's used internally to make the tags nest correctly, and be output to the right place. We're not sure if there's ever a need for you to frob it by hand, but it does enable things like the following:</p>

<pre>    template simple =&gt; sub {
       html {
           head {}
           body {
               Template::Declare-&gt;buffer-&gt;set_filter( sub {uc shift} );
               p { 'Whee!' }
               p { 'Hello, world wide web!' }
               Template::Declare-&gt;buffer-&gt;clear_top if rand() &lt; 0.5;
           }
       }
    };
</pre>
<p>...which outputs, with equal regularity, either:</p>

<pre> &lt;html&gt;
  &lt;head&gt;&lt;/head&gt;
  &lt;body&gt;
   &lt;P&gt;WHEE!&lt;/P&gt;
   &lt;P&gt;HELLO, WORLD WIDE WEB!&lt;/P&gt;
  &lt;/body&gt;
 &lt;/html&gt;
</pre>
<p>...or:</p>

<pre> &lt;html&gt;
  &lt;head&gt;&lt;/head&gt;
  &lt;body&gt;&lt;/body&gt;
 &lt;/html&gt;
</pre>
<p>We'll leave it to you to judge whether or not that's actually useful.</p> <h3>Helpers</h3>
<p>You don't need to call any of this directly.</p>
<p><i>into</i></p>

<pre>    $class = into $class;
</pre>
<p>&quot;into&quot; is a helper method providing semantic sugar for the &quot;mix&quot; method. All it does is return the name of the class on which it was called.</p> <h3>Old, deprecated or just better to avoid</h3>
<p><i>import_templates</i></p>

<pre>    import_templates MyApp::Templates under '/something';
</pre>
<p>Like &quot;mix()&quot;, but without support for the &quot;into&quot; or &quot;setting&quot; keywords. That is, it mixes templates into the calling template class and does not support package variables for those mixins.</p>
<p><b>Deprecated</b> in favor of &quot;mix&quot;. Will be supported for a long time, but new code should use &quot;mix()&quot;.</p>
<p><i>new_buffer_frame</i></p>

<pre>    $td-&gt;new_buffer_frame;
    # same as 
    $td-&gt;buffer-&gt;push( private =&gt; 1 );
</pre>
<p>Creates a new buffer frame, using &quot;push&quot; in String::BufferStack with &quot;private&quot;.</p>
<p><b>Deprecated</b> in favor of dealing with &quot;buffer&quot; directly.</p>
<p><i>end_buffer_frame</i></p>

<pre>    my $buf = $td-&gt;end_buffer_frame;
    # same as
    my $buf = $td-&gt;buffer-&gt;pop;
</pre>
<p>Deletes and returns the topmost buffer, using &quot;pop&quot; in String::BufferStack.</p>
<p><b>Deprecated</b> in favor of dealing with &quot;buffer&quot; directly.</p>
<p><i>path_for </i><i>$template</i><i></i></p>

<pre>    my $path = Template::Declare-&gt;path_for('index');
</pre>
<p>Returns the path for the template name to be used for show, adjusted with paths used in &quot;mix&quot;. Note that this will only work for the last class into which you imported the template. This method is, therefore, deprecated.</p> <h2>PITFALLS</h2>
<p>We're reusing the perl interpreter for our templating language, but Perl was not designed specifically for our purpose here. Here are some known pitfalls while you're scripting your templates with this module.</p>
<ul> <li>It's quite common to see tag sub calling statements without trailing semi-colons right after &quot;}&quot;. For instance,  <pre>    template foo =&gt; sub {
        p {
            a { attr { src =&gt; '1.png' } }
            a { attr { src =&gt; '2.png' } }
            a { attr { src =&gt; '3.png' } }
        }
    };
    </pre> <p>is equivalent to</p>  <pre>    template foo =&gt; sub {
        p {
            a { attr { src =&gt; '1.png' } };
            a { attr { src =&gt; '2.png' } };
            a { attr { src =&gt; '3.png' } };
        };
    };
    </pre> <p>But &quot;xml_decl&quot; is a notable exception. Please always put a trailing semicolon after &quot;xml_decl { ... }&quot;, or you'll mess up the order of output.</p> </li> <li>Another place that requires trailing semicolon is the statements before a Perl looping statement, an &quot;if&quot; statement, or a &quot;show&quot; call. For example:  <pre>    p { &quot;My links:&quot; };
    for (@links) {
        with ( src =&gt; $_ ), a {}
    }
    </pre> <p>The &quot;;&quot; after &quot; p { ... } &quot; is required here, or Perl will complain about syntax errors.</p> <p>Another example is</p>  <pre>    h1 { 'heading' };  # this trailing semicolon is mandatory
    show 'tag_tag'
    </pre> </li> <li>The &quot;is&quot; syntax for declaring tag attributes also requires a trailing semicolon, unless it is the only statement in a block. For example,  <pre>    p { class is 'item'; id is 'item1'; outs &quot;This is an item&quot; }
    img { src is 'cat.gif' }
    </pre> </li> <li>Literal strings that have tag siblings won't be captured. So the following template  <pre>    p { 'hello'; em { 'world' } }
    </pre> <p>produces</p>  <pre> &lt;p&gt;
  &lt;em&gt;world&lt;/em&gt;
 &lt;/p&gt;
    </pre> <p>instead of the desired output</p>  <pre> &lt;p&gt;
  hello
  &lt;em&gt;world&lt;/em&gt;
 &lt;/p&gt;
    </pre> <p>You can use &quot;outs&quot; here to solve this problem:</p>  <pre>    p { outs 'hello'; em { 'world' } }
    </pre> <p>Note you can always get rid of &quot;outs&quot; if the string literal is the only element of the containing block:</p>  <pre>    p { 'hello, world!' }
    </pre> </li> <li>Look out! If the if block is the last block/statement and the condition part is evaluated to be 0:  <pre>    p { if ( 0 ) { } }
    </pre> <p>produces</p>  <pre> &lt;p&gt;0&lt;/p&gt;
    </pre> <p>instead of the more intuitive output:</p>  <pre> &lt;p&gt;&lt;/p&gt;
    </pre> <p>This is because &quot;if ( 0 )&quot; is the last expression, so 0 is returned as the value of the whole block, which is used as the content of &lt;p&gt; tag.</p> <p>To get rid of this, just put an empty string at the end so it returns empty string as the content instead of 0:</p>  <pre>    p { if ( 0 ) { } '' }
    </pre> </li>
</ul> <h2>BUGS</h2>
<p>Crawling all over, baby. Be very, very careful. This code is so cutting edge, it can only be fashioned from carbon nanotubes. But we're already using this thing in production :) Make sure you have read the &quot;PITFALLS&quot; section above :)</p>
<p>Some specific bugs and design flaws that we'd love to see fixed.</p>
<dl> 
<dt>Output isn't streamy.</dt> 

</dl>
<p>If you run into bugs or misfeatures, please report them to &quot;bug-template-declare@rt.cpan.org&quot;.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Template::Declare::Tags</dt> 
 
<dt>Template::Declare::TagSet</dt> 
 
<dt>Template::Declare::TagSet::HTML</dt> 
 
<dt>Template::Declare::TagSet::XUL</dt> 
 
<dt>Jifty</dt> 

</dl> <h2>AUTHOR</h2>
<p>Jesse Vincent &lt;jesse@bestpractical.com&gt;</p> <h2>LICENSE</h2>
<p>Template::Declare is Copyright 2006-2010 Best Practical Solutions, LLC.</p>
<p>Template::Declare is distributed under the same terms as Perl itself.</p>
