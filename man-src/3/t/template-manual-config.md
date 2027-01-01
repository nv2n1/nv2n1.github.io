---
title: "Template::Manual::Config(3)"
name: "template-manual-config"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-manual-config/"
description: "Template::Manual::Config – Configuration options"
---

<p>Template::Manual::Config – Configuration options</p> <h2>Template Style and Parsing Options</h2> <h3>ENCODING</h3>
<p>The &quot;ENCODING&quot; option specifies the template files' character encoding:</p>

<pre>    my $template = Template-&gt;new({
        ENCODING =&gt; 'utf8',
    });
</pre>
<p>A template which starts with a Unicode byte order mark (BOM) will have its encoding detected automatically.</p> <h3>START_TAG, END_TAG</h3>
<p>The &quot;START_TAG&quot; and &quot;END_TAG&quot; options are used to specify character sequences or regular expressions that mark the start and end of inline template directives. The default values for &quot;START_TAG&quot; and &quot;END_TAG&quot; are '&quot;[%&quot;' and '&quot;%]&quot;' respectively, giving us the familiar directive style:</p>

<pre>    [% example %]
</pre>
<p>Any Perl regex characters can be used and therefore should be escaped (or use the Perl &quot;quotemeta&quot; function) if they are intended to represent literal characters.</p>

<pre>    my $template = Template-&gt;new({
        START_TAG =&gt; quotemeta('&lt;+'),
        END_TAG   =&gt; quotemeta('+&gt;'),
    });
</pre>
<p>Example:</p>

<pre>    &lt;+ INCLUDE foobar +&gt;
</pre>
<p>The &quot;TAGS&quot; directive can also be used to set the &quot;START_TAG&quot; and &quot;END_TAG&quot; values on a per-template file basis.</p>

<pre>    [% TAGS &lt;+ +&gt; %]
</pre> <h3>OUTLINE_TAG</h3>
<p>The &quot;OUTLINE_TAG&quot; option can be used to enable single-line &quot;outline&quot; directives.</p>

<pre>    my $template = Template-&gt;new({
        OUTLINE_TAG =&gt; '%%',
    });
</pre>
<p>This allows you to use both inline and outline tags like so:</p>

<pre>    %% IF user
    Hello [% user.name %]
    %% END
</pre>
<p>The &quot;OUTLINE_TAG&quot; string (or regex) must appear at the start of a line. The directive continues until the end of the line. The newline character at the end of the line is considered to be the invisible end-of-directive marker and is removed.</p> <h3>TAG_STYLE</h3>
<p>The &quot;TAG_STYLE&quot; option can be used to set both &quot;START_TAG&quot; and &quot;END_TAG&quot; according to pre-defined tag styles.</p>

<pre>    my $template = Template-&gt;new({
        TAG_STYLE =&gt; 'star',
    });
</pre>
<p>Available styles are:</p>

<pre>    template    [% ... %]               (default)
    template1   [% ... %] or %% ... %%  (TT version 1)
    metatext    %% ... %%               (Text::MetaText)
    star        [* ... *]               (TT alternate)
    php         &lt;? ... ?&gt;               (PHP)
    asp         &lt;% ... %&gt;               (ASP)
    mason       &lt;% ...  &gt;               (HTML::Mason)
    html        &lt;!-- ... --&gt;            (HTML comments)
</pre>
<p>The &quot;outline&quot; style uses the default markers for &quot;START_TAG&quot; and &quot;END_TAG&quot; (&quot;[%&quot; and &quot;%]&quot; respectively) and additionally defines &quot;OUTLINE_TAG&quot; to be &quot;%%&quot;.</p>

<pre>    my $template = Template-&gt;new({
        TAG_STYLE =&gt; 'outline',
    });
</pre>
<p>This allows you to use both inline and outline tags like so:</p>

<pre>    %% IF user
    Hello [% user.name %]
    %% END
</pre>
<p>Any values specified for &quot;START_TAG&quot;, &quot;END_TAG&quot; and/or &quot;OUTLINE_TAG&quot; will override those defined by a &quot;TAG_STYLE&quot;.</p>
<p>The &quot;TAGS&quot; directive may also be used to set a &quot;TAG_STYLE&quot;</p>

<pre>    [% TAGS html %]
    &lt;!-- INCLUDE header --&gt;
</pre> <h3>PRE_CHOMP, POST_CHOMP</h3>
<p>Anything outside a directive tag is considered plain text and is generally passed through unaltered (but see the INTERPOLATE option). This includes all whitespace and newlines characters surrounding directive tags. Directives that don't generate any output will leave gaps in the output document.</p>
<p>Example:</p>

<pre>    Foo
    [% a = 10 %]
    Bar
</pre>
<p>Output:</p>

<pre>    Foo
    Bar
</pre>
<p>The &quot;PRE_CHOMP&quot; and &quot;POST_CHOMP&quot; options can help to clean up some of this extraneous whitespace. Both are disabled by default.</p>

<pre>    my $template = Template-&gt;new({
        PRE_CHOMP  =&gt; 1,
        POST_CHOMP =&gt; 1,
    });
</pre>
<p>With &quot;PRE_CHOMP&quot; set to 1, the newline and whitespace preceding a directive at the start of a line will be deleted. This has the effect of concatenating a line that starts with a directive onto the end of the previous line.</p>

<pre>        Foo &lt;----------.
                       |
    ,---(PRE_CHOMP)----'
    |
    `-- [% a = 10 %] --.
                       |
    ,---(POST_CHOMP)---'
    |
    `-&gt; Bar
</pre>
<p>With &quot;POST_CHOMP&quot; set to 1, any whitespace after a directive up to and including the newline will be deleted. This has the effect of joining a line that ends with a directive onto the start of the next line.</p>
<p>If &quot;PRE_CHOMP&quot; or &quot;POST_CHOMP&quot; is set to 2, all whitespace including any number of newline will be removed and replaced with a single space. This is useful for HTML, where (usually) a contiguous block of whitespace is rendered the same as a single space.</p>
<p>With &quot;PRE_CHOMP&quot; or &quot;POST_CHOMP&quot; set to 3, all adjacent whitespace (including newlines) will be removed entirely.</p>
<p>These values are defined as &quot;CHOMP_NONE&quot;, &quot;CHOMP_ONE&quot;, &quot;CHOMP_COLLAPSE&quot; and &quot;CHOMP_GREEDY&quot; constants in the Template::Constants module. &quot;CHOMP_ALL&quot; is also defined as an alias for &quot;CHOMP_ONE&quot; to provide backwards compatibility with earlier version of the Template Toolkit.</p>
<p>Additionally the chomp tag modifiers listed below may also be used for the &quot;PRE_CHOMP&quot; and &quot;POST_CHOMP&quot; configuration.</p>

<pre>     my $template = Template-&gt;new({
        PRE_CHOMP  =&gt; '~',
        POST_CHOMP =&gt; '-',
     });
</pre>
<p>&quot;PRE_CHOMP&quot; and &quot;POST_CHOMP&quot; can be activated for individual directives by placing a '&quot;-&quot;' immediately at the start and/or end of the directive.</p>

<pre>    [% FOREACH user IN userlist %]
       [%- user -%]
    [% END %]
</pre>
<p>This has the same effect as &quot;CHOMP_ONE&quot; in removing all whitespace before or after the directive up to and including the newline. The template will be processed as if written:</p>

<pre>    [% FOREACH user IN userlist %][% user %][% END %]
</pre>
<p>To remove all whitespace including any number of newlines, use the ('&quot;~&quot;') tilde character instead.</p>

<pre>    [% FOREACH user IN userlist %]
       [%~ user ~%]
    [% END %]
</pre>
<p>To collapse all whitespace to a single space, use the '&quot;=&quot;' equals sign character.</p>

<pre>    [% FOREACH user IN userlist %]
       [%= user =%]
    [% END %]
</pre>
<p>Here the template is processed as if written:</p>

<pre>    [% FOREACH user IN userlist %] [% user %] [% END %]
</pre>
<p>If you have &quot;PRE_CHOMP&quot; or &quot;POST_CHOMP&quot; set as configuration options then you can use the '&quot;+&quot;' plus sign to disable any chomping options (i.e. leave the whitespace intact) on a per-directive basis.</p>

<pre>    [% FOREACH user IN userlist %]
    User: [% user +%]
    [% END %]
</pre>
<p>With &quot;POST_CHOMP&quot; set to &quot;CHOMP_ONE&quot;, the above example would be parsed as if written:</p>

<pre>    [% FOREACH user IN userlist %]User: [% user %]
    [% END %]
</pre>
<p>For reference, the &quot;PRE_CHOMP&quot; and &quot;POST_CHOMP&quot; configuration options may be set to any of the following:</p>

<pre>     Constant      Value   Tag Modifier
     ----------------------------------
     CHOMP_NONE      0          +
     CHOMP_ONE       1          -
     CHOMP_COLLAPSE  2          =
     CHOMP_GREEDY    3          ~
</pre> <h3>TRIM</h3>
<p>The &quot;TRIM&quot; option can be set to have any leading and trailing whitespace automatically removed from the output of all template files and &quot;BLOCK&quot;s.</p>
<p>By example, the following &quot;BLOCK&quot; definition</p>

<pre>    [% BLOCK foo %]
    Line 1 of foo
    [% END %]
</pre>
<p>will be processed is as &quot;&quot;\nLine 1 of foo\n&quot;&quot;. When &quot;INCLUDE&quot;d, the surrounding newlines will also be introduced.</p>

<pre>    before
    [% INCLUDE foo %]
    after
</pre>
<p>Generated output:</p>

<pre>    before
    Line 1 of foo
    after
</pre>
<p>With the &quot;TRIM&quot; option set to any true value, the leading and trailing newlines (which count as whitespace) will be removed from the output of the &quot;BLOCK&quot;.</p>

<pre>    before
    Line 1 of foo
    after
</pre>
<p>The &quot;TRIM&quot; option is disabled (0) by default.</p> <h3>INTERPOLATE</h3>
<p>The &quot;INTERPOLATE&quot; flag, when set to any true value will cause variable references in plain text (i.e. not surrounded by &quot;START_TAG&quot; and &quot;END_TAG&quot;) to be recognised and interpolated accordingly.</p>

<pre>    my $template = Template-&gt;new({
        INTERPOLATE =&gt; 1,
    });
</pre>
<p>Variables should be prefixed by a '&quot;$&quot;' dollar sign to identify them. Curly braces '&quot;{&quot;' and '&quot;}&quot;' can be used in the familiar Perl/shell style to explicitly scope the variable name where required.</p>

<pre>    # INTERPOLATE =&gt; 0
    &lt;a href=&quot;http://[% server %]/[% help %]&quot;&gt;
    &lt;img src=&quot;[% images %]/help.gif&quot;&gt;&lt;/a&gt;
    [% myorg.name %]
    # INTERPOLATE =&gt; 1
    &lt;a href=&quot;http://$server/$help&quot;&gt;
    &lt;img src=&quot;$images/help.gif&quot;&gt;&lt;/a&gt;
    $myorg.name
    # explicit scoping with {  }
    &lt;img src=&quot;$images/${icon.next}.gif&quot;&gt;
</pre>
<p>Note that a limitation in Perl's regex engine restricts the maximum length of an interpolated template to around 32 kilobytes or possibly less. Files that exceed this limit in size will typically cause Perl to dump core with a segmentation fault. If you routinely process templates of this size then you should disable &quot;INTERPOLATE&quot; or split the templates in several smaller files or blocks which can then be joined backed together via &quot;PROCESS&quot; or &quot;INCLUDE&quot;.</p> <h3>ANYCASE</h3>
<p>By default, directive keywords should be expressed in UPPER CASE. The &quot;ANYCASE&quot; option can be set to allow directive keywords to be specified in any case.</p>

<pre>    # ANYCASE =&gt; 0 (default)
    [% INCLUDE foobar %]        # OK
    [% include foobar %]        # ERROR
    [% include = 10   %]        # OK, 'include' is a variable
    # ANYCASE =&gt; 1
    [% INCLUDE foobar %]        # OK
    [% include foobar %]        # OK
    [% include = 10   %]        # ERROR, 'include' is reserved word
</pre>
<p>One side-effect of enabling &quot;ANYCASE&quot; is that you cannot use a variable of the same name as a reserved word, regardless of case. The reserved words are currently:</p>

<pre>    GET CALL SET DEFAULT INSERT INCLUDE PROCESS WRAPPER
    IF UNLESS ELSE ELSIF FOR FOREACH WHILE SWITCH CASE
    USE PLUGIN FILTER MACRO PERL RAWPERL BLOCK META
    TRY THROW CATCH FINAL NEXT LAST BREAK RETURN STOP
    CLEAR TO STEP AND OR NOT MOD DIV END
</pre>
<p>The only lower case reserved words that cannot be used for variables, regardless of the &quot;ANYCASE&quot; option, are the operators:</p>

<pre>    and or not mod div
</pre> <h2>Template Files and Blocks</h2> <h3>INCLUDE_PATH</h3>
<p>The &quot;INCLUDE_PATH&quot; is used to specify one or more directories in which template files are located. When a template is requested that isn't defined locally as a &quot;BLOCK&quot;, each of the &quot;INCLUDE_PATH&quot; directories is searched in turn to locate the template file. Multiple directories can be specified as a reference to a list or as a single string where each directory is delimited by the '&quot;:&quot;' colon character.</p>

<pre>    my $template = Template-&gt;new({
        INCLUDE_PATH =&gt; '/usr/local/templates',
    });
    my $template = Template-&gt;new({
        INCLUDE_PATH =&gt; '/usr/local/templates:/tmp/my/templates',
    });
    my $template = Template-&gt;new({
        INCLUDE_PATH =&gt; [ '/usr/local/templates',
                          '/tmp/my/templates' ],
    });
</pre>
<p>On Win32 systems, a little extra magic is invoked, ignoring delimiters that have '&quot;:&quot;' colon followed by a '&quot;/&quot;' slash or '&quot;\&quot;' blackslash. This avoids confusion when using directory names like '&quot;C:\Blah Blah&quot;'.</p>
<p>When specified as a list, the &quot;INCLUDE_PATH&quot; path can contain elements which dynamically generate a list of &quot;INCLUDE_PATH&quot; directories. These generator elements can be specified as a reference to a subroutine or an object which implements a paths() method.</p>

<pre>    my $template = Template-&gt;new({
        INCLUDE_PATH =&gt; [ '/usr/local/templates',
                          \&amp;incpath_generator,
                          My::IncPath::Generator-&gt;new( ... ) ],
    });
</pre>
<p>Each time a template is requested and the &quot;INCLUDE_PATH&quot; examined, the subroutine or object method will be called. A reference to a list of directories should be returned. Generator subroutines should report errors using die(). Generator objects should return undef and make an error available via its error() method.</p>
<p>For example:</p>

<pre>    sub incpath_generator {
        # ...some code...
        if ($all_is_well) {
            return \@list_of_directories;
        }
        else {
            die &quot;cannot generate INCLUDE_PATH...\n&quot;;
        }
    }
</pre>
<p>or:</p>

<pre>    package My::IncPath::Generator;
    # Template::Base (or Class::Base) provides error() method
    use Template::Base;
    use base qw( Template::Base );
    sub paths {
        my $self = shift;
        # ...some code...
        if ($all_is_well) {
            return \@list_of_directories;
        }
        else {
            return $self-&gt;error(&quot;cannot generate INCLUDE_PATH...\n&quot;);
        }
    }
    1;
</pre> <h3>DELIMITER</h3>
<p>Used to provide an alternative delimiter character sequence for separating paths specified in the &quot;INCLUDE_PATH&quot;. The default value for &quot;DELIMITER&quot; is the '&quot;:&quot;' colon character.</p>

<pre>    my $template = Template-&gt;new({
        DELIMITER    =&gt; '; ',
        INCLUDE_PATH =&gt; 'C:/HERE/NOW; D:/THERE/THEN',
    });
</pre>
<p>On Win32 systems, the default delimiter is a little more intelligent, splitting paths only on '&quot;:&quot;' colon characters that aren't followed by a '&quot;/&quot;' slash character. This means that the following should work as planned, splitting the &quot;INCLUDE_PATH&quot; into 2 separate directories, &quot;C:/foo&quot; and &quot;C:/bar&quot;.</p>

<pre>    # on Win32 only
    my $template = Template-&gt;new({
        INCLUDE_PATH =&gt; 'C:/Foo:C:/Bar'
    });
</pre>
<p>However, if you're using Win32 then it's recommended that you explicitly set the &quot;DELIMITER&quot; character to something else (e.g. '&quot;;&quot;' semicolon) rather than rely on this subtle magic.</p> <h3>ABSOLUTE</h3>
<p>The &quot;ABSOLUTE&quot; flag is used to indicate if templates specified with absolute filenames (e.g. '&quot;/foo/bar&quot;') should be processed. It is disabled by default and any attempt to load a template by such a name will cause a '&quot;file&quot;' exception to be raised.</p>

<pre>    my $template = Template-&gt;new({
        ABSOLUTE =&gt; 1,
    });
    # this is why it's disabled by default
    [% INSERT /etc/passwd %]
</pre>
<p>On Win32 systems, the regular expression for matching absolute pathnames is tweaked slightly to also detect filenames that start with a driver letter and colon, such as:</p>

<pre>    C:/Foo/Bar
</pre> <h3>RELATIVE</h3>
<p>The &quot;RELATIVE&quot; flag is used to indicate if templates specified with filenames relative to the current directory (e.g. '&quot;./foo/bar&quot;' or '&quot;../../some/where/else&quot;') should be loaded. It is also disabled by default, and will raise a '&quot;file&quot;' error if such template names are encountered.</p>

<pre>    my $template = Template-&gt;new({
        RELATIVE =&gt; 1,
    });
    [% INCLUDE ../logs/error.log %]
</pre> <h3>DEFAULT</h3>
<p>The &quot;DEFAULT&quot; option can be used to specify a default template which should be used whenever a specified template can't be found in the &quot;INCLUDE_PATH&quot;.</p>

<pre>    my $template = Template-&gt;new({
        DEFAULT =&gt; 'notfound.html',
    });
</pre>
<p>If a non-existent template is requested through the Template <b>process()</b> method, or by an &quot;INCLUDE&quot;, &quot;PROCESS&quot; or &quot;WRAPPER&quot; directive, then the &quot;DEFAULT&quot; template will instead be processed, if defined. Note that the &quot;DEFAULT&quot; template is not used when templates are specified with absolute or relative filenames, or as a reference to a input file handle or text string.</p> <h3>BLOCKS</h3>
<p>The &quot;BLOCKS&quot; option can be used to pre-define a default set of template blocks. These should be specified as a reference to a hash array mapping template names to template text, subroutines or Template::Document objects.</p>

<pre>    my $template = Template-&gt;new({
        BLOCKS =&gt; {
            header  =&gt; 'The Header.  [% title %]',
            footer  =&gt; sub { return $some_output_text },
            another =&gt; Template::Document-&gt;new({ ... }),
        },
    });
</pre> <h3>VIEWS</h3>
<p>The VIEWS option can be used to define one or more Template::View objects. They can be specified as a reference to a hash array or list reference.</p>

<pre>    my $template = Template-&gt;new({
        VIEWS =&gt; {
            my_view =&gt; { prefix =&gt; 'my_templates/' },
        },
    });
</pre>
<p>Be aware of the fact that Perl's hash array are unordered, so if you want to specify multiple views of which one or more are based on other views, then you should use a list reference to preserve the order of definition.</p>

<pre>    my $template = Template-&gt;new({
        VIEWS =&gt; [
            bottom =&gt; { prefix =&gt; 'bottom/' },
            middle =&gt; { prefix =&gt; 'middle/', base =&gt; 'bottom' },
            top    =&gt; { prefix =&gt; 'top/',    base =&gt; 'middle' },
        ],
    });
</pre> <h3>AUTO_RESET</h3>
<p>The &quot;AUTO_RESET&quot; option is set by default and causes the local &quot;BLOCKS&quot; cache for the Template::Context object to be reset on each call to the Template <b>process()</b> method. This ensures that any &quot;BLOCK&quot;s defined within a template will only persist until that template is finished processing. This prevents &quot;BLOCK&quot;s defined in one processing request from interfering with other independent requests subsequently processed by the same context object.</p>
<p>The &quot;BLOCKS&quot; item may be used to specify a default set of block definitions for the Template::Context object. Subsequent &quot;BLOCK&quot; definitions in templates will over-ride these but they will be reinstated on each reset if &quot;AUTO_RESET&quot; is enabled (default), or if the Template::Context <b>reset()</b> method is called.</p> <h3>RECURSION</h3>
<p>The template processor will raise a file exception if it detects direct or indirect recursion into a template. Setting this option to any true value will allow templates to include each other recursively.</p> <h3>EXPOSE_BLOCKS</h3>
<p>The &quot;EXPOSE_BLOCKS&quot; option is unset by default and will make &quot;BLOCK&quot;s in templates visible as pseudo-files under the &quot;template name&quot; virtual directory.</p>
<p>This enables the fragment pattern &lt;https://htmx.org/essays/template-fragments/&gt;, allowing partial rendering of a template, or rendering of a named section of a template.</p>
<p>Given the following template file (named <i>index.html</i>)</p>

<pre>        &lt;html&gt;
                [% BLOCK frag %]
                        [% DEFAULT text=&quot;hello world&quot; %]
                        &lt;div&gt;[% text | html %]&lt;/div&gt;
                [% END %]
                [% PROCESS frag %]
                [% PROCESS frag text=&quot;foo is the new bar&quot; %]
        &lt;/html&gt;
</pre>
<p>when processed as <i>index.html</i> will output the 2 &quot;div&quot;s wrapped in &quot;html&quot; tags, but when processed as <i>index.html/frag</i>, will output only the &quot;div&quot; from the <i>frag</i> &quot;BLOCK&quot;.</p> <h2>Template Variables</h2> <h3>VARIABLES</h3>
<p>The &quot;VARIABLES&quot; option (or &quot;PRE_DEFINE&quot; - they're equivalent) can be used to specify a hash array of template variables that should be used to pre-initialise the stash when it is created. These items are ignored if the &quot;STASH&quot; item is defined.</p>

<pre>    my $template = Template-&gt;new({
        VARIABLES =&gt; {
            title   =&gt; 'A Demo Page',
            author  =&gt; 'Joe Random Hacker',
            version =&gt; 3.14,
        },
    };
</pre>
<p>or</p>

<pre>    my $template = Template-&gt;new({
        PRE_DEFINE =&gt; {
            title   =&gt; 'A Demo Page',
            author  =&gt; 'Joe Random Hacker',
            version =&gt; 3.14,
        },
    };
</pre> <h3>CONSTANTS</h3>
<p>The &quot;CONSTANTS&quot; option can be used to specify a hash array of template variables that are compile-time constants. These variables are resolved once when the template is compiled, and thus don't require further resolution at runtime. This results in significantly faster processing of the compiled templates and can be used for variables that don't change from one request to the next.</p>

<pre>    my $template = Template-&gt;new({
        CONSTANTS =&gt; {
            title   =&gt; 'A Demo Page',
            author  =&gt; 'Joe Random Hacker',
            version =&gt; 3.14,
        },
    };
</pre> <h3>CONSTANT_NAMESPACE</h3>
<p>Constant variables are accessed via the &quot;constants&quot; namespace by default.</p>

<pre>    [% constants.title %]
</pre>
<p>The &quot;CONSTANTS_NAMESPACE&quot; option can be set to specify an alternate namespace.</p>

<pre>    my $template = Template-&gt;new({
        CONSTANTS =&gt; {
            title   =&gt; 'A Demo Page',
            # ...etc...
        },
        CONSTANTS_NAMESPACE =&gt; 'const',
    };
</pre>
<p>In this case the constants would then be accessed as:</p>

<pre>    [% const.title %]
</pre> <h3>NAMESPACE</h3>
<p>The constant folding mechanism described above is an example of a namespace handler. Namespace handlers can be defined to provide alternate parsing mechanisms for variables in different namespaces.</p>
<p>Under the hood, the Template module converts a constructor configuration such as:</p>

<pre>    my $template = Template-&gt;new({
        CONSTANTS =&gt; {
            title   =&gt; 'A Demo Page',
            # ...etc...
        },
        CONSTANTS_NAMESPACE =&gt; 'const',
    };
</pre>
<p>into one like:</p>

<pre>    my $template = Template-&gt;new({
        NAMESPACE =&gt; {
            const =&gt; Template:::Namespace::Constants-&gt;new({
                title   =&gt; 'A Demo Page',
                # ...etc...
            }),
        },
    };
</pre>
<p>You can use this mechanism to define multiple constant namespaces, or to install custom handlers of your own.</p>

<pre>    my $template = Template-&gt;new({
        NAMESPACE =&gt; {
            site =&gt; Template:::Namespace::Constants-&gt;new({
                title   =&gt; &quot;Wardley's Widgets&quot;,
                version =&gt; 2.718,
            }),
            author =&gt; Template:::Namespace::Constants-&gt;new({
                name  =&gt; 'Andy Wardley',
                email =&gt; 'abw@andywardley.com',
            }),
            voodoo =&gt; My::Namespace::Handler-&gt;new( ... ),
        },
    };
</pre>
<p>Now you have two constant namespaces, for example:</p>

<pre>    [% site.title %]
    [% author.name %]
</pre>
<p>as well as your own custom namespace handler installed for the 'voodoo' namespace.</p>

<pre>    [% voodoo.magic %]
</pre>
<p>See Template::Namespace::Constants for an example of what a namespace handler looks like on the inside.</p> <h2>Template Processing Options</h2>
<p>The following options are used to specify any additional templates that should be processed before, after, around or instead of the template passed as the first argument to the Template <b>process()</b> method. These options can be perform various useful tasks such as adding standard headers or footers to all pages, wrapping page output in other templates, pre-defining variables or performing initialisation or cleanup tasks, automatically generating page summary information, navigation elements, and so on.</p>
<p>The task of processing the template is delegated internally to the Template::Service module which, unsurprisingly, also has a <b>process()</b> method. Any templates defined by the &quot;PRE_PROCESS&quot; option are processed first and any output generated is added to the output buffer. Then the main template is processed, or if one or more &quot;PROCESS&quot; templates are defined then they are instead processed in turn. In this case, one of the &quot;PROCESS&quot; templates is responsible for processing the main template, by a directive such as:</p>

<pre>    [% PROCESS $template %]
</pre>
<p>The output of processing the main template or the &quot;PROCESS&quot; template(s) is then wrapped in any &quot;WRAPPER&quot; templates, if defined. &quot;WRAPPER&quot; templates don't need to worry about explicitly processing the template because it will have been done for them already. Instead &quot;WRAPPER&quot; templates access the content they are wrapping via the &quot;content&quot; variable.</p>

<pre>    wrapper before
    [% content %]
    wrapper after
</pre>
<p>This output generated from processing the main template, and/or any &quot;PROCESS&quot; or &quot;WRAPPER&quot; templates is added to the output buffer. Finally, any &quot;POST_PROCESS&quot; templates are processed and their output is also added to the output buffer which is then returned.</p>
<p>If the main template throws an exception during processing then any relevant template(s) defined via the &quot;ERROR&quot; option will be processed instead. If defined and successfully processed, the output from the error template will be added to the output buffer in place of the template that generated the error and processing will continue, applying any &quot;WRAPPER&quot; and &quot;POST_PROCESS&quot; templates. If no relevant &quot;ERROR&quot; option is defined, or if the error occurs in one of the &quot;PRE_PROCESS&quot;, &quot;WRAPPER&quot; or &quot;POST_PROCESS&quot; templates, then the process will terminate immediately and the error will be returned.</p> <h3>PRE_PROCESS, POST_PROCESS</h3>
<p>These values may be set to contain the name(s) of template files (relative to &quot;INCLUDE_PATH&quot;) which should be processed immediately before and/or after each template. These do not get added to templates processed into a document via directives such as &quot;INCLUDE&quot;, &quot;PROCESS&quot;, &quot;WRAPPER&quot; etc.</p>

<pre>    my $template = Template-&gt;new({
        PRE_PROCESS  =&gt; 'header',
        POST_PROCESS =&gt; 'footer',
    };
</pre>
<p>Multiple templates may be specified as a reference to a list. Each is processed in the order defined.</p>

<pre>    my $template = Template-&gt;new({
        PRE_PROCESS  =&gt; [ 'config', 'header' ],
        POST_PROCESS =&gt; 'footer',
    };
</pre>
<p>Alternately, multiple template may be specified as a single string, delimited by '&quot;:&quot;'. This delimiter string can be changed via the &quot;DELIMITER&quot; option.</p>

<pre>    my $template = Template-&gt;new({
        PRE_PROCESS  =&gt; 'config:header',
        POST_PROCESS =&gt; 'footer',
    };
</pre>
<p>The &quot;PRE_PROCESS&quot; and &quot;POST_PROCESS&quot; templates are evaluated in the same variable context as the main document and may define or update variables for subsequent use.</p>
<p>config:</p>

<pre>    [% # set some site-wide variables
       bgcolor = '#ffffff'
       version = 2.718
    %]
</pre>
<p>header:</p>

<pre>    [% DEFAULT title = 'My Funky Web Site' %]
    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;[% title %]&lt;/title&gt;
      &lt;/head&gt;
      &lt;body bgcolor=&quot;[% bgcolor %]&quot;&gt;
</pre>
<p>footer:</p>

<pre>        &lt;hr&gt;
        Version [% version %]
      &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>The Template::Document object representing the main template being processed is available within &quot;PRE_PROCESS&quot; and &quot;POST_PROCESS&quot; templates as the &quot;template&quot; variable. Metadata items defined via the &quot;META&quot; directive may be accessed accordingly.</p>

<pre>    $template-&gt;process('mydoc.html', $vars);
</pre>
<p>mydoc.html:</p>

<pre>    [% META title = 'My Document Title' %]
    blah blah blah
    ...
</pre>
<p>header:</p>

<pre>    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;[% template.title %]&lt;/title&gt;
      &lt;/head&gt;
      &lt;body bgcolor=&quot;[% bgcolor %]&quot;&gt;
</pre> <h3>PROCESS</h3>
<p>The &quot;PROCESS&quot; option may be set to contain the name(s) of template files (relative to &quot;INCLUDE_PATH&quot;) which should be processed instead of the main template passed to the Template <b>process()</b> method. This can be used to apply consistent wrappers around all templates, similar to the use of &quot;PRE_PROCESS&quot; and &quot;POST_PROCESS&quot; templates.</p>

<pre>    my $template = Template-&gt;new({
        PROCESS  =&gt; 'content',
    };
    # processes 'content' instead of 'foo.html'
    $template-&gt;process('foo.html');
</pre>
<p>A reference to the original template is available in the &quot;template&quot; variable. Metadata items can be inspected and the template can be processed by specifying it as a variable reference (i.e. prefixed by &quot;$&quot;) to an &quot;INCLUDE&quot;, &quot;PROCESS&quot; or &quot;WRAPPER&quot; directive.</p>
<p>content:</p>

<pre>    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;[% template.title %]&lt;/title&gt;
      &lt;/head&gt;
      &lt;body&gt;
    &lt;!-- begin content --&gt;
    [% PROCESS $template %]
    &lt;!-- end content --&gt;
        &lt;hr&gt;
        &amp;copy; Copyright [% template.copyright %]
      &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>foo.html:</p>

<pre>    [% META
       title     = 'The Foo Page'
       author    = 'Fred Foo'
       copyright = '2000 Fred Foo'
    %]
    &lt;h1&gt;[% template.title %]&lt;/h1&gt;
    Welcome to the Foo Page, blah blah blah
</pre>
<p>output:</p>

<pre>    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;The Foo Page&lt;/title&gt;
      &lt;/head&gt;
      &lt;body&gt;
    &lt;!-- begin content --&gt;
    &lt;h1&gt;The Foo Page&lt;/h1&gt;
    Welcome to the Foo Page, blah blah blah
    &lt;!-- end content --&gt;
        &lt;hr&gt;
        &amp;copy; Copyright 2000 Fred Foo
      &lt;/body&gt;
    &lt;/html&gt;
</pre> <h3>WRAPPER</h3>
<p>The &quot;WRAPPER&quot; option can be used to specify one or more templates which should be used to wrap around the output of the main page template. The main template is processed first (or any &quot;PROCESS&quot; template(s)) and the output generated is then passed as the &quot;content&quot; variable to the &quot;WRAPPER&quot; template(s) as they are processed.</p>

<pre>    my $template = Template-&gt;new({
        WRAPPER =&gt; 'wrapper',
    };
    # process 'foo' then wrap in 'wrapper'
    $template-&gt;process('foo', { message =&gt; 'Hello World!' });
</pre>
<p>wrapper:</p>

<pre>    &lt;wrapper&gt;
    [% content %]
    &lt;/wrapper&gt;
</pre>
<p>foo:</p>

<pre>    This is the foo file!
    Message: [% message %]
</pre>
<p>The output generated from this example is:</p>

<pre>    &lt;wrapper&gt;
    This is the foo file!
    Message: Hello World!
    &lt;/wrapper&gt;
</pre>
<p>You can specify more than one &quot;WRAPPER&quot; template by setting the value to be a reference to a list of templates. The &quot;WRAPPER&quot; templates will be processed in reverse order with the output of each being passed to the next (or previous, depending on how you look at it) as the 'content' variable. It sounds complicated, but the end result is that it just &quot;Does The Right Thing&quot; to make wrapper templates nest in the order you specify.</p>

<pre>    my $template = Template-&gt;new({
        WRAPPER =&gt; [ 'outer', 'inner' ],
    };
    # process 'foo' then wrap in 'inner', then in 'outer'
    $template-&gt;process('foo', { message =&gt; 'Hello World!' });
</pre>
<p>outer:</p>

<pre>    &lt;outer&gt;
    [% content %]
    &lt;/outer&gt;
</pre>
<p>inner:</p>

<pre>    &lt;inner&gt;
    [% content %]
    &lt;/inner&gt;
</pre>
<p>The output generated is then:</p>

<pre>    &lt;outer&gt;
    &lt;inner&gt;
    This is the foo file!
    Message: Hello World!
    &lt;/inner&gt;
    &lt;/outer&gt;
</pre>
<p>One side-effect of the &quot;inside-out&quot; processing of the &quot;WRAPPER&quot; configuration item (and also the &quot;WRAPPER&quot; directive) is that any variables set in the template being wrapped will be visible to the template doing the wrapping, but not the other way around.</p>
<p>You can use this to good effect in allowing page templates to set pre-defined values which are then used in the wrapper templates. For example, our main page template 'foo' might look like this:</p>
<p>foo:</p>

<pre>    [% page = {
           title    = 'Foo Page'
           subtitle = 'Everything There is to Know About Foo'
           author   = 'Frank Oliver Octagon'
       }
    %]
    &lt;p&gt;
    Welcome to the page that tells you everything about foo
    blah blah blah...
    &lt;/p&gt;
</pre>
<p>The &quot;foo&quot; template is processed before the wrapper template meaning that the &quot;page&quot; data structure will be defined for use in the wrapper template.</p>
<p>wrapper:</p>

<pre>    &lt;html&gt;
      &lt;head&gt;
        &lt;title&gt;[% page.title %]&lt;/title&gt;
      &lt;/head&gt;
      &lt;body&gt;
        &lt;h1&gt;[% page.title %]&lt;/h1&gt;
        &lt;h2&gt;[% page.subtitle %]&lt;/h1&gt;
        &lt;h3&gt;by [% page.author %]&lt;/h3&gt;
        [% content %]
      &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>It achieves the same effect as defining &quot;META&quot; items which are then accessed via the &quot;template&quot; variable (which you are still free to use within &quot;WRAPPER&quot; templates), but gives you more flexibility in the type and complexity of data that you can define.</p> <h3>ERROR</h3>
<p>The &quot;ERROR&quot; (or &quot;ERRORS&quot; if you prefer) configuration item can be used to name a single template or specify a hash array mapping exception types to templates which should be used for error handling. If an uncaught exception is raised from within a template then the appropriate error template will instead be processed.</p>
<p>If specified as a single value then that template will be processed for all uncaught exceptions.</p>

<pre>    my $template = Template-&gt;new({
        ERROR =&gt; 'error.html'
    });
</pre>
<p>If the &quot;ERROR&quot; item is a hash reference the keys are assumed to be exception types and the relevant template for a given exception will be selected. A &quot;default&quot; template may be provided for the general case. Note that &quot;ERROR&quot; can be pluralised to &quot;ERRORS&quot; if you find it more appropriate in this case.</p>

<pre>    my $template = Template-&gt;new({
        ERRORS =&gt; {
            user     =&gt; 'user/index.html',
            dbi      =&gt; 'error/database',
            default  =&gt; 'error/default',
        },
    });
</pre>
<p>In this example, any &quot;user&quot; exceptions thrown will cause the <i>user/index.html</i> template to be processed, &quot;dbi&quot; errors are handled by <i>error/database</i> and all others by the <i>error/default</i> template. Any &quot;PRE_PROCESS&quot; and/or &quot;POST_PROCESS&quot; templates will also be applied to these error templates.</p>
<p>Note that exception types are hierarchical and a &quot;foo&quot; handler will catch all &quot;foo.*&quot; errors (e.g. &quot;foo.bar&quot;, &quot;foo.bar.baz&quot;) if a more specific handler isn't defined. Be sure to quote any exception types that contain periods to prevent Perl concatenating them into a single string (i.e. &quot;user.passwd&quot; is parsed as 'user'.'passwd').</p>

<pre>    my $template = Template-&gt;new({
        ERROR =&gt; {
            'user.login'  =&gt; 'user/login.html',
            'user.passwd' =&gt; 'user/badpasswd.html',
            'user'        =&gt; 'user/index.html',
            'default'     =&gt; 'error/default',
        },
    });
</pre>
<p>In this example, any template processed by the $template object, or other templates or code called from within, can raise a &quot;user.login&quot; exception and have the service redirect to the <i>user/login.html</i> template. Similarly, a &quot;user.passwd&quot; exception has a specific handling template, <i>user/badpasswd.html</i>, while all other &quot;user&quot; or &quot;user.*&quot; exceptions cause a redirection to the <i>user/index.html</i> page. All other exception types are handled by <i>error/default</i>.</p>
<p>Exceptions can be raised in a template using the &quot;THROW&quot; directive,</p>

<pre>    [% THROW user.login 'no user id: please login' %]
</pre>
<p>or by calling the <b>throw()</b> method on the current Template::Context object,</p>

<pre>    $context-&gt;throw('user.passwd', 'Incorrect Password');
    $context-&gt;throw('Incorrect Password');    # type 'undef'
</pre>
<p>or from Perl code by calling die() with a Template::Exception object,</p>

<pre>    die (Template::Exception-&gt;new('user.denied', 'Invalid User ID'));
</pre>
<p>or by simply calling <b>die()</b> with an error string. This is automagically caught and converted to an exception of '&quot;undef&quot;' type which can then be handled in the usual way.</p>

<pre>    die &quot;I'm sorry Dave, I can't do that&quot;;
</pre>
<p>Note that the '&quot;undef&quot;' we're talking about here is a literal string rather than Perl's &quot;undef&quot; used to represent undefined values.</p> <h2>Template Runtime Options</h2> <h3>EVAL_PERL</h3>
<p>This flag is used to indicate if &quot;PERL&quot; and/or &quot;RAWPERL&quot; blocks should be evaluated. It is disabled by default and any &quot;PERL&quot; or &quot;RAWPERL&quot; blocks encountered will raise exceptions of type '&quot;perl&quot;' with the message '&quot;EVAL_PERL not set&quot;'. Note however that any &quot;RAWPERL&quot; blocks should always contain valid Perl code, regardless of the &quot;EVAL_PERL&quot; flag. The parser will fail to compile templates that contain invalid Perl code in &quot;RAWPERL&quot; blocks and will throw a '&quot;file&quot;' exception.</p>
<p>When using compiled templates (see &quot;Caching and Compiling Options&quot;), the &quot;EVAL_PERL&quot; has an affect when the template is compiled, and again when the templates is subsequently processed, possibly in a different context to the one that compiled it.</p>
<p>If the &quot;EVAL_PERL&quot; is set when a template is compiled, then all &quot;PERL&quot; and &quot;RAWPERL&quot; blocks will be included in the compiled template. If the &quot;EVAL_PERL&quot; option isn't set, then Perl code will be generated which <b>always</b> throws a '&quot;perl&quot;' exception with the message '&quot;EVAL_PERL not set&quot;' <b>whenever</b> the compiled template code is run.</p>
<p>Thus, you must have &quot;EVAL_PERL&quot; set if you want your compiled templates to include &quot;PERL&quot; and &quot;RAWPERL&quot; blocks.</p>
<p>At some point in the future, using a different invocation of the Template Toolkit, you may come to process such a pre-compiled template. Assuming the &quot;EVAL_PERL&quot; option was set at the time the template was compiled, then the output of any &quot;RAWPERL&quot; blocks will be included in the compiled template and will get executed when the template is processed. This will happen regardless of the runtime &quot;EVAL_PERL&quot; status.</p>
<p>Regular &quot;PERL&quot; blocks are a little more cautious, however. If the &quot;EVAL_PERL&quot; flag isn't set for the <i>current</i> context, that is, the one which is trying to process it, then it will throw the familiar '&quot;perl&quot;' exception with the message, '&quot;EVAL_PERL not set&quot;'.</p>
<p>Thus you can compile templates to include &quot;PERL&quot; blocks, but optionally disable them when you process them later. Note however that it is possible for a &quot;PERL&quot; block to contain a Perl &quot;&quot;BEGIN { # some code }&quot;&quot; block which will always get run regardless of the runtime &quot;EVAL_PERL&quot; status. Thus, if you set &quot;EVAL_PERL&quot; when compiling templates, it is assumed that you trust the templates to Do The Right Thing. Otherwise you must accept the fact that there's no bulletproof way to prevent any included code from trampling around in the living room of the runtime environment, making a real nuisance of itself if it really wants to. If you don't like the idea of such uninvited guests causing a bother, then you can accept the default and keep &quot;EVAL_PERL&quot; disabled.</p> <h3>OUTPUT</h3>
<p>Default output location or handler. This may be specified as one of: a file name (relative to &quot;OUTPUT_PATH&quot;, if defined, or the current working directory if not specified absolutely); a file handle (e.g. &quot;GLOB&quot; or IO::Handle) opened for writing; a reference to a text string to which the output is appended (the string isn't cleared); a reference to a subroutine which is called, passing the output text as an argument; as a reference to an array, onto which the content will be push()ed; or as a reference to any object that supports the print() method. This latter option includes the &quot;Apache::Request&quot; object which is passed as the argument to Apache/mod_perl handlers.</p>
<p>example 1 (file name):</p>

<pre>    my $template = Template-&gt;new({
        OUTPUT =&gt; &quot;/tmp/foo&quot;,
    });
</pre>
<p>example 2 (text string):</p>

<pre>    my $output   = '';
    my $template = Template-&gt;new({
        OUTPUT =&gt; \$output,
    });
</pre>
<p>example 3 (file handle):</p>

<pre>    open (TOUT, &quot;&gt;&quot;, $file) || die &quot;$file: $!\n&quot;;
    my $template = Template-&gt;new({
        OUTPUT =&gt; \*TOUT,
    });
</pre>
<p>example 4 (subroutine):</p>

<pre>    sub output { my $out = shift; print &quot;OUTPUT: $out&quot; }
    my $template = Template-&gt;new({
        OUTPUT =&gt; \&amp;output,
    });
</pre>
<p>example 5 (array reference):</p>

<pre>    my $template = Template-&gt;new({
        OUTPUT =&gt; \@output,
    })
</pre>
<p>example 6 (Apache/mod_perl handler):</p>

<pre>    sub handler {
        my $r = shift;
        my $t = Template-&gt;new({
            OUTPUT =&gt; $r,
        });
        ...
    }
</pre>
<p>The default &quot;OUTPUT&quot; location be overridden by passing a third parameter to the Template <b>process()</b> method. This can be specified as any of the above argument types.</p>

<pre>    $t-&gt;process($file, $vars, &quot;/tmp/foo&quot;);
    $t-&gt;process($file, $vars, \$output);
    $t-&gt;process($file, $vars, \*MYGLOB);
    $t-&gt;process($file, $vars, \@output);
    $t-&gt;process($file, $vars, $r);  # Apache::Request
    ...
</pre> <h3>OUTPUT_PATH</h3>
<p>The &quot;OUTPUT_PATH&quot; allows a directory to be specified into which output files should be written. An output file can be specified by the &quot;OUTPUT&quot; option, or passed by name as the third parameter to the Template <b>process()</b> method.</p>

<pre>    my $template = Template-&gt;new({
        INCLUDE_PATH =&gt; &quot;/tmp/src&quot;,
        OUTPUT_PATH  =&gt; &quot;/tmp/dest&quot;,
    });
    my $vars = {
        ...
    };
    foreach my $file ('foo.html', 'bar.html') {
        $template-&gt;process($file, $vars, $file)
            || die $template-&gt;error();
    }
</pre>
<p>This example will read the input files <i>/tmp/src/foo.html</i> and <i>/tmp/src/bar.html</i> and write the processed output to <i>/tmp/dest/foo.html</i> and <i>/tmp/dest/bar.html</i>, respectively.</p> <h3>STRICT</h3>
<p>By default the Template Toolkit will silently ignore the use of undefined variables (a bad design decision that I regret).</p>
<p>When the &quot;STRICT&quot; option is set, the use of any undefined variables or values will cause an exception to be thrown. The exception will have a &quot;type&quot; of &quot;var.undef&quot; and a message of the form &quot;undefined variable: xxx&quot;.</p>

<pre>    my $template = Template-&gt;new(
        STRICT =&gt; 1
    );
</pre> <h3>DEBUG</h3>
<p>The &quot;DEBUG&quot; option can be used to enable debugging within the various different modules that comprise the Template Toolkit. The Template::Constants module defines a set of &quot;DEBUG_XXXX&quot; constants which can be combined using the logical OR operator, '&quot;|&quot;'.</p>

<pre>    use Template::Constants qw( :debug );
    my $template = Template-&gt;new({
        DEBUG =&gt; DEBUG_PARSER | DEBUG_PROVIDER,
    });
</pre>
<p>For convenience, you can also provide a string containing a list of lower case debug options, separated by any non-word characters.</p>

<pre>    my $template = Template-&gt;new({
        DEBUG =&gt; 'parser, provider',
    });
</pre>
<p>The following &quot;DEBUG_XXXX&quot; flags can be used:</p>
<dl> 
<dt>DEBUG_SERVICE</dt> 
<dd>Enables general debugging messages for the Template::Service module.</dd> 
<dt>DEBUG_CONTEXT</dt> 
<dd>Enables general debugging messages for the Template::Context module.</dd> 
<dt>DEBUG_PROVIDER</dt> 
<dd>Enables general debugging messages for the Template::Provider module.</dd> 
<dt>DEBUG_PLUGINS</dt> 
<dd>Enables general debugging messages for the Template::Plugins module.</dd> 
<dt>DEBUG_FILTERS</dt> 
<dd>Enables general debugging messages for the Template::Filters module.</dd> 
<dt>DEBUG_PARSER</dt> 
<dd>This flag causes the Template::Parser to generate debugging messages that show the Perl code generated by parsing and compiling each template.</dd> 
<dt>DEBUG_UNDEF</dt> 
<dd>This option causes the Template Toolkit to throw an '&quot;undef&quot;' error whenever it encounters an undefined variable value.</dd> 
<dt>DEBUG_DIRS</dt> 
<dd>This option causes the Template Toolkit to generate comments indicating the source file, line and original text of each directive in the template. These comments are embedded in the template output using the format defined in the &quot;DEBUG_FORMAT&quot; configuration item, or a simple default format if unspecified. <p>For example, the following template fragment:</p>  <pre>    Hello World
    </pre> <p>would generate this output:</p>  <pre>    ## input text line 1 :  ##
    Hello
    ## input text line 2 : World ##
    World
    </pre> </dd> 
<dt>DEBUG_ALL</dt> 
<dd>Enables all debugging messages.</dd> 
<dt>DEBUG_CALLER</dt> 
<dd>This option causes all debug messages that aren't newline terminated to have the file name and line number of the caller appended to them.</dd>
</dl> <h3>DEBUG_FORMAT</h3>
<p>The &quot;DEBUG_FORMAT&quot; option can be used to specify a format string for the debugging messages generated via the &quot;DEBUG_DIRS&quot; option described above. Any occurrences of $file, $line or $text will be replaced with the current file name, line or directive text, respectively. Notice how the format is single quoted to prevent Perl from interpolating those tokens as variables.</p>

<pre>    my $template = Template-&gt;new({
        DEBUG =&gt; 'dirs',
        DEBUG_FORMAT =&gt; '&lt;!-- $file line $line : [% $text %] --&gt;',
    });
</pre>
<p>The following template fragment:</p>

<pre>    [% foo = 'World' %]
    Hello [% foo %]
</pre>
<p>would then generate this output:</p>

<pre>    &lt;!-- input text line 2 : [% foo = 'World' %] --&gt;
    Hello &lt;!-- input text line 3 : [% foo %] --&gt;World
</pre>
<p>The DEBUG directive can also be used to set a debug format within a template.</p>

<pre>    [% DEBUG format '&lt;!-- $file line $line : [% $text %] --&gt;' %]
</pre> <h2>Caching and Compiling Options</h2> <h3>CACHE_SIZE</h3>
<p>The Template::Provider module caches compiled templates to avoid the need to re-parse template files or blocks each time they are used. The &quot;CACHE_SIZE&quot; option is used to limit the number of compiled templates that the module should cache.</p>
<p>By default, the &quot;CACHE_SIZE&quot; is undefined and all compiled templates are cached. When set to any positive value, the cache will be limited to storing no more than that number of compiled templates. When a new template is loaded and compiled and the cache is full (i.e. the number of entries == &quot;CACHE_SIZE&quot;), the least recently used compiled template is discarded to make room for the new one.</p>
<p>The &quot;CACHE_SIZE&quot; can be set to 0 to disable caching altogether.</p>

<pre>    my $template = Template-&gt;new({
        CACHE_SIZE =&gt; 64,   # only cache 64 compiled templates
    });
    my $template = Template-&gt;new({
        CACHE_SIZE =&gt; 0,   # don't cache any compiled templates
    });
</pre>
<p>As well as caching templates as they are found, the Template::Provider also implements negative caching to keep track of templates that are <i>not</i> found. This allows the provider to quickly decline a request for a template that it has previously failed to locate, saving the effort of going to look for it again. This is useful when an &quot;INCLUDE_PATH&quot; includes multiple providers, ensuring that the request is passed down through the providers as quickly as possible.</p> <h3>STAT_TTL</h3>
<p>This value can be set to control how long the Template::Provider will keep a template cached in memory before checking to see if the source template has changed.</p>

<pre>    my $provider = Template::Provider-&gt;new({
        STAT_TTL =&gt; 60,  # one minute
    });
</pre>
<p>The default value is 1 (second). You'll probably want to set this to a higher value if you're running the Template Toolkit inside a persistent web server application (e.g. mod_perl). For example, set it to 60 and the provider will only look for changes to templates once a minute at most. However, during development (or any time you're making frequent changes to templates) you'll probably want to keep it set to a low value so that you don't have to wait for the provider to notice that your templates have changed.</p> <h3>COMPILE_EXT</h3>
<p>From version 2 onwards, the Template Toolkit has the ability to compile templates to Perl code and save them to disk for subsequent use (i.e. cache persistence). The &quot;COMPILE_EXT&quot; option may be provided to specify a filename extension for compiled template files. It is undefined by default and no attempt will be made to read or write any compiled template files.</p>

<pre>    my $template = Template-&gt;new({
        COMPILE_EXT =&gt; '.ttc',
    });
</pre>
<p>If &quot;COMPILE_EXT&quot; is defined (and &quot;COMPILE_DIR&quot; isn't, see below) then compiled template files with the &quot;COMPILE_EXT&quot; extension will be written to the same directory from which the source template files were loaded.</p>
<p>Compiling and subsequent reuse of templates happens automatically whenever the &quot;COMPILE_EXT&quot; or &quot;COMPILE_DIR&quot; options are set. The Template Toolkit will automatically reload and reuse compiled files when it finds them on disk. If the corresponding source file has been modified since the compiled version as written, then it will load and re-compile the source and write a new compiled version to disk.</p>
<p>This form of cache persistence offers significant benefits in terms of time and resources required to reload templates. Compiled templates can be reloaded by a simple call to Perl's require(), leaving Perl to handle all the parsing and compilation. This is a Good Thing.</p> <h3>COMPILE_DIR</h3>
<p>The &quot;COMPILE_DIR&quot; option is used to specify an alternate directory root under which compiled template files should be saved.</p>

<pre>    my $template = Template-&gt;new({
        COMPILE_DIR =&gt; '/tmp/ttc',
    });
</pre>
<p>The &quot;COMPILE_EXT&quot; option may also be specified to have a consistent file extension added to these files.</p>

<pre>    my $template1 = Template-&gt;new({
        COMPILE_DIR =&gt; '/tmp/ttc',
        COMPILE_EXT =&gt; '.ttc1',
    });
    my $template2 = Template-&gt;new({
        COMPILE_DIR =&gt; '/tmp/ttc',
        COMPILE_EXT =&gt; '.ttc2',
    });
</pre>
<p>When &quot;COMPILE_EXT&quot; is undefined, the compiled template files have the same name as the original template files, but reside in a different directory tree.</p>
<p>Each directory in the &quot;INCLUDE_PATH&quot; is replicated in full beneath the &quot;COMPILE_DIR&quot; directory. This example:</p>

<pre>    my $template = Template-&gt;new({
        COMPILE_DIR  =&gt; '/tmp/ttc',
        INCLUDE_PATH =&gt; '/home/abw/templates:/usr/share/templates',
    });
</pre>
<p>would create the following directory structure:</p>

<pre>    /tmp/ttc/home/abw/templates/
    /tmp/ttc/usr/share/templates/
</pre>
<p>Files loaded from different &quot;INCLUDE_PATH&quot; directories will have their compiled forms save in the relevant &quot;COMPILE_DIR&quot; directory.</p>
<p>On Win32 platforms a filename may by prefixed by a drive letter and colon. e.g.</p>

<pre>    C:/My Templates/header
</pre>
<p>The colon will be silently stripped from the filename when it is added to the &quot;COMPILE_DIR&quot; value(s) to prevent illegal filename being generated. Any colon in &quot;COMPILE_DIR&quot; elements will be left intact. For example:</p>

<pre>    # Win32 only
    my $template = Template-&gt;new({
        DELIMITER    =&gt; ';',
        COMPILE_DIR  =&gt; 'C:/TT2/Cache',
        INCLUDE_PATH =&gt; 'C:/TT2/Templates;D:/My Templates',
    });
</pre>
<p>This would create the following cache directories:</p>

<pre>    C:/TT2/Cache/C/TT2/Templates
    C:/TT2/Cache/D/My Templates
</pre> <h2>Plugins and Filters</h2> <h3>PLUGINS</h3>
<p>The &quot;PLUGINS&quot; options can be used to provide a reference to a hash array that maps plugin names to Perl module names. A number of standard plugins are defined (e.g. &quot;table&quot;, &quot;format&quot;, &quot;cgi&quot;, etc.) which map to their corresponding &quot;Template::Plugin::*&quot; counterparts. These can be redefined by values in the &quot;PLUGINS&quot; hash.</p>

<pre>    my $template = Template-&gt;new({
        PLUGINS =&gt; {
            cgi =&gt; 'MyOrg::Template::Plugin::CGI',
            foo =&gt; 'MyOrg::Template::Plugin::Foo',
            bar =&gt; 'MyOrg::Template::Plugin::Bar',
        },
    });
</pre>
<p>The recommended convention is to specify these plugin names in lower case. The Template Toolkit first looks for an exact case-sensitive match and then tries the lower case conversion of the name specified.</p>

<pre>    [% USE Foo %]      # look for 'Foo' then 'foo'
</pre>
<p>If you define all your &quot;PLUGINS&quot; with lower case names then they will be located regardless of how the user specifies the name in the USE directive. If, on the other hand, you define your &quot;PLUGINS&quot; with upper or mixed case names then the name specified in the &quot;USE&quot; directive must match the case exactly.</p>
<p>The &quot;USE&quot; directive is used to create plugin objects and does so by calling the <b>plugin()</b> method on the current Template::Context object. If the plugin name is defined in the &quot;PLUGINS&quot; hash then the corresponding Perl module is loaded via require(). The context then calls the <b>load()</b> class method which should return the class name (default and general case) or a prototype object against which the <b>new()</b> method can be called to instantiate individual plugin objects.</p>
<p>If the plugin name is not defined in the &quot;PLUGINS&quot; hash then the &quot;PLUGIN_BASE&quot; and/or &quot;LOAD_PERL&quot; options come into effect.</p> <h3>PLUGIN_BASE</h3>
<p>If a plugin is not defined in the &quot;PLUGINS&quot; hash then the &quot;PLUGIN_BASE&quot; is used to attempt to construct a correct Perl module name which can be successfully loaded.</p>
<p>The &quot;PLUGIN_BASE&quot; can be specified as a reference to an array of module namespaces, or as a single value which is automatically converted to a list. The default &quot;PLUGIN_BASE&quot; value (&quot;Template::Plugin&quot;) is then added to the end of this list.</p>
<p>example 1:</p>

<pre>    my $template = Template-&gt;new({
        PLUGIN_BASE =&gt; 'MyOrg::Template::Plugin',
    });
    [% USE Foo %]    # =&gt; MyOrg::Template::Plugin::Foo
                       or        Template::Plugin::Foo
</pre>
<p>example 2:</p>

<pre>    my $template = Template-&gt;new({
        PLUGIN_BASE =&gt; [   'MyOrg::Template::Plugin',
                           'YourOrg::Template::Plugin'  ],
    });
</pre>
<p>template:</p>

<pre>    [% USE Foo %]    # =&gt;   MyOrg::Template::Plugin::Foo
                       or YourOrg::Template::Plugin::Foo
                       or          Template::Plugin::Foo
</pre>
<p>If you don't want the default &quot;Template::Plugin&quot; namespace added to the end of the &quot;PLUGIN_BASE&quot;, then set the $Template::Plugins::PLUGIN_BASE variable to a false value before calling the <b>new()</b> Template#<b>new()</b> constructor method. This is shown in the example below where the &quot;Foo&quot; plugin is located as &quot;My::Plugin::Foo&quot; or &quot;Your::Plugin::Foo&quot; but not as &quot;Template::Plugin::Foo&quot;.</p>
<p>example 3:</p>

<pre>    use Template::Plugins;
    $Template::Plugins::PLUGIN_BASE = '';
    my $template = Template-&gt;new({
        PLUGIN_BASE =&gt; [   'My::Plugin',
                           'Your::Plugin'  ],
    });
</pre>
<p>template:</p>

<pre>    [% USE Foo %]    # =&gt;   My::Plugin::Foo
                       or Your::Plugin::Foo
</pre> <h3>LOAD_PERL</h3>
<p>If a plugin cannot be loaded using the &quot;PLUGINS&quot; or &quot;PLUGIN_BASE&quot; approaches then the provider can make a final attempt to load the module without prepending any prefix to the module path. This allows regular Perl modules (i.e. those that don't reside in the Template::Plugin or some other such namespace) to be loaded and used as plugins.</p>
<p>By default, the &quot;LOAD_PERL&quot; option is set to 0 and no attempt will be made to load any Perl modules that aren't named explicitly in the &quot;PLUGINS&quot; hash or reside in a package as named by one of the &quot;PLUGIN_BASE&quot; components.</p>
<p>Plugins loaded using the &quot;PLUGINS&quot; or &quot;PLUGIN_BASE&quot; receive a reference to the current context object as the first argument to the <b>new()</b> constructor. Modules loaded using &quot;LOAD_PERL&quot; are assumed to not conform to the plugin interface. They must provide a new() class method for instantiating objects but it will not receive a reference to the context as the first argument.</p>
<p>Plugin modules should provide a <b>load()</b> class method (or inherit the default one from the Template::Plugin base class) which is called the first time the plugin is loaded. Regular Perl modules need not. In all other respects, regular Perl objects and Template Toolkit plugins are identical.</p>
<p>If a particular Perl module does not conform to the common, but not unilateral, new() constructor convention then a simple plugin wrapper can be written to interface to it.</p> <h3>FILTERS</h3>
<p>The &quot;FILTERS&quot; option can be used to specify custom filters which can then be used with the &quot;FILTER&quot; directive like any other. These are added to the standard filters which are available by default. Filters specified via this option will mask any standard filters of the same name.</p>
<p>The &quot;FILTERS&quot; option should be specified as a reference to a hash array in which each key represents the name of a filter. The corresponding value should contain a reference to an array containing a subroutine reference and a flag which indicates if the filter is static (0) or dynamic (1). A filter may also be specified as a solitary subroutine reference and is assumed to be static.</p>

<pre>    $template = Template-&gt;new({
        FILTERS =&gt; {
            'sfilt1' =&gt;   \&amp;static_filter,      # static
            'sfilt2' =&gt; [ \&amp;static_filter, 0 ], # same as above
            'dfilt1' =&gt; [ \&amp;dynamic_filter_factory, 1 ],
        },
    });
</pre>
<p>Additional filters can be specified at any time by calling the <b>define_filter()</b> method on the current Template::Context object. The method accepts a filter name, a reference to a filter subroutine and an optional flag to indicate if the filter is dynamic.</p>

<pre>    my $context = $template-&gt;context();
    $context-&gt;define_filter('new_html', \&amp;new_html);
    $context-&gt;define_filter('new_repeat', \&amp;new_repeat, 1);
</pre>
<p>Static filters are those where a single subroutine reference is used for all invocations of a particular filter. Filters that don't accept any configuration parameters (e.g. &quot;html&quot;) can be implemented statically. The subroutine reference is simply returned when that particular filter is requested. The subroutine is called to filter the output of a template block which is passed as the only argument. The subroutine should return the modified text.</p>

<pre>    sub static_filter {
        my $text = shift;
        # do something to modify $text...
        return $text;
    }
</pre>
<p>The following template fragment:</p>

<pre>    [% FILTER sfilt1 %]
    Blah blah blah.
    [% END %]
</pre>
<p>is approximately equivalent to:</p>

<pre>    &amp;static_filter(&quot;\nBlah blah blah.\n&quot;);
</pre>
<p>Filters that can accept parameters (e.g. &quot;truncate&quot;) should be implemented dynamically. In this case, the subroutine is taken to be a filter 'factory' that is called to create a unique filter subroutine each time one is requested. A reference to the current Template::Context object is passed as the first parameter, followed by any additional parameters specified. The subroutine should return another subroutine reference (usually a closure) which implements the filter.</p>

<pre>    sub dynamic_filter_factory {
        my ($context, @args) = @_;
        return sub {
            my $text = shift;
            # do something to modify $text...
            return $text;
        }
    }
</pre>
<p>The following template fragment:</p>

<pre>    [% FILTER dfilt1(123, 456) %]
    Blah blah blah
    [% END %]
</pre>
<p>is approximately equivalent to:</p>

<pre>    my $filter = &amp;dynamic_filter_factory($context, 123, 456);
    &amp;$filter(&quot;\nBlah blah blah.\n&quot;);
</pre>
<p>See the &quot;FILTER&quot; directive for further examples.</p> <h2>Customisation and Extension</h2> <h3>LOAD_TEMPLATES</h3>
<p>The &quot;LOAD_TEMPLATES&quot; option can be used to provide a reference to a list of Template::Provider objects or sub-classes thereof which will take responsibility for loading and compiling templates.</p>

<pre>    my $template = Template-&gt;new({
        LOAD_TEMPLATES =&gt; [
            MyOrg::Template::Provider-&gt;new({ ... }),
            Template::Provider-&gt;new({ ... }),
        ],
    });
</pre>
<p>When a &quot;PROCESS&quot;, &quot;INCLUDE&quot; or &quot;WRAPPER&quot; directive is encountered, the named template may refer to a locally defined &quot;BLOCK&quot; or a file relative to the &quot;INCLUDE_PATH&quot; (or an absolute or relative path if the appropriate &quot;ABSOLUTE&quot; or &quot;RELATIVE&quot; options are set). If a &quot;BLOCK&quot; definition can't be found (see the Template::Context <b>template()</b> method for a discussion of &quot;BLOCK&quot; locality) then each of the &quot;LOAD_TEMPLATES&quot; provider objects is queried in turn via the <b>fetch()</b> method to see if it can supply the required template.</p>
<p>Each provider can return a compiled template, an error, or decline to service the request in which case the responsibility is passed to the next provider. If none of the providers can service the request then a 'not found' error is returned. The same basic provider mechanism is also used for the &quot;INSERT&quot; directive but it bypasses any &quot;BLOCK&quot; definitions and doesn't attempt is to parse or process the contents of the template file.</p>
<p>If &quot;LOAD_TEMPLATES&quot; is undefined, a single default provider will be instantiated using the current configuration parameters. For example, the Template::Provider &quot;INCLUDE_PATH&quot; option can be specified in the Template configuration and will be correctly passed to the provider's constructor method.</p>

<pre>    my $template = Template-&gt;new({
        INCLUDE_PATH =&gt; '/here:/there',
    });
</pre> <h3>LOAD_PLUGINS</h3>
<p>The &quot;LOAD_PLUGINS&quot; options can be used to specify a list of provider objects (i.e. they implement the <b>fetch()</b> method) which are responsible for loading and instantiating template plugin objects. The Template::Context <b>plugin()</b> method queries each provider in turn in a &quot;Chain of Responsibility&quot; as per the <b>template()</b> and <b>filter()</b> methods.</p>

<pre>    my $template = Template-&gt;new({
        LOAD_PLUGINS =&gt; [
            MyOrg::Template::Plugins-&gt;new({ ... }),
            Template::Plugins-&gt;new({ ... }),
        ],
    });
</pre>
<p>By default, a single Template::Plugins object is created using the current configuration hash. Configuration items destined for the Template::Plugins constructor may be added to the Template constructor.</p>

<pre>    my $template = Template-&gt;new({
        PLUGIN_BASE =&gt; 'MyOrg::Template::Plugins',
        LOAD_PERL   =&gt; 1,
    });
</pre> <h3>LOAD_FILTERS</h3>
<p>The &quot;LOAD_FILTERS&quot; option can be used to specify a list of provider objects (i.e. they implement the <b>fetch()</b> method) which are responsible for returning and/or creating filter subroutines. The Template::Context <b>filter()</b> method queries each provider in turn in a &quot;Chain of Responsibility&quot; as per the <b>template()</b> and <b>plugin()</b> methods.</p>

<pre>    my $template = Template-&gt;new({
        LOAD_FILTERS =&gt; [
            MyTemplate::Filters-&gt;new(),
            Template::Filters-&gt;new(),
        ],
    });
</pre>
<p>By default, a single Template::Filters object is created for the &quot;LOAD_FILTERS&quot; list.</p> <h3>TOLERANT</h3>
<p>The &quot;TOLERANT&quot; flag is used by the various Template Toolkit provider modules (Template::Provider, Template::Plugins, Template::Filters) to control their behaviour when errors are encountered. By default, any errors are reported as such, with the request for the particular resource (&quot;template&quot;, &quot;plugin&quot;, &quot;filter&quot;) being denied and an exception raised.</p>
<p>When the &quot;TOLERANT&quot; flag is set to any true values, errors will be silently ignored and the provider will instead return &quot;STATUS_DECLINED&quot;. This allows a subsequent provider to take responsibility for providing the resource, rather than failing the request outright. If all providers decline to service the request, either through tolerated failure or a genuine disinclination to comply, then a '&quot;&lt;resource&gt; not found&quot;' exception is raised.</p> <h3>SERVICE</h3>
<p>A reference to a Template::Service object, or sub-class thereof, to which the Template module should delegate. If unspecified, a Template::Service object is automatically created using the current configuration hash.</p>

<pre>    my $template = Template-&gt;new({
        SERVICE =&gt; MyOrg::Template::Service-&gt;new({ ... }),
    });
</pre> <h3>CONTEXT</h3>
<p>A reference to a Template::Context object which is used to define a specific environment in which template are processed. A Template::Context object is passed as the only parameter to the Perl subroutines that represent &quot;compiled&quot; template documents. Template subroutines make callbacks into the context object to access Template Toolkit functionality, for example, to &quot;INCLUDE&quot; or &quot;PROCESS&quot; another template (<b>include()</b> and <b>process()</b> methods, respectively), to &quot;USE&quot; a plugin (<b>plugin()</b>) or instantiate a filter (<b>filter()</b>) or to access the stash (<b>stash()</b>) which manages variable definitions via the <b>get()</b> and <b>set()</b> methods.</p>

<pre>    my $template = Template-&gt;new({
        CONTEXT =&gt; MyOrg::Template::Context-&gt;new({ ... }),
    });
</pre> <h3>STASH</h3>
<p>A reference to a Template::Stash object or sub-class which will take responsibility for managing template variables.</p>

<pre>    my $stash = MyOrg::Template::Stash-&gt;new({ ... });
    my $template = Template-&gt;new({
        STASH =&gt; $stash,
    });
</pre>
<p>If unspecified, a default stash object is created using the &quot;VARIABLES&quot; configuration item to initialise the stash variables.</p>

<pre>    my $template = Template-&gt;new({
        VARIABLES =&gt; {
            id    =&gt; 'abw',
            name  =&gt; 'Andy Wardley',
        },
    };
</pre> <h3>PARSER</h3>
<p>The Template::Parser module implements a parser object for compiling templates into Perl code which can then be executed. A default object of this class is created automatically and then used by the Template::Provider whenever a template is loaded and requires compilation. The &quot;PARSER&quot; option can be used to provide a reference to an alternate parser object.</p>

<pre>    my $template = Template-&gt;new({
        PARSER =&gt; MyOrg::Template::Parser-&gt;new({ ... }),
    });
</pre> <h3>GRAMMAR</h3>
<p>The &quot;GRAMMAR&quot; configuration item can be used to specify an alternate grammar for the parser. This allows a modified or entirely new template language to be constructed and used by the Template Toolkit.</p>
<p>Source templates are compiled to Perl code by the Template::Parser using the Template::Grammar (by default) to define the language structure and semantics. Compiled templates are thus inherently &quot;compatible&quot; with each other and there is nothing to prevent any number of different template languages being compiled and used within the same Template Toolkit processing environment (other than the usual time and memory constraints).</p>
<p>The Template::Grammar file is constructed from a YACC like grammar (using &quot;Parse::YAPP&quot;) and a skeleton module template. These files are provided, along with a small script to rebuild the grammar, in the <i>parser</i> sub-directory of the distribution.</p>
<p>You don't have to know or worry about these unless you want to hack on the template language or define your own variant. There is a <i>README</i> file in the same directory which provides some small guidance but it is assumed that you know what you're doing if you venture herein. If you grok LALR parsers, then you should find it comfortably familiar.</p>
<p>By default, an instance of the default Template::Grammar will be created and used automatically if a &quot;GRAMMAR&quot; item isn't specified.</p>

<pre>    use MyOrg::Template::Grammar;
    my $template = Template-&gt;new({
        GRAMMAR = MyOrg::Template::Grammar-&gt;new();
    });
</pre>
