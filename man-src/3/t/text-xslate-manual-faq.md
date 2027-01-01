---
title: "Text::Xslate::Manual::FAQ(3)"
name: "text-xslate-manual-faq"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-manual-faq/"
description: "Text::Xslate::Manual::FAQ – Frequently asked questions and answers"
---

<p>Text::Xslate::Manual::FAQ – Frequently asked questions and answers</p> <h2>DESCRIPTION</h2>
<p>This manual page lists FAQs, which we've heard for now.</p> <h2>QUESTIONS</h2> <h3>General</h3>
<p><i>How do you pronounce 'Xslate'?</i></p>
<p>We read it &quot;/eks-leit/&quot;.</p>
<p><i>What 'Xslate' stands for?</i></p>
<p>It stands for <i>XS template</i>, a template engine written in XS, although pure Perl implementations are also provided.</p>
<p><i>What are 'Kolon', 'Metakolon', and 'TTerse' ?</i></p>
<p>Xslate supports multiple template syntaxes. Kolon is the default syntax, Metakolon is suitable to output Kolon templates, and TTerse is compatible with Template-Toolkit 2. You can specify the template syntax by passing &quot;syntax&quot; option to the Text::Xslate constructor.</p>

<pre>    my $tx = Text::Xslate-&gt;new(
        syntax =&gt; 'TTerse', # by moniker
    );
    my $tx = Text::Xslate-&gt;new(
        syntax =&gt; 'Text::Xslate::Syntax::TTerse', # by fully qualified name
    );
</pre>
<p><i>What version of perl does Xslate require?</i></p>
<p>Xslate is tested on perl v5.8.1. No special settings should be required.</p>
<p><i>How can I install the pure-Perl version of Xslate?</i></p>
<p>Pass &quot;PUREPERL_ONLY=1&quot; to <i>Makefile.PL</i>, which requests the Xslate build system not to make XS parts.</p>
<p>Note that &quot;cpanm 1.7&quot; supports &quot;--pp&quot; option to install pure-Perl alternatives, so you can type &quot;cpanm --pp Text::Xslate&quot;.</p>
<p><i>What optimizations does Xslate employs?</i></p>
<p>Here are some optimizations worth noting that makes Text::Xslate run so fast, in no particular order:</p>
<dl> 
<dt>Pre-compiled templates</dt> 
<dd>Text::Xslate is among the template engines that pre-compile the templates. This is similar to, say, Template::Toolkit, but Text::Xslate compiles the templates to C structures and stores them as binary data.</dd> 
<dt>Built on top of a virtual machine</dt> 
<dd>Text::Xslate is built on top of virtual machine that executes bytecode, and this virtual machine is fine-tuned <i>specifically</i> for template processing. <p>The virtual machine also employs optimizations such as direct-threading style coding to shave off any extra milliseconds that the engine might take otherwise</p> </dd> 
<dt>Custom byte codes for oft-used operations</dt> 
<dd>Some operations which are used very often are optimized into its own byte code. For example (as described elsewhere) Text::Xslate automatically escapes HTML unless you tell it not to. Text::Xslate implements this process which involves escaping the string <i>while</i> appending the result to the output buffer in C, as a custom byte code. This lets you avoid the penalties usually involved in such operations.</dd> 
<dt>Pre-allocation of output buffers</dt> 
<dd>One of the main things to consider to reduce performance degradation while processing a template is to avoid the number of calls to malloc(). One of the tricks that Text::Xslate employs to reduce the number of calls to malloc() is to pre-allocate the output buffer in an intelligent manner: For example, Text::Xslate assumes that most templates will be rendered to be about the same as the previous run, so when a template is rendered it uses the size allocated for the previous rendering as an approximation of how much space the current rendering will require. This allows you to greatly reduce the number of malloc() calls required to render a template.</dd>
</dl>
<p><i>How can I throw errors in functions and/or methods?</i></p>
<p>Handle warnings by &quot;warn_handler&quot; and raises exceptions if needed.</p>
<p>That's because Xslate catches exceptions in templates and emits them as warnings.</p> <h3>Configuration</h3>
<p><i>When should I create the Xslate instance?</i></p>
<p>Xslate instances are reusable and creating the instance costs somewhat so you're recommended to reuse them as much as possible. That is, you should make the instance global.</p>
<p>Consider a PSGI application:</p>

<pre>    # create Xslate here, not in psgi_app();
    my $xslate = Text::Xslate-&gt;new(...);
    sub psgi_app {
        my($env) = @_;
        # use $xslate and create $response
        return $response;
    }
    return \&amp;psgi_app; # as a PSGI app
</pre>
<p>Don't create the instance in each request. It's less efficient.</p>
<p><i>How can I change instance attributes dynamically?</i></p>
<p>Instance attributes, e.g. &quot;include_path&quot;, &quot;function&quot;, or &quot;syntax&quot;, are immutable, so you cannot change them dynamically.</p>
<p>Instead, you can create multiple instances by different options. instance in order to avoid conflicts with cache directories.</p>
<p>For example:</p>

<pre>    my %common_config = ( cache_dir =&gt; $dir, module =&gt; \@module );
    my %xslate = (
        ja =&gt; Text::Xslate-&gt;new( path =&gt; [ $template_ja ], %common_config ),
        en =&gt; Text::Xslate-&gt;new( path =&gt; [ $template_en ], %common_config ),
        ro =&gt; Text::Xslate-&gt;new( path =&gt; [ $template_ro ], %common_config ),
    );
    $xslate{$lang}-&gt;render(...);
</pre> <h3>Templates</h3>
<p><i>How can I changes template tags?</i></p>
<p>Use &quot;start_tag&quot;, &quot;end_tag&quot;, and &quot;line_start&quot; options to &quot;new&quot; method, which can be joined together with &quot;syntax&quot; option:</p>

<pre>    my $tx = Text::Xslate-&gt;new(
        syntax     =&gt; 'TTerse',
        tag_start  =&gt; '{{',
        tag_end    =&gt; '}}',
        line_start =&gt; undef,
    );
    print $tx-&gt;render_string('Hello, {{lang}} world!', { lang =&gt; 'Xslate' });
</pre>
<p>Note that you'd better to avoid symbols which can be used for operators.</p>
<p><i>How can I iterate over HASH references?</i></p>
<p>Convert HASH references into ARRAY references because &quot;for&quot; methods can deal with just ARRAY references.</p>

<pre>    : # in Kolon
    : # iterate $hash by keys
    : for $hash.keys() -&gt; $key {
        &lt;: $key :&gt;
    : }
    : # by values
    : for $hash.values() -&gt; $value {
        &lt;: $value :&gt;
    : }
    : # by key-value pairs
    : for $hash.kv() -&gt; $pair {
        &lt;: $pair.key :&gt;=&lt;: $pair.value :&gt;
    : }
</pre>
<p>Note that the above methods return ARRAY references sorted by the keys.</p>
<p><i>How can I use Template-Toolkit virtual methods and filters?</i></p>
<p>Xslate itself does not support these methods and filters, but there are modules on CPAN that implement them.</p>
<p>Text::Xslate::Bridge::TT2 provides almost all the TT methods and filters, but it requires Template-Toolkit installed.</p>
<p>Text::Xslate::Bridge::TT2Like provides the same features as &quot;T::X::Bridge::TT2&quot;, and it does not require the Template-Toolkit runtime.</p>
<p>These bridge modules are useful not only for TTerse users, but also for Kolon users.</p>
<p><i>How can I (write|get) plugins?</i></p>
<p>It is unlikely to need to write plugins for Xslate, because Xslate allows you to export any functions to templates. Any function-based modules are available by the &quot;module&quot; option.</p>
<p>Xslate also allows you to call methods for object instances, so you can use any object-oriented modules, except for classes which only provide class methods (they need wrappers).</p>
<p>If you want to add methods to builtin data types (nil, scalars, arrays and hashes), you can write bridge modules. See Text::Xslate::Bridge for details.</p>
<p><i>How to limit while-loop like Template-Toolkit?</i></p>
<p>While Template-Toolkit has a loop counter to prevent runaway &quot;WHILE&quot; loop, Xslate has no arbitrary limitation.</p>
<p>Instead, you can use alarm() to limit <b>any</b> runaway code:</p>

<pre>    eval {
        local $SIG{ALRM} = sub { die @_ };
        alarm(1); # set timeout
        $tx-&gt;render('&lt;: while true { } :&gt;', \%vars);
    };
    if($@ =~ /\b ALRM \b/xms) {
        # timeout!
    }
</pre>
<p><i>Does Xslate process text strings, or binary strings?</i></p>
<p>(The meaning of <i>text string</i> and <i>binary string</i> is that of Perl, see perlunifaq.)</p>
<p>Xslate assumes template files to be encoded in &quot;UTF-8&quot; by default, so the output is a text string and template parameters, including values which registered functions return, <b>must</b> be text strings.</p>
<p>However, if you want to process binary strings, you can do so by passing &quot;:bytes&quot; to &quot;input_layer&quot;, although it's not recommended.</p>
<p><i>Why doesn't I cannot access </i><i>$object</i><i>.attr like TT2?</i></p>
<p>Template-Toolkit allows objects (i.e. blessed references) to access its element if the object has no accessor methods, i.e. &quot;[% object.attr %]&quot; might mean &quot;$object-&gt;{attr}&quot;. This behavior breaks encapsulation and hides typos, so Xslate doesn't allow such fallbacks.</p>
<p>If you want to access object attributes, define the accessors of them, or prepare values as a non-object before calling render().</p>
<p><i>Can I load macros in other template files?</i></p>
<p>Not yet. Currently Xslate doesn't support external macros.</p> <h3>Functions, filters and macros</h3>
<p><i>Where are the list of builtin functions?</i></p>
<p>See Text::Xslate::Manual::Builtin.</p>
<p><i>How can I use macros as a callback to high-level functions?</i></p>
<p>Macros are objects that overload &quot;&amp;{}&quot;, the CODE dereference operator, so all you have to do is to call them simply, but don't check their types because they are not a <i>real</i> CODE reference.</p>

<pre>    my $tx = Text::Xslate-&gt;new(
        function =&gt; {
            count =&gt; sub {
                my($a, $cb) = @_;
                # Don't check the type of $cb!
                return scalar grep { $cb-&gt;($_) } @{$a};
            },
        },
    );
    print $tx-&gt;render_string('&lt;: count($a, -&gt; $x { $x &gt;= 50 }) :&gt;',
        { a =&gt; [ 0 .. 100 ] },
    ); # =&gt; 50
</pre> <h3>Web Application Frameworks</h3>
<p><i>How can I use Xslate in </i><i>$my_favorite_WAF</i><i>?</i></p>
<p>There are bridges that integrate Xslate into WAFs:</p>
<ul> <li>Catalyst::View::Xslate for Catalyst</li> <li>MojoX::Renderer::Xslate for Mojolicious</li> <li>Tiffany for general usage</li>
</ul>
<p>There are WAFs which adopt Xslate as the default template engine:</p>
<ul> <li>Amon2</li> <li>Pickles</li>
</ul>
<p><i>Where are examples which use Xslate in Catalyst?</i></p>
<p>There is a real-world project that uses Xslate with Catalyst.</p>
<p>&lt;https://github.com/duckduckgo/community-platform&gt;</p>
<p>Initializing Xslate: &lt;https://github.com/duckduckgo/community-platform/blob/master/lib/DDGC.pm#L268&gt;</p>
<p>Working on: &lt;https://dukgo.com/&gt;</p>
<p>Enjoy!</p> <h3>Development and support</h3>
<p><i>How can I colorize Xslate templates?</i></p>
<p>For &quot;vim&quot; user, there is <i>xslate.vim</i> for Kolon:</p>
<p>&lt;https://github.com/motemen/xslate-vim&gt;</p>
<p>For &quot;emacs&quot; user, there are plugins:</p>
<p>&lt;https://github.com/samvtran/kolon-mode&gt;</p>
<p>&lt;https://github.com/yoshiki/tx-mode&gt;</p>
<p><i>Where can I ask questions?</i></p>
<p>The mailing list is recommended to ask questions.</p>
<p>&lt;http://groups.google.com/group/xslate&gt;</p>
<p>If you find a bug or have a request, creating github issues is better because those tickets are less likely to disappear than the ports in the mailing list.</p>
<p>&lt;https://github.com/xslate/p5-Text-Xslate/issues&gt;</p>
<p><i>I found a bug! What can I do for you?</i></p>
<p>Please make a minimal test case to show the problem clearly. The code is the common language both I and you speak fluently ;)</p> <h2>SEE ALSO</h2>
<p>Text::Xslate</p>
<p>Text::Xslate::Manual</p>
<p>Text::Xslate::Manual::Cookbook</p>
