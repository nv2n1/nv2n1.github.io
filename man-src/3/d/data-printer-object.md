---
title: "Data::Printer::Object(3)"
name: "data-printer-object"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer-object/"
description: "Data::Printer::Object – underlying object for Data::Printer"
---

<p>Data::Printer::Object – underlying object for Data::Printer</p> <h2>SYNOPSIS</h2>
<p>Unless you're writing a plugin, or looking for some configuration property details the documentation you want is probably on Data::Printer. Seriously!</p><h2>DESCRIPTION</h2>
<p>This module implements the underlying object used by Data::Printer to parse, format and print Perl data structures.</p>
<p>It is passed to plugins so they can rely on contextual information from the caller like colors, spacing and other options.</p> <h2>COMMON PROPERTIES / ATTRIBUTES</h2> <h3>Scalar Options</h3>
<p><i>show_tainted</i></p>
<p>When set, will detect and let you know of any tainted data (default: 1) Note that this is a no-op unless your script is in taint mode, meaning it's running with different real and effective user/group IDs, or with the -T flag. See perlsec for extra information.</p>
<p><i>show_unicode</i></p>
<p>Whether to label data that has the unicode flag set. (default: 1)</p>
<p><i>show_dualvar</i></p>
<p>Perl can interpret strings as numbers and vice-versa, but that doesn't mean it always gets it right. When this option is set to &quot;lax&quot;, Data::Printer will show both values if they differ. If set to &quot;strict&quot;, it will always show both values, and when set to &quot;off&quot; it will never show the second value. (default: lax)</p>
<p><i>show_lvalue</i></p>
<p>Lets you know whenever a value is an lvalue (default: 1)</p>
<p><i>string_max</i></p>
<p>The maximum number of characters to display in a string. If the string is bigger than that, Data::Printer will trim a part of the string (set by string_preserve) and replace it with the message set on string_overflow. Set &quot;string_max&quot; to 0 to show all characters (default: 4096)</p>
<p><i>string_overflow</i></p>
<p>Message to display once string_max is reached. Defaults to <i>&quot;(...skipping __SKIPPED__ chars...)&quot;</i>.</p>
<p><i>string_preserve</i></p>
<p>When the string has more characters than string_max, this option defines which part of the string to preserve. Can be set to 'begin', 'middle' or 'end'. (default: 'begin')</p>
<p><i>scalar_quotes</i></p>
<p>Which quotation character to use when printing strings (default: &quot;)</p>
<p><i>escape_chars</i></p>
<p>Use this to escape certain characters from strings, which could be useful if your terminal is in a different encoding than the data being printed. Can be set to 'nonascii', 'nonlatin1', 'all' or 'none' (default: none).</p>
<p><i>unicode_charnames</i></p>
<p>whether to use the character's names when escaping unicode (e.g. SNOWMAN instead of \x{2603}) (default: 0)</p>
<p><i>print_escapes</i></p>
<p>Whether to print invisible characters in strings, like \b, \n and \t (default: 0)</p>
<p><i>resolve_scalar_refs</i></p>
<p>If a reference to a scalar value is found more than once, print the resolved value. For example, you may have an object that you reuse to represent 'true' or 'false'. If you have more than one of those in your data, Data::Printer will by default print the second one as a circular reference. When this option is set to true, it will instead resolve the scalar value and keep going. (default: false)</p> <h3>Array Options</h3>
<p><i>array_max</i></p>
<p>The maximum number of array elements to show. If the array is bigger than that, Data::Printer will trim the offending slice (set by array_preserve) and replace it with the message set on array_overflow. Set &quot;array_max&quot; to 0 to show all elements in the array, regardless of array size (default: 100)</p>
<p><i>array_overflow</i></p>
<p>Message to display once array_max is reached. Defaults to &quot;(...skipping __SKIPPED__ items...)&quot;.</p>
<p><i>array_preserve</i></p>
<p>When an array has more elements than array_max, this option defines which part of the array to preserve. Can be set to 'begin', 'middle' or 'end'. (default: 'begin')</p>
<p><i>index</i></p>
<p>When set, shows the index number before each array element. (default: 1)</p> <h3>Hash Options</h3>
<p><i>align_hash</i></p>
<p>If this option is set, hash keys will be vertically aligned by the length of the longest key.</p>
<p>This is better explained with an example, so consider the hash &quot;my %h = ( a =&gt; 123, aaaaaa =&gt; 456 )&quot;. This would be an unaligned output:</p>

<pre>    a =&gt; 123,
    aaaaaa =&gt; 456
</pre>
<p>and this is what it looks like with &quot;align_hash = 1&quot;:</p>

<pre>    a      =&gt; 123,
    aaaaaa =&gt; 456
</pre>
<p>(default: 1)</p>
<p><i>hash_max</i></p>
<p>The maximum number of hash key/value pairs to show. If the hash is bigger than that, Data::Printer will trim the offending slice (set by hash_preserve) and replace it with the message set on hash_overflow. Set &quot;hash_max&quot; to 0 to show all elements in the hash, regardless of the total keys. (default: 100)</p>
<p><i>hash_overflow</i></p>
<p>Message to display once hash_max is reached. Defaults to &quot;(...skipping __SKIPPED__ keys...)&quot;.</p>
<p><i>hash_preserve</i></p>
<p>When a hash has more elements than hash_max, this option defines which part of the hash to preserve. Can be set to 'begin', 'middle' or 'end'. Note that Perl makes no promises regarding key order, so this option only makes sense if keys are sorted. In other words, if you have disabled sort_keys, expect random keys to be shown regardless of which part was preserved. (default: 'begin')</p>
<p><i>hash_separator</i></p>
<p>What to use to separate keys from values. Default is ' ' (three spaces)</p>
<p><i>sort_keys</i></p>
<p>Whether to sort keys when printing the contents of a hash (default: 1)</p>
<p><i>quote_keys</i></p>
<p>Whether to quote hash keys or not. Can be set to 1 (always quote), 0 (never quote) or 'auto' to quote only when a key contains spaces or linebreaks. (default: 'auto')</p> <h3>Caller Information</h3>
<p>Data::Printer can add an informational message to every call to p() or np() if you enable &quot;caller_info&quot;. So for example if you write:</p>

<pre>    my $var = &quot;meep!&quot;;
    p $var, caller_info =&gt; 1;
</pre>
<p>this will output something like:</p>

<pre>    Printing in line 2 of myapp.pl:
    &quot;meep!&quot;
</pre>
<p>The following options let you customize the message and how it is displayed.</p>
<p><i>caller_info</i></p>
<p>Set this option to a true value to display a message next to the data being printed. (default: 0)</p>
<p><i>caller_message</i></p>
<p>What message to print when caller_info is true.</p>
<p>Defaults to &quot;&quot;Printing in line __LINE__ of __FILENAME__&quot;&quot;.</p>
<p>If the special strings &quot;__LINE__&quot;, &quot;__FILENAME__&quot; or &quot;__PACKAGE__&quot; are present in the message, they'll be interpolated into their according value so you can customize the message at will:</p>

<pre>    caller_message = &quot;[__PACKAGE__:__LINE__]&quot;
</pre>
<p><i>caller_message_newline</i></p>
<p>When true, skips a line when printing caller_message. When false, only a single space is added between the message and the data. (default: 1)</p>
<p><i>caller_message_position</i></p>
<p>This option controls where the caller_message will appear in relation to the code being printed. Can be set to 'before' or 'after'. A line is always skipped between the message and the data (either before or after), unless you set caller_message_newline to 0. (default: 'before')</p> <h3>General Options</h3>
<p><i>arrows</i></p>
<p>Data::Printer shows circular references as a data path, indicating where in the data that reference points to. You may use this option to control if/when should it print reference arrows. Possible values are 'all' (e.g &quot;var-&gt;{x}-&gt;[y]-&gt;[z]&quot;), 'first' (&quot;var-&gt;{x}[y][z]&quot;) or 'none' (&quot;var{x}[y][z]&quot;). Default is 'none'.</p>
<p><i>colored</i></p>
<p>Whether to colorize the output or not. Can be set to 1 (always colorize), 0 (never colorize) or 'auto'. Default is 'auto', meaning it will colorize only when printing to STDOUT or STDERR, never to a file or to a variable. The 'auto' setting also respects the &quot;ANSI_COLORS_DISABLED&quot; environment variable.</p>
<p><i>deparse</i></p>
<p>If the data structure contains a subroutine reference (coderef), this option can be set to deparse it and print the underlying code, which hopefully resembles the original source code. (default: 0)</p>
<p><i>coderef_stub</i></p>
<p>If the data structure contains a subroutine reference (coderef) and the 'deparse' option above is set to false, Data::Printer will print this instead. (default: '&quot;sub { ... }&quot;')</p>
<p><i>coderef_undefined</i></p>
<p>If the data structure contains a subroutine reference (coderef) that has not actually been defined at the time of inspection, Data::Printer will print this instead. Set it to '0' to disable this check, in which case Data::Printer will use whatever value you set on coderef_stub above. (default: '&lt;undefined coderef&gt;').</p>
<p><i>end_separator</i></p>
<p>When set, the last item on an array or hash will always contain a trailing separator. (default: 0)</p>
<p><i>show_memsize</i></p>
<p>Set to true and Data::Printer will show the estimate memory size of the data structure being printed. Requires Devel::Size. (default: 0)</p>
<p><i>memsize_unit</i></p>
<p>If show_memsize is on, this option lets you specify the unit in which to show the memory size. Can be set to &quot;b&quot; to show size in bytes, &quot;k&quot; for kilobytes, &quot;m&quot; for megabytes or &quot;auto&quot;, which will use the biggest unit that makes sense. (default: auto)</p>
<p><i>output</i></p>
<p>Where you want the output to be printed. Can be set to the following values:</p>
<ul> <li>'stderr' - outputs to the standard error handle.</li> <li>'stdout' - outputs to the standard output handle.</li> <li>reference to a scalar (e.g. &quot;\$string&quot;) - outputs to the scalar reference.</li> <li>file handle - any open file handle:  <pre>    open my $fh, '&gt;&gt;', '/path/to/some/file.log' or die $!;
    p @{[ 1,2,3 ]}, output =&gt; $fh;
    </pre> </li> <li>file path - if you pass a non-empty string that is not 'stderr' nor 'stdout', Data::Printer will consider it to be a file path and create/append to it automatically for you. So you can do this in your &quot;.dataprinter&quot;:  <pre>    output = /path/to/some/file.log
    </pre> <p>By default, Data::Printer will print to the standard error (stderr).</p> </li>
</ul>
<p><i>max_depth</i></p>
<p>This setting controls how far inside the data structure we should go (default: 0 for no depth limit)</p>
<p><i>return_value</i></p>
<p>Whether the user wants the return value to be a pass-through of the source data ('pass'), the dump content itself ('dump') or nothing at all ('void').</p>
<p>Defaults to 'pass' since version 0.36. <b>NOTE</b>: if you set it to 'dump', make sure it's not the last statement of a subroutine or that, if it is, the sub is only called in void context.</p>
<p><i>separator</i></p>
<p>The separator character(s) to use for arrays and hashes. The default is the comma &quot;,&quot;.</p>
<p><i>show_readonly</i></p>
<p>When this option is set, Data::Printer will let you know whenever a value is read-only. (default: 1)</p>
<p><i>show_refcount</i></p>
<p>Whether to show data refcount it's above 1 (default: 0)</p>
<p><i>show_weak</i></p>
<p>When this option is set, Data::Printer will let you know whenever it finds a weak reference (default: 1)</p>
<p><i>show_tied</i></p>
<p>When set to true, this option will let you know whenever a tied variable is detected, including what is tied to it (default: 1)</p>
<p><i>theme</i></p>

<pre>    theme = Monokai
</pre>
<p>This setting gets/sets the current color theme module. The default theme is Material. Data::Printer ships with several themes for you to choose, and you can create your own theme or use any other from CPAN.</p>
<p><i>warnings</i></p>
<p>If something goes wrong when parsing your data or printing it to the selected output, Data::Printer by default shows you a warning from the standpoint of the actual call to p() or np(). To silence those warnings, set this option to 0.</p> <h3>Class / Object Options</h3>
<p><i>class_method</i></p>
<p>When Data::Printer is printing an object, it first looks for a method named &quot;&quot;_data_printer&quot;&quot; and, if one is found, we call it instead of actually parsing the structure.</p>
<p>This way, module authors can control how Data::Printer outputs their objects the best possible way by simply adding a private method instead of having to write a full filter or even adding Data::Printer as a dependency.</p>
<p>To disable this behavior, simply set this option to false or an empty string. You can also change it to a different name and Data::Printer will look for that instead.</p>
<p><i>class - class properties to override.</i></p>
<p>This &quot;namespace&quot; gets/sets all class properties that are used by the standard class filter that ships with Data::Printer. Note that, if you are using a specific filter for that object, most (if not all) of the settings below will not apply.</p>
<p>In your &quot;.dataprinter&quot; file, the defaults would look like this:</p>

<pre>    class.parents            = 1
    class.linear_isa         = auto
    class.universal          = 0
    class.expand             = 1
    class.stringify          = 1
    class.show_reftype       = 0
    class.show_overloads     = 1
    class.show_methods       = all
    class.sort_methods       = 1
    class.inherited          = public
    class.format_inheritance = lines
    class.parent_filters     = 1
    class.internals          = 1
</pre>
<p>In code, you should use the &quot;class&quot; namespace as a key to a hash reference:</p>

<pre>    use Data::Printer class =&gt; {
        parents            =&gt; 1,
        linear_isa         =&gt; 'auto',
        universal          =&gt; 0,
        expand             =&gt; 1,
        stringify          =&gt; 1,
        show_reftype       =&gt; 0,
        show_overloads     =&gt; 1,
        show_methods       =&gt; 'all',
        sort_methods       =&gt; 1,
        inherited          =&gt; 'public',
        format_inheritance =&gt; 'lines',
        parent_filters     =&gt; 1,
        internals          =&gt; 1,
    };
</pre>
<p>Or inline:</p>

<pre>    p $some_object, class =&gt; { internals =&gt; 1,  ... };
</pre>
<p>parents</p>
<p>When set, shows all superclasses of the object being printed. (default: 1)</p>
<p>linear_isa</p>
<p>This setting controls whether to show the linearized @ISA, which is the order of preference in which the object's methods and attributes are resolved according to its inheritance. Can be set to 1 (always show), 0 (never show) or 'auto', which shows only when the object has more than one superclass. (default: 'auto')</p>
<p>universal</p>
<p>Set this option to 1 to include UNIVERSAL methods to the list of public methods (like &quot;can&quot; and &quot;isa&quot;). (default: 0)</p>
<p>expand</p>
<p>Sets how many levels to descend when printing classes, in case their internals point to other classes. Set this to 0 to never expand any objects, just show their name. Set to any integer number and when Data::Printer reaches that depth, only the class name will be printed. Set to 'all' to always expand objects found inside your object. (default: 1)</p>
<p>stringify</p>
<p>When this option is set, Data::Printer will check if the object being printed contains any methods named &quot;as_string&quot;, &quot;to_string&quot; or &quot;stringify&quot;. If it does, Data::Printer will use it as the object's output instead of the generic class plugin. (default: 1)</p>
<p>show_reftype</p>
<p>If set to a true value, Data::Printer will show the internal reference type of the object. (default: 0)</p>
<p>show_overloads</p>
<p>This option includes a list of all overloads implemented by the object. (default: 1)</p>
<p>show_methods</p>
<p>Controls which of the object's direct methods to show. Can be set to 'none', 'all', 'private' or 'public'. When applicable (Moo, Moose) it will also show attributes and roles. (default: 'all')</p>
<p>sort_methods</p>
<p>When listing methods, attributes and roles, this option will order them alphabetically, rather than on whatever order the list of methods returned. (default: 1)</p>
<p>inherited</p>
<p>Controls which of the object's parent methods to show. Can be set to 'none', 'all', 'private' or 'public'. (default: 'public')</p>
<p>format_inheritance</p>
<p>This option controls how to format the list of methods set by a parent class (and not the class itself). Setting it to 'lines' it will print one line for each parent, like so:</p>

<pre>    public methods (5):
        foo, bar
        Parent::Class:
            baz, meep
        Other::Parent:
            moop
</pre>
<p>Setting it to 'string', it will put all methods on the same line:</p>

<pre>    public methods (5): foo, bar, baz (Parent::Class), meep (Parent::CLass), moop (Other::Parent)
</pre>
<p>Default is: 'lines'.</p>
<p>parent_filters</p>
<p>If there is no filter for the given object's class, there may still be a filter for one of its parent classes. When this option is set, Data::Printer will traverse the object's superclass and use the first filter it finds, if one is present. (default: 1)</p>
<p>internals</p>
<p>Shows the object's internal data structure. (default: 1)</p> <h3>&quot;Shortcuts&quot;</h3>
<p>Some options are so often used together we have created shortcuts for them.</p>
<p><i>as</i></p>

<pre>    p $somevar, as =&gt; 'is this right?';
</pre>
<p>The &quot;&quot;as&quot;&quot; shortcut activates caller_info and sets caller_message to whatever you set it to. It's really useful to quickly differentiate between sequential uses of p().</p>
<p><i>multiline</i></p>

<pre>    p $somevar, multiline =&gt; 0;
</pre>
<p>When set to 0, disables array index and linebreaks, uses ':' as hash separator and '(...)' as overflow for hashes, arrays and strings, and also disables 'caller_message_newline' so any caller message is shown on the same line as the variable being printed. If this is set on a global configuration or on the &quot;.dataprinter&quot; file, Can be &quot;undone&quot; by setting it to &quot;1&quot;.</p>
<p><i>fulldump</i></p>

<pre>    p $somevar, fulldump =&gt; 1;
</pre>
<p>By default, Data::Printer limits the size of string/array/hash dumps to a (hopefully) reasonable size. Still, sometimes you really need to see everything. To completely disable such limits, just set this option to true.</p> <h3>Methods and Accessors for Filter Writers</h3>
<p>The following attributes could be useful if you're writing your own custom filters or maybe even a non-obvious profile. Otherwise, no need to worry about any of them ;)</p>
<p>And make sure to check out the current filter list for real usage examples!</p>
<p><i>indent</i></p>
<p><i>outdent</i></p>
<p><i>newline</i></p>
<p>These methods are used to control the indentation level of the string being created to represent your data. While &quot;indent&quot; and &quot;outdent&quot; respectively increase and decrease the indentation level, &quot;newline&quot; will add a linebreak and position the &quot;cursor&quot; where you are expected to continue your dump string:</p>

<pre>    my $output = $ddp-&gt;newline . 'this is a new line';
    $ddp-&gt;indent;
    $output .= $ddp-&gt;newline . 'this is indented';
    $ddp-&gt;outdent;
    $output .= $ddp-&gt;newline . 'back to our previous indentation!';
</pre>
<p>Unless multiline was set to 0, the code above should print something like:</p>

<pre>    this is a new line
        this is indented
    back to our previous indentation
</pre>
<p><i>extra_config</i></p>
<p>Data::Printer will read and pass-through any unrecognized settings in either your &quot;.dataprinter&quot; file or your inline arguments inside this structure. This is useful to create custom settings for your filters.</p>
<p>While any and all unknown settings will be readable here, we recommend you prepend them with a namespace like &quot;filter_xxx&quot; as those are reserved for filters and thus guaranteed not to colide with any core Data::Printer settings now or in the future.</p>
<p>For example, on the Web filter we have the &quot;expand_headers&quot; option, and even though Data::Printer itself doesn't have this option, we prepend everything with the &quot;filter_web&quot; namespace, either in the config file:</p>

<pre>    filter_web.expand_headers = 1
</pre>
<p>or inline:</p>

<pre>    p $http_response, filters =&gt; ['Web'], filter_web =&gt; { expand_headers =&gt; 1 };
</pre>
<p><i>maybe_colorize( </i><i>$string</i><i>, </i><i>$label</i><i> )</i></p>
<p><i>maybe_colorize( </i><i>$string</i><i>, </i><i>$label</i><i>, </i><i>$default_color</i><i> )</i></p>

<pre>    my $output = $ddp-&gt;maybe_colorize( 12.3, 'number');
</pre>
<p>Instead of simply adding raw content to your dump string, you should wrap it with this method, as it will look up colors on the current theme and print them (or not, depending on whether the terminal supports color or the user has explicitly turned them off).</p>
<p>If you are writing a custom filter and don't want to use the core labels to colorize your content, you may want to set your own label and pass a default color. For example:</p>

<pre>    my $output = $ddp-&gt;maybe_colorize( $data, 'filter_myclass', '#ffccb3' );
</pre>
<p>In the code above, if the user has &quot;colors.filter_myclass&quot; set either on the &quot;.dataprinter&quot; file or the runtime hashref, that one will be used. Otherwise, Data::Printer will use '#ffccb3'.</p>
<p><i>current_depth</i></p>
<p>Shows the current depth level, from 0 onwards.</p>
<p><i>current_name</i></p>
<p>Gets/sets the name for the current posistion, to be printed when the parser visits that data again. E.g. &quot;var[0]{abc}[2]&quot;.</p>
<p><i>parse( </i><i>$data_ref</i><i> )</i></p>
<p><i>parse( </i><i>$data_ref</i><i>, </i><i>%options</i><i> )</i></p>
<p>This method receives a reference to a data structure to parse, and returns the parsed string. It will call each filter and colorize the output accordingly.</p>
<p>Use this inside filters whenever you want to use the result of a parsed data strucure.</p>

<pre>    my $output = $ddp-&gt;parse( [3,2,1] );
</pre>
<p>An optional set of parameters may be passed:</p>
<ul> <li>&quot;force_type =&gt; $type&quot; - forces data to be treated as that type, where $type is the name of the Perl data strucuture as returned by Scalar::Util::reftype (e.g. 'HASH', 'ARRAY' etc). This is used when a filter wants to show the internals of blessed data. Otherwise parse would just call the same filter over and over again.</li> <li>&quot;seen_override =&gt; 1&quot; - Data::Printer::Object tries to remember if it has already seen a data structure before, so it can show the circular reference instead of entenring an infinite loop. However, there are cases when you want to print the same data structure twice, like when you're doing a second pass on a blessed object to print its internals, or if you're using the same object over and over again. This setting overrides the internal counter and prints the same data again. Check unsee below for another way to achieve this.</li>
</ul>
<p><i>parse_as( </i><i>$type</i><i>, </i><i>$data_ref</i><i> )</i></p>
<p>This is a convenience method to force some data to be interpreted as a particular type. It is the same as:</p>

<pre>    $ddp-&gt;parse( $data, force_type =&gt; $type, seen_override =&gt; 1 );
</pre> <h3>unsee( $data )</h3>
<p>Sometimes you are writing a filter for data that you know will be repeated several times, like JSON Boolean objects. To prevent Data::Printer from showing this content as repeated, you can use the &quot;unsee&quot; method to make the current object forget about having ever visited this data.</p> <h2>OBJECT CONSTRUCTION</h2>
<p>You'll most like never need this unless you're planning on extending Data::Printer itself.</p> <h3>new( %options )</h3>
<p>Creates a new Data::Printer::Object instance. It may (optionally) receive a hash or hash reference with custom settings for any of its properties.</p> <h2>SEE ALSO</h2>
<p>Data::Printer</p>
