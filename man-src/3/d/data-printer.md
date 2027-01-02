---
title: "Data::Printer(3)"
name: "data-printer"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer/"
description: "Data::Printer – colored & full-featured pretty print of Perl data structures and objects"
---

<p>Data::Printer – colored &amp; full-featured pretty print of Perl data structures and objects</p> <h2>SYNOPSIS</h2>
<p>Want to see what's inside a variable in a complete, colored and human-friendly way?</p><pre><code>    use DDP;  # same as 'use Data::Printer'
    p $some_var;
    p $some_var, as =&gt; "This label will be printed too!";
    # no need to use '\' before arrays or hashes!
    p @array;
    p %hash;
    # printing anonymous array references:
    p [ $one, $two, $three ]-&gt;@*;    # perl 5.24 or later!
    p @{[ $one, $two, $three ]};     # same, older perls
    &amp;p( [ $one, $two, $three ] );    # same, older perls
    # printing anonymous hash references:
    p { foo =&gt; $foo, bar =&gt; $bar }-&gt;%*;   # perl 5.24 or later!
    p %{{ foo =&gt; $foo, bar =&gt; $bar }};    # same, older perls
    &amp;p( { foo =&gt; $foo, bar =&gt; $bar } );   # same, older perls</code></pre><p>The snippets above will print the contents of the chosen variables to STDERR on your terminal, with colors and a few extra features to help you debug your code.</p><p>If you wish to grab the output and handle it yourself, call np():</p><pre><code>    my $dump = np $var;
    die "this is what happened: " . np %data;</code></pre><p>The np() function is the same as p() but will return the string containing the dump. By default it has no colors, but you can change that easily too.</p><pre><code>That's pretty much it :)</code></pre><p>Data::Printer is fully customizable, even on a per-module basis! Once you figure out your own preferences, create a .dataprinter configuration file for yourself (or one for each project) and Data::Printer will automatically use it!</p><h2>FEATURES</h2>
<p>Here's what Data::Printer offers Perl developers, out of the box:</p>
<ul> <li>Variable dumps designed for <b>easy parsing by the human brain</b>, not a machine.</li> <li><b>Highly customizable</b>, from indentation size to depth level. You can even rename the exported p() function!</li> <li><b>Beautiful (and customizable) colors</b> to highlight variable dumps and make issues stand-out quickly on your console. Comes bundled with several themes for you to pick that work on light and dark terminal backgrounds, and you can create your own as well.</li> <li><b>Filters for specific data structures and objects</b> to make debugging much, much easier. Includes filters for many popular classes from CPAN like JSON::*, URI, HTTP::*, LWP, Digest::*, DBI and DBIx::Class. printing what really matters to developers debugging code. It also lets you create your own custom filters easily.</li> <li>Lets you <b>inspect information that's otherwise difficult to find/debug</b> in Perl 5, like circular references, reference counting (refcount), weak/read-only information, overloaded operators, tainted data, ties, dual vars, even estimated data size - all to help you spot issues with your data like leaks without having to know a lot about internal data structures or install hardcore tools like Devel::Peek and Devel::Gladiator.</li> <li><b>Full support for dumping perl 5.38 native classes</b>.</li> <li>keep your custom settings on a .dataprinter file that allows <b>different options per module</b> being analyzed! You can have <b>one </b><b>&quot;.dataprinter&quot;</b><b> file per project</b>, or default to one in your home directory. You may also create a custom profile class with your preferences and filters and upload it to CPAN.</li> <li><b>output to many different targets</b> like files, variables or open handles (defaults to STDERR). You can send your dumps to the screen or anywhere else, and customize this setting on a per-project or even per-module basis, like print everything from Some::Module to a debug.log file with extra info, and everything else to STDERR.</li> <li><b>Easy to learn, easy to master</b>. Seriously, the synopsis above and the customization section below cover about 90% of all use cases.</li> <li>Works on <b>Perl 5.8 and later</b>. Because you can't control where you debug, we try our best to be compatible with all versions of Perl 5, from the oldest available to the bleeding edge.</li> <li>Best of all? All that with <b>No non-core dependencies</b>, Zero. Nada. So don't worry about adding extra weight to your project, as Data::Printer can be easily added/removed.</li>
</ul> <h2>DESCRIPTION</h2>
<p>The ever-popular Data::Dumper is a fantastic tool, meant to stringify data structures in a way they are suitable for being &quot;eval&quot;'ed back in. The thing is, a lot of people keep using it (and similar ones, like Data::Dump) to print data structures and objects on screen for inspection and debugging, and while you <i>can</i> use those modules for that, it doesn't mean you <i>should</i>.</p>
<p>This is where Data::Printer comes in. It is meant to do one thing and one thing only:</p>
<p><i>format Perl variables and objects to be inspected by a human</i></p>
<p>If you want to serialize/store/restore Perl data structures, this module will NOT help you. Try Storable, Data::Dumper, JSON, or whatever. CPAN is full of such solutions!</p>
<p>Whenever you type &quot;use Data::Printer&quot; or &quot;use DDP&quot;, we export two functions to your namespace:</p> <h3>p()</h3>
<p>This function pretty-prints the contents of whatever variable to STDERR (by default), and will use colors by default if your terminal supports it.</p>

<pre>    p @some_array;
    p %some_hash;
    p $scalar_or_ref;
</pre>
<p>Note that anonymous structures will only work if you postderef them:</p>

<pre>    p [$foo, $bar, $baz]-&gt;@*;
</pre>
<p>you may also deref it manually:</p>

<pre>    p %{{ foo =&gt; $foo }};
</pre>
<p>or prefix p() with &quot;&amp;&quot;:</p>

<pre>    &amp;p( [$foo, $bar, $baz] );    # &amp; (note mandatory parenthesis)
</pre>
<p>You can pass custom options that will work only on that particular call:</p>

<pre>    p @var, as =&gt; &quot;some label&quot;, colored =&gt; 0;
    p %var, show_memsize =&gt; 1;
</pre>
<p>By default, p() prints to STDERR and returns the same variable being dumped. This lets you quickly wrap variables with p() without worrying about changing return values. It means that if you change this:</p>

<pre>    sub foo { my $x = shift + 13; $x }
</pre>
<p>to this:</p>

<pre>    sub foo { my $x = shift + 13; p($x) }
</pre>
<p>The function will still return $x after printing the contents. This form of handling data even allows method chaining, so if you want to inspect what's going on in the middle of this:</p>

<pre>    $object-&gt;foo-&gt;bar-&gt;baz;
</pre>
<p>You can just add &quot;DDP::p&quot; anywhere:</p>

<pre>    $object-&gt;foo-&gt;DDP::p-&gt;bar-&gt;baz; # what happens to $object after -&gt;foo?
</pre>
<p>Check out the customization quick reference section below for all available options, including changing the return type, output target and a lot more.</p> <h3><b>np()</b></h3>
<p>The np() function behaves exactly like p() except it always returns the string containing the dump (thus ignoring any setting regarding dump mode or destination), and contains no colors by default. In fact, the only way to force a colored np() is to pass &quot;colored =&gt; 1&quot; as an argument to each call. It is meant to provide an easy way to fetch the dump and send it to some unsupported target, or appended to some other text (like part of a log message).</p> <h2>CUSTOMIZATION</h2>
<p>There are 3 possible ways to customize Data::Printer:</p>
<p>1. <b>[RECOMMENDED]</b> Creating a &quot;.dataprinter&quot; file either on your home directory or your project's base directory, or both, or wherever you set the &quot;DATAPRINTERRC&quot; environment variable to.</p>
<p>2. Setting custom properties on module load. This will override any setting from your config file on the namespace (package/module) it was called:</p>

<pre>    use DDP max_depth =&gt; 2, deparse =&gt; 1;
</pre>
<p>3. Setting custom properties on the actual call to p() or np(). This overrides all other settings:</p>

<pre>    p $var, show_tainted =&gt; 1, indent =&gt; 2;
</pre> <h3>The .dataprinter configuration file</h3>
<p>The most powerful way to customize Data::Printer is to have a &quot;.dataprinter&quot; file in your home directory or your project's root directory. The format is super simple and can be understood in the example below:</p>

<pre>    # global settings (note that only full line comments are accepted)
    max_depth       = 1
    theme           = Monokai
    class.stringify = 0
    # use quotes if you want spaces to be significant:
    hash_separator  = &quot; =&gt; &quot;
    # You can set rules that apply only to a specific
    # caller module (in this case, MyApp::Some::Module):
    [MyApp::Some::Module]
    max_depth    = 2
    class.expand = 0
    escape_chars = nonlatin1
    [MyApp::Other::Module]
    multiline = 0
    output    = /var/log/myapp/debug.data
    # use 'quiet' to silence all output from p() and np()
    # called from the specified package.
    [MyApp::Yet::Another]
    quiet = 1
</pre>
<p>Note that if you set custom properties as arguments to p() or np(), you should group suboptions as a hashref. So while the &quot;.dataprinter&quot; file has &quot;&quot;class.expand = 0&quot;&quot; and &quot;&quot;class.inherited = none&quot;&quot;, the equivalent code is &quot;&quot;class =&gt; { expand =&gt; 0, inherited =&gt; 'none' }&quot;&quot;.</p>
<p><i>live updating your .dataprinter without restarts</i></p>
<p>Data::Printer 1.1 introduces a new 'live_update' flag that can be set to a positive integer to enable live updates. When this mode is on, Data::Printer will check if the &quot;.dataprinter&quot; file has been updated and, if so, it will reload it. This way you can toggle features on and off and control output verbosity directly from your &quot;.dataprinter&quot; file without needing to change or restart running code.</p> <h3>Properties Quick Reference</h3>
<p>Below are (almost) all available properties and their (hopefully sane) default values. See Data::Printer::Object for further information on each of them:</p>

<pre>    # scalar options
    show_tainted      = 1
    show_unicode      = 1
    show_lvalue       = 1
    print_escapes     = 0
    scalar_quotes     = &quot;
    escape_chars      = none
    string_max        = 4096
    string_preserve   = begin
    string_overflow   = '(...skipping __SKIPPED__ chars...)'
    unicode_charnames = 0
    # array options
    array_max      = 100
    array_preserve = begin
    array_overflow = '(...skipping __SKIPPED__ items...)'
    index          = 1
    # hash options
    hash_max       = 100
    hash_preserve  = begin
    hash_overflow  = '(...skipping __SKIPPED__ keys...)'
    hash_separator = '   '
    align_hash     = 1
    sort_keys      = 1
    quote_keys     = auto
    # general options
    name           = var
    return_value   = pass
    output         = stderr
    use_prototypes = 1
    indent         = 4
    show_readonly  = 1
    show_tied      = 1
    show_dualvar   = lax
    show_weak      = 1
    show_refcount  = 0
    show_memsize   = 0
    memsize_unit   = auto
    separator      = ,
    end_separator  = 0
    caller_info    = 0
    caller_message = 'Printing in line __LINE__ of __FILENAME__'
    max_depth      = 0
    deparse        = 0
    alias          = p
    warnings       = 1
    # colorization (see Colors &amp; Themes below)
    colored = auto
    theme   = Material
    # object output
    class_method             = _data_printer
    class.parents            = 1
    class.linear_isa         = auto
    class.universal          = 1
    class.expand             = 1
    class.stringify          = 1
    class.show_reftype       = 0
    class.show_overloads     = 1
    class.show_methods       = all
    class.sort_methods       = 1
    class.inherited          = none
    class.format_inheritance = string
    class.parent_filters     = 1
    class.internals          = 1
</pre>
<p><i>Settings' shortcuts</i></p>
<ul> <li><b>as</b> - prints a string before the dump. So:  <pre>    p $some_var, as =&gt; 'here!';
    </pre> <p>is a shortcut to:</p>  <pre>    p $some_var, caller_info =&gt; 1, caller_message =&gt; 'here!';
    </pre> </li> <li><b>multiline</b> - lets you create shorter dumps. By setting it to 0, we use a single space as linebreak and disable the array index. Setting it to 1 (the default) goes back to using &quot;\n&quot; as linebreak and restore whatever array index you had originally.</li> <li><b>fulldump</b> - when set to 1, disables all max string/hash/array values. Use this to generate complete (full) dumps of all your content, which is trimmed by default.</li> <li><b>quiet</b> - when set to 1, disables all data parsing and returns as quickly as possible. Use this to disable all output from p() and np() inside a particular package, either from the 'use' call or from .dataprinter. (introduced in version 1.1)</li>
</ul> <h3>Colors &amp; Themes</h3>
<p>Data::Printer lets you set custom colors for pretty much every part of the content being printed. For example, if you want numbers to be shown in bright green, just put &quot;colors.number = #00ff00&quot; on your configuration file.</p>
<p>See Data::Printer::Theme for the full list of labels, ways to represent and customize colors, and even how to group them in your own custom theme.</p>
<p>The colorization is set by the &quot;colored&quot; property. It can be set to 0 (never colorize), 1 (always colorize) or 'auto' (the default), which will colorize p() only when there is no &quot;ANSI_COLORS_DISABLED&quot; environment variable, the output is going to the terminal (STDOUT or STDERR) and your terminal actually supports colors.</p> <h3>Profiles</h3>
<p>You may bundle your settings and filters into a profile module. It works like a configuration file but gives you the power and flexibility to use Perl code to find out what to print and how to print. It also lets you use CPAN to store your preferred settings and install them into your projects just like a regular dependency.</p>

<pre>    use DDP profile =&gt; 'ProfileName';
</pre>
<p>See Data::Printer::Profile for all the ways to load a profile, a list of available profiles and how to make one yourself.</p> <h3>Filters</h3>
<p>Data::Printer works by passing your variable to a different set of filters, depending on whether it's a scalar, a hash, an array, an object, etc. It comes bundled with filters for all native data types (always enabled, but overwritable), including a generic object filter that pretty-prints regular and Moo(se) objects and is even aware of Role::Tiny.</p>
<p>Data::Printer also comes with filter bundles that can be quickly activated to make it easier to debug binary data and many popular CPAN modules that handle date and time, databases (yes, even DBIx::Class), message digests like MD5 and SHA1, and JSON and Web content like HTTP requests and responses.</p>
<p>So much so we recommend everyone to activate all bundled filters by putting the following line on your &quot;.dataprinter&quot; file:</p>

<pre>    filters = ContentType, DateTime, DB, Digest, Web
</pre>
<p>Creating your custom filters is very easy, and you're encouraged to upload them to CPAN. There are many options available under the &quot;Data::Printer::Filter::*&quot; namespace. Check Data::Printer::Filter for more information!</p> <h3>Making your classes DDP-aware (without adding any dependencies!)</h3>
<p>The default object filter will first check if the class implements a sub called '_data_printer()' (or whatever you set the &quot;class_method&quot; option to in your settings). If so, Data::Printer will use it to get the string to print instead of making a regular class dump.</p>
<p>This means you could have the following in one of your classes:</p>

<pre>  sub _data_printer {
      my ($self, $ddp) = @_;
      return 'Hey, no peeking! But foo contains ' . $self-&gt;foo;
  }
</pre>
<p>Notice that <b>you can do this without adding Data::Printer as a dependency</b> to your project! Just write your sub and it will be called with the object to be printed and a $ddp object ready for you. See Data::Printer::Object for how to use it to pretty-print your data.</p>
<p>Finally, if your object implements string overload or provides a method called &quot;to_string&quot;, &quot;as_string&quot; or &quot;stringify&quot;, Data::Printer will use it. To disable this behaviour, set &quot;class.stringify = 0&quot; on your &quot;.dataprinter&quot; file, or call p() with &quot;class =&gt; { stringify =&gt; 0 }&quot;.</p>
<p>Loading a filter for that particular class will of course override these settings.</p> <h2>CAVEATS</h2>
<p>You can't pass more than one variable at a time.</p>

<pre>   p $foo, $bar;       # wrong
   p $foo; p $bar;     # right
</pre>
<p>You can't use it in variable declarations (it will most likely not do what you want):</p>

<pre>    p my @array = qw(a b c d);          # wrong
    my @array = qw(a b c d); p @array;  # right
</pre>
<p>If you pass a nonexistent key/index to DDP using prototypes, they will trigger autovivification:</p>

<pre>    use DDP;
    my %foo;
    p $foo{bar}; # undef, but will create the 'bar' key (with undef)
    my @x;
    p $x[5]; # undef, but will initialize the array with 5 elements (all undef)
</pre>
<p>Slices (both array and hash) must be coerced into actual arrays (or hashes) to properly shown. So if you want to print a slice, instead of doing something like this:</p>

<pre>    p @somevar[1..10]; # WRONG! DON'T DO THIS!
</pre>
<p>try one of those:</p>

<pre>    my @x = @somevar[1..10]; p @x;   # works!
    p [ @somevar[1..0] ]-&gt;@*;        # also works!
    p @{[@somevar[1..0]]};           # this works too!!
</pre>
<p>Finally, as mentioned before, you cannot pass anonymous references on the default mode of &quot;use_prototypes = 1&quot;:</p>

<pre>    p { foo =&gt; 1 };       # wrong!
    p %{{ foo =&gt; 1 }};    # right
    p { foo =&gt; 1 }-&gt;%*;   # right on perl 5.24+
    &amp;p( { foo =&gt; 1 } );   # right, but requires the parenthesis
    sub pp { p @_ };      # wrapping it also lets you use anonymous data.
    use DDP use_prototypes =&gt; 0;
    p { foo =&gt; 1 };   # works, but now p(@foo) will fail, you must always pass a ref,
                      # e.g. p(\@foo)
</pre> <h2>BACKWARDS INCOMPATIBLE CHANGES</h2>
<p>While we make a genuine effort not to break anything on new releases, sometimes we do. To make things easier for people migrating their code, we have aggregated here a list of all incompatible changes since ever:</p>
<ul> <li>1.00 - some defaults changed! Because we added a bunch of new features (including color themes), you may notice some difference on the default output of Data::Printer. Hopefully it's for the best.</li> <li>1.00 - new &quot;.dataprinter&quot; file format. <i>This should only affect you if you have a </i><i>&quot;.dataprinter&quot;</i><i> file.</i> The change was required to avoid calling &quot;eval&quot; on potentially tainted/unknown code. It also provided a much cleaner interface.</li> <li>1.00 - new way of creating external filters. <i>This only affects you if you write or use external filters.</i> Previously, the sub in your &quot;filters&quot; call would get the reference to be parsed and a properties hash. The properties hash has been replaced with a Data::Printer::Object instance, providing much more power and flexibility. Because of that, the filter call does not export p()/np() anymore, replaced by methods in Data::Printer::Object.</li> <li>1.00 - new way to call filters. <i>This affects you if you load your own inline filters</i>. The fix is quick and Data::Printer will generate a warning explaining how to do it. Basically, &quot;filters =&gt; { ... }&quot; became &quot;filters =&gt; [{ ... }]&quot; and you must replace &quot;-external =&gt; [1,2]&quot; with &quot;filters =&gt; [1, 2]&quot;, or &quot;filters =&gt; [1, 2, {...}]&quot; if you also have inline filters. This allowed us much more power and flexibility with filters, and hopefully also makes things clearer.</li> <li>0.36 - p()'s default return value changed from 'dump' to 'pass'. This was a very important change to ensure chained calls and to prevent weird side-effects when p() is the last statement in a sub. Read the full discussion &lt;https://github.com/garu/Data-Printer/issues/16&gt;.</li>
</ul>
<p>Any undocumented change was probably unintended. If you bump into one, please file an issue on Github!</p> <h2>TIPS &amp; TRICKS</h2> <h3>Using p() in some/all of your loaded modules</h3>
<p><i>(contributed by Matt S. Trout (mst))</i></p>
<p>While debugging your software, you may want to use Data::Printer in some or all loaded modules and not bother having to load it in each and every one of them. To do this, in any module loaded by &quot;myapp.pl&quot;, simply write:</p>

<pre>  ::p @myvar;  # note the '::' in front of p()
</pre>
<p>Then call your program like:</p>

<pre>  perl -MDDP myapp.pl
</pre>
<p>This also has the advantage that if you leave one p() call in by accident, it will trigger a compile-time failure without the -M, making it easier to spot :)</p>
<p>If you really want to have p() imported into your loaded modules, use the next tip instead.</p> <h3>Adding p() to all your loaded modules</h3>
<p><i>(contributed by Árpád Szász)</i></p>
<p>If you wish to automatically add Data::Printer's p() function to every loaded module in you app, you can do something like this to your main program:</p>

<pre>    BEGIN {
        {
            no strict 'refs';
            require Data::Printer;
            my $alias = 'p';
            foreach my $package ( keys %main:: ) {
                if ( $package =~ m/::$/ ) {
                    *{ $package . $alias } = \&amp;Data::Printer::p;
                }
            }
        }
    }
</pre>
<p><b>WARNING</b> This will override all locally defined subroutines/methods that are named &quot;p&quot;, if they exist, in every loaded module. If you already have a subroutine named 'p()', be sure to change $alias to something custom.</p>
<p>If you rather avoid namespace manipulation altogether, use the previous tip instead.</p> <h3>Using Data::Printer from the Perl debugger</h3>
<p><i>(contributed by Árpád Szász and Marcel Grünauer (hanekomu))</i></p>
<p>With DB::Pluggable, you can easily set the perl debugger to use Data::Printer to print variable information, replacing the debugger's standard p() function. All you have to do is add these lines to your &quot;.perldb&quot; file:</p>

<pre>  use DB::Pluggable;
  DB::Pluggable-&gt;run_with_config( \'[DataPrinter]' );  # note the '\'
</pre>
<p>Then call the perl debugger as you normally would:</p>

<pre>  perl -d myapp.pl
</pre>
<p>Now Data::Printer's p() command will be used instead of the debugger's!</p>
<p>See perldebug for more information on how to use the perl debugger, and DB::Pluggable for extra functionality and other plugins.</p>
<p>If you can't or don't want to use DB::Pluggable, or simply want to keep the debugger's p() function and add an extended version using Data::Printer (let's call it px() for instance), you can add these lines to your &quot;.perldb&quot; file instead:</p>

<pre>    $DB::alias{px} = 's/px/DB::px/';
    sub px {
        my $expr = shift;
        require Data::Printer;
        print Data::Printer::p($expr);
    }
</pre>
<p>Now, inside the Perl debugger, you can pass as reference to &quot;px&quot; expressions to be dumped using Data::Printer.</p> <h3>Using Data::Printer in a perl shell (REPL)</h3>
<p>Some people really enjoy using a REPL shell to quickly try Perl code. One of the most popular ones out there are Reply and Devel::REPL. If you use them, now you can also see its output with Data::Printer!</p>
<dl> 
<dt>•</dt> 
<dd><b>Reply</b></dd>
</dl>
<p>Just install Reply::Plugin::DataPrinter and add a line with &quot;[DataPrinter]&quot; to your &quot;.replyrc&quot; file. That's it! Next time you run the 'reply' REPL, Data::Printer will be used to dump variables!</p>
<dl> 
<dt>•</dt> 
<dd><b>Devel::REPL</b></dd>
</dl>
<p>Just install Devel::REPL::Plugin::DataPrinter and add the following line to your re.pl configuration file (usually &quot;.re.pl/repl.rc&quot; in your home dir):</p>

<pre>  load_plugin('DataPrinter');
</pre>
<p>The next time you run &quot;re.pl&quot;, it should dump all your REPL using Data::Printer!</p> <h3>Easily rendering Data::Printer's output as HTML</h3>
<p>To turn Data::Printer's output into HTML, you can do something like:</p>

<pre>  use HTML::FromANSI;
  use Data::Printer;
  my $html_output = ansi2html( np($object, colored =&gt; 1) );
</pre>
<p>In the example above, the $html_output variable contains the HTML escaped output of p($object), so you can print it for later inspection or render it (if it's a web app).</p> <h3>Using Data::Printer with Template Toolkit</h3>
<p><i>(contributed by Stephen Thirlwall (sdt))</i></p>
<p>If you use Template Toolkit and want to dump your variables using Data::Printer, install the Template::Plugin::DataPrinter module and load it in your template:</p>

<pre>   [% USE DataPrinter %]
</pre>
<p>The provided methods match those of &quot;Template::Plugin::Dumper&quot;:</p>

<pre>   ansi-colored dump of the data structure in &quot;myvar&quot;:
   [% DataPrinter.dump( myvar ) %]
   html-formatted, colored dump of the same data structure:
   [% DataPrinter.dump_html( myvar ) %]
</pre>
<p>The module allows several customization options, even letting you load it as a complete drop-in replacement for Template::Plugin::Dumper so you don't even have to change your previous templates!</p> <h3>Migrating from Data::Dumper to Data::Printer</h3>
<p>If you are porting your code to use Data::Printer instead of Data::Dumper, you could replace:</p>

<pre>  use Data::Dumper;
</pre>
<p>with something like:</p>

<pre>  use Data::Printer;
  sub Dumper { np @_, colored =&gt; 1 }
</pre>
<p>this sub will accept multiple variables just like Data::Dumper.</p> <h3>Unified interface for Data::Printer and other debug formatters</h3>
<p><i>(contributed by Kevin McGrath (catlgrep))</i></p>
<p>If you want a really unified approach to easily flip between debugging outputs, use Any::Renderer and its plugins, like Any::Renderer::Data::Printer.</p> <h3>Printing stack traces with arguments expanded using Data::Printer</h3>
<p><i>(contributed by Sergey Aleynikov (randir))</i></p>
<p>There are times where viewing the current state of a variable is not enough, and you want/need to see a full stack trace of a function call.</p>
<p>The Devel::PrettyTrace module uses Data::Printer to provide you just that. It exports a bt() function that pretty-prints detailed information on each function in your stack, making it easier to spot any issues!</p> <h3>Troubleshooting apps in real time without changing a single line of your code</h3>
<p><i>(contributed by Marcel Grünauer (hanekomu))</i></p>
<p>dip is a dynamic instrumentation framework for troubleshooting Perl programs, similar to DTrace &lt;http://opensolaris.org/os/community/dtrace/&gt;. In a nutshell, &quot;dip&quot; lets you create probes for certain conditions in your application that, once met, will perform a specific action. Since it uses Aspect-oriented programming, it's very lightweight and you only pay for what you use.</p>
<p>&quot;dip&quot; can be very useful since it allows you to debug your software without changing a single line of your original code. And Data::Printer comes bundled with it, so you can use the p() function to view your data structures too!</p>

<pre>   # Print a stack trace every time the name is changed,
   # except when reading from the database.
   dip -e 'before { print longmess(np $_-&gt;{args}[1], colored =&gt; 1)
   if $_-&gt;{args}[1] } call &quot;MyObj::name&quot; &amp; !cflow(&quot;MyObj::read&quot;)' myapp.pl
</pre>
<p>You can check dip's own documentation for more information and options.</p> <h3>Sample output for color fine-tuning</h3>
<p><i>(contributed by Yanick Champoux (yanick))</i></p>
<p>The &quot;examples/try_me.pl&quot; file included in this distribution has a sample dump with a complex data structure to let you quickly test color schemes.</p> <h2>VERSIONING AND UPDATES</h2>
<p>As of 1.0.0 this module complies with &quot;Major.Minor.Revision&quot; versioning scheme (SemVer), meaning backwards incompatible changes will trigger a new major number, new features without any breaking changes trigger a new minor number, and simple patches trigger a revision number.</p> <h2>CONTRIBUTORS</h2>
<p>Many thanks to everyone who helped design and develop this module with patches, bug reports, wishlists, comments and tests. They are (alphabetically):</p>
<p>Adam Rosenstein, Alexandr Ciornii (chorny), Alexander Hartmaier (abraxxa), Allan Whiteford, Anatoly (Snelius30), Andre Klärner, Andreas König (andk), Andy Bach, Anthony DeRobertis, Árpád Szász, Athanasios Douitsis (aduitsis), Baldur Kristinsson, Benct Philip Jonsson (bpj), brian d foy, Chad Granum (exodist), Chris Prather (perigrin), Curtis Poe (Ovid), David D Lowe (Flimm), David E. Condon (hhg7), David Golden (xdg), David Precious (bigpresh), David Raab, David E. Wheeler (theory), Damien Krotkine (dams), Denis Howe, dirk, Dotan Dimet, Eden Cardim (edenc), Elliot Shank (elliotjs), Elvin Aslanov, Eugen Konkov (KES777), Fernando Corrêa (SmokeMachine), Fitz Elliott, Florian Schlichting (fschlich), Frew Schmidt (frew), GianniGi, Graham Knop (haarg), Graham Todd, Gregory J. Oschwald, grr, Håkon Hægland, Iaroslav O. Kosmina (darviarush), Ivan Bessarabov (bessarabv), J Mash, James E. Keenan (jkeenan), Jarrod Funnell (Timbus), Jay Allen (jayallen), Jay Hannah (jhannah), jcop, Jesse Luehrs (doy), Joel Berger (jberger), John S. Anderson (genehack), Karen Etheridge (ether), Kartik Thakore (kthakore), Kevin Dawson (bowtie), Kevin McGrath (catlgrep), Kip Hampton (ubu), Londran, Marcel Grünauer (hanekomu), Marco Masetti (grubert65), Mark Fowler (Trelane), Martin J. Evans, Matthias Muth, Matt S. Trout (mst), Maxim Vuets, Michael Conrad, Mike Doherty (doherty), Nicolas R (atoomic), Nigel Metheringham (nigelm), Nuba Princigalli (nuba), Olaf Alders (oalders), Paul Evans (LeoNerd), Pedro Melo (melo), Philippe Bruhat (BooK), Przemysław Wesołek (jest), Rebecca Turner (iarna), Renato Cron (renatoCRON), Ricardo Signes (rjbs), Rob Hoelz (hoelzro), Salve J. Nilsen (sjn), sawyer, Sebastian Willing (Sewi), Sébastien Feugère (smonff), Sergey Aleynikov (randir), Slaven Rezić, Stanislaw Pusep (syp), Stephen Thirlwall (sdt), sugyan, Tai Paul, Tatsuhiko Miyagawa (miyagawa), Thomas Sibley (tsibley), Tim Heaney (oylenshpeegul), Toby Inkster (tobyink), Torsten Raudssus (Getty), Tokuhiro Matsuno (tokuhirom), trapd00r, Tsai Chung-Kuan, Veesh Goldman (rabbiveesh), vividsnow, Wesley Dal`Col (blabos), y, Yanick Champoux (yanick).</p>
<p>If I missed your name, please drop me a line!</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2011-2024 Breno G. de Oliveira</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
