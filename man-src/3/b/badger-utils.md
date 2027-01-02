---
title: "Badger::Utils(3)"
name: "badger-utils"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-utils/"
description: "Badger::Utils – various utility functions"
---

<p>Badger::Utils – various utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Utils 'blessed params';
    sub example {
        my $self   = shift;
        my $params = params(@_);
        if (blessed $self) {
            print "self is blessed\n";
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a number of utility functions. It also provides access to all of the utility functions in Scalar::Util, List::Util, List::MoreUtils, Hash::Util and Digest::MD5 as a convenience.</p>

<pre>    use Badger::Utils 'blessed reftype first max any all lock_hash md5_hex';
</pre>
<p>The single line of code shown here will import &quot;blessed&quot; and &quot;reftype&quot; from Scalar::Util, &quot;first&quot; and &quot;max&quot; from List::Util, &quot;any&quot; and &quot;all&quot; from List::Util, &quot;lock_hash&quot; from Hash::Util, and &quot;md5_hex&quot; from Digest::MD5.</p>
<p>These modules are loaded on demand so there's no overhead incurred if you don't use them (other than a lookup table so we know where to find them).</p> <h2>EXPORTABLE CONSTANTS</h2> <h3>UTILS</h3>
<p>Exports a &quot;UTILS&quot; constant which contains the name of the &quot;Badger::Utils&quot; class.</p> <h2>EXPORTABLE FUNCTIONS</h2>
<p>&quot;Badger::Utils&quot; can automatically load and export functions defined in the Scalar::Util, List::Util, List::MoreUtils, Hash::Util and Digest::MD5 Perl modules.</p>

<pre>    use Badger::Utils 'blessed max md5_hex'
    # a rather contrived example
    if (blessed $some_ref) {
        print md5_hex(max @some_list);
    }
</pre>
<p>&quot;Badger::Utils&quot; can also automatically load and export functions and constants defined in various other Badger modules. For example, you can use &quot;Badger::Utils&quot; to load the <b>Now()</b> function from Badger::Timestamp.</p>

<pre>    use Badger::Utils 'Now';
    print Now-&gt;year;            # prints the current year
</pre> <h3>Badger::Duration</h3>
<p><i>DURATION</i></p>
<p>An alias for Badger::Duration.</p>
<p><b><i>Duration()</i></b><i></i></p>
<p>A function to create a Badger::Duration object.</p>

<pre>    use Badger::Utils 'Duration';
    my $duration = Duration('2 hours 20 minutes');
    print $duration-&gt;seconds;
</pre> <h3>Badger::Filesystem</h3>
<p><i>FS,</i></p>
<p>An alias for &quot;Badger::Filesystem&quot;.</p>
<p><i>VFS,</i></p>
<p>An alias for &quot;Badger::Filesystem::Virtual&quot;.</p>
<p><b><i>File()</i></b><i></i></p>
<p>A function for creating a Badger::Filesystem::File object.</p>

<pre>    my $f = File('filename');
    print $filename-&gt;modified;
</pre>
<p><b><i>Dir()</i></b><i></i></p>
<p>A function for creating a Badger::Filesystem::Directory object.</p>
<p><b><i>Bin()</i></b><i></i></p>
<p>Returns a Badger::Filesystem::Directory object for the directory in which the current script is located. See <b>Bin()</b> in Badger::Filesystem.</p>
<p><b><i>Cwd()</i></b><i></i></p>
<p>Returns a Badger::Filesystem::Directory object for the current working directory. See <b>Cwd()</b> in Badger::Filesystem.</p> <h3>Badger::Filter</h3>
<p><i>FILTER</i></p>
<p>An alias for &quot;Badger::Filter&quot;.</p>
<p><b><i>Filter()</i></b><i></i></p>
<p>Function for returning a Badger::Filter object for filtering data.</p>

<pre>    my $filter = Filter(
        include =&gt; [ qr/beer/ ],
        exclude =&gt; [ 'root beer' ],
    );
    my @matches = $filter-&gt;accept(
        'beer', 'lite beer', 'root beer', 'soda'
    );
</pre> <h3>Badger::Logic</h3>
<p><i>LOGIC</i></p>
<p>An alias for &quot;Badger::Logic&quot;.</p>
<p><b><i>Logic()</i></b><i>.</i></p>
<p>Function for returning a Badger::Logic object for representing simple logical assertions.</p>

<pre>    my $logic  = Logic('trusted and not banned');
    my $person = {
        trusted =&gt; 1,
        banned  =&gt; 0,
    };
    if ($logic-&gt;evaluate($person)) {
        ...
    }
</pre> <h3>Badger::Timestamp</h3>
<p><i>TIMESTAMP</i></p>
<p>An alias for &quot;Badger::Timestamp&quot;.</p>
<p><i>TS</i></p>
<p>A shorter alias for &quot;Badger::Timestamp&quot;.</p>
<p><b><i>Now()</i></b><i>.</i></p>
<p>Function for returning a Badger::Timestamp object representing the current date and time.</p>

<pre>    print Now-&gt;date;
</pre>
<p><b><i>Timestamp()</i></b><i></i></p>
<p>Function for creating a Badger::Timestamp object.</p>

<pre>    my $stamp = Timestamp('2013-03-19 16:20:00');
    print $stamp-&gt;time;
    print $stamp-&gt;year;
</pre> <h3>Badger::URL</h3>
<p><b><i>URL()</i></b><i></i></p>
<p>Function for creating a Badger::URL object for representing and manipulating a URL.</p>

<pre>    my $url = URL('http://badgerpower.org/example?animal=badger');
    print $url-&gt;path;
    print $url-&gt;query;
    print $url-&gt;server;
</pre> <h3>Text Utility Functions</h3>
<p><i>alternates($text)</i></p>
<p>This function is used internally by the <b>permute_fragments()</b> function. It returns a reference to a list containing the alternates split from $text.</p>

<pre>    alternates('foo|bar');          # returns ['foo','bar']
    alternates('foo');              # returns ['','bar']
</pre>
<p>If the $text doesn't contain the &quot;|&quot; character then it is assumed to be an optional item. A list reference is returned containing the empty string as the first element and the original $text string as the second.</p>
<p><i>camel_case($string) / CamelCase($string)</i></p>
<p>Converts a lower case string where words are separated by underscores (e.g. &quot;like_this_example&quot;) into CamelCase where each word is capitalised and words are joined together (e.g. &quot;LikeThisExample&quot;).</p>
<p>According to Perl convention (and personal preference), we use the lower case form wherever possible. However, Perl's convention also dictates that module names should be in CamelCase. This function performs that conversion.</p>
<p><i>dotid($text)</i></p>
<p>The function returns a lower case representation of the text passed as an argument with all non-word character sequences replaced with dots.</p>

<pre>    print dotid('Foo::Bar');            # foo.bar
</pre>
<p><i>inflect($n, </i><i>$noun</i><i>, </i><i>$format</i><i>, </i><i>$none_word</i><i>)</i></p>
<p>This uses the plurality() function to construct an appropriate string listing the number $n of $noun items.</p>

<pre>    inflect(0, 'package');      # no packages
    inflect(1, 'package');      # 1 package
    inflect(2, 'package');      # 2 packages
</pre>
<p>Or:</p>

<pre>    inflect($n, 'wo(men|man|men');
</pre>
<p>The third optional argument can be used to specify a format string for xprintf to generate the string. The default value is &quot;%s %s&quot;, expecting the number (or word 'no') as the first parameter, followed by the relevant noun as the second.</p>

<pre>    inflect($n, 'item', 'There are &lt;b&gt;%s&lt;/b&gt; %s in your basket');
</pre>
<p>The fourth optional argument can be used to provide a word other than 'no' to be used when $n is zero.</p>

<pre>    inflect(
        $n, 'item',
        'You have %s %s in your basket',
        'none, none more'
    );
</pre>
<p>Please note that this function is intentionally limited. It's sufficient to generate simple headings, summary lines, etc., but isn't intended to be comprehensive or work in languages other than English.</p>
<p><i>numlike($item)</i></p>
<p>This is an alias to the looks_like_number() function defined in Scalar::Util.</p>
<p><i>permute_fragments($text)</i></p>
<p>This function permutes any optional or alternate fragments embedded in parentheses. For example, Badger(X) is permuted as (&quot;Badger&quot;, &quot;BadgerX&quot;) and Badger(X|Y) is permuted as (&quot;BadgerX&quot;, &quot;BadgerY&quot;).</p>

<pre>    permute_fragments('Badger(X)');     # Badger, BadgerX
    permute_fragments('Badger(X|Y)');   # BadgerX, BadgerY
</pre>
<p>Multiple fragments may be embedded. They are expanded in order from left to right, with the rightmost fragments changing most often.</p>

<pre>    permute_fragments('A(1|2):B(3|4)')  # A1:B3, A1:B4, A2:B3, A2:B4
</pre>
<p><i>plural($noun)</i></p>
<p>The function makes a very naive attempt at pluralising the singular noun word passed as an argument.</p>
<p>If the $noun word ends in &quot;ss&quot;, &quot;sh&quot;, &quot;ch&quot; or &quot;x&quot; then &quot;es&quot; will be added to the end of it.</p>

<pre>    print plural('class');      # classes
    print plural('hash');       # hashes
    print plural('patch');      # patches
    print plural('box');        # boxes
</pre>
<p>If it ends in &quot;y&quot; then it will be replaced with &quot;ies&quot;.</p>

<pre>    print plural('party');      # parties
</pre>
<p>In all other cases, &quot;s&quot; will be added to the end of the word.</p>

<pre>    print plural('device');     # devices
</pre>
<p>It will fail miserably on many common words.</p>

<pre>    print plural('woman');      # womans     FAIL!
    print plural('child');      # childs     FAIL!
    print plural('foot');       # foots      FAIL!
</pre>
<p>This function should <i>only</i> be used in cases where the singular noun is known in advance and has a regular form that can be pluralised correctly by the algorithm described above. For example, the Badger::Factory module allows you to specify $ITEM and $ITEMS package variable to provide the singular and plural names of the items that the factory manages.</p>

<pre>    our $ITEM  = 'person';
    our $ITEMS = 'people';
</pre>
<p>If the singular noun is sufficiently regular then the $ITEMS can be omitted and the &quot;plural&quot; function will be used.</p>

<pre>    our $ITEM  = 'codec';       # $ITEMS defaults to 'codecs'
</pre>
<p>In this case we know that &quot;codec&quot; will pluralise correctly to &quot;codecs&quot; and can safely leave $ITEMS undefined.</p>
<p>For more robust pluralisation of English words, you should use the Lingua::EN::Inflect module by Damian Conway. For further information on the difficulties of correctly pluralising English, and details of the implementation of Lingua::EN::Inflect, see Damian's paper &quot;An Algorithmic Approach to English Pluralization&quot; at &lt;http://www.csse.monash.edu.au/~damian/papers/HTML/Plurals.html&gt;</p>
<p><i>plurality($n, </i><i>$noun</i><i>)</i></p>
<p>This function can be used to construct the correct singular or plural form for a given number, $n, of a noun, $noun in the English language. For nouns that pluralise regularly (i.e. via the quick-and-dirty <b>plural()</b> function), the following is sufficient:</p>

<pre>    plurality(0, 'package');      # packages
    plurality(1, 'package');      # package
    plurality(2, 'package');      # packages
</pre>
<p>For nouns that don't pluralise regularly, or where more complicated phrases should be constructed, the alternates for 0, 1 and 2 or more items can be specified in the format expected by <b>permute_fragments()</b>.</p>

<pre>    plurality($n, 'women|woman|women');     # 0 women, 1 woman, 2 women
    plurality($n, 'wo(men|man|men');        # optimised form
</pre>
<p><i>random_name($length,@data)</i></p>
<p>Generates a random name of maximum length $length using any additional seeding data passed as @args. If $length is undefined then the default value in $RANDOM_NAME_LENGTH (32) is used.</p>

<pre>    my $name = random_name();
    my $name = random_name(64);
</pre>
<p><i>textlike($item)</i></p>
<p>Returns true if $item is a non-reference scalar or an object that has an overloaded stringification operator.</p>

<pre>    use Badger::Filesystem 'File';
    use Badger::Utils 'textlike';
    # Badger::Filesystem::File objects have overloaded string operator
    my $file = File('example.txt');
    print $file;                                # example.txt
    print textlike $file ? 'ok' : 'not ok';     # ok
</pre>
<p><i>wrap($text, </i><i>$width</i><i>, </i><i>$indent</i><i>)</i></p>
<p>Simple subroutine to wrap $text to a fixed $width, applying an optional indent of $indent spaces. It uses a trivial algorithm which splits the text into words, then rejoins them as lines. It has an additional hack to recognise the literal sequence '\n' as a magical word indicating a forced newline break. It must be specified as a separate whitespace delimited word.</p>

<pre>    print wrap('Foo \n Bar');
</pre>
<p>If anyone knows how to make Text::Wrap handle this, or knows of a better solution then please let me know.</p>
<p><i>xprintf($format,@args)</i></p>
<p>A wrapper around sprintf() which provides some syntactic sugar for embedding positional parameters.</p>

<pre>    xprintf('The &lt;2&gt; sat on the &lt;1&gt;', 'mat', 'cat');
    xprintf('The &lt;1&gt; costs &lt;2:%.2f&gt;', 'widget', 11.99);
</pre> <h3>Hash Utility Functions</h3>
<p><i>extend($hash, </i><i>$another_hash</i><i>, </i><i>$yet_another_hash</i><i>, ...)</i></p>
<p>This function merges the contents of several hash arrays into one. The first hash array will end up containing the keys and values of all the others.</p>

<pre>    my $one = { a =&gt; 10 };
    my $two = { b =&gt; 20 };
    extend($one, $two);     # $one now contains a and b
</pre>
<p>If you want to create a new hash, simply pass an empty hash in as the first argument.</p>

<pre>    my $mixed = extend(
        { },
        $one.
        $two
    );
</pre>
<p>You can also extend a hash array with named parameters.</p>

<pre>    extend(
        $mixed,
        c =&gt; 30,
        d =&gt; 40,
    );
</pre>
<p>You can mix and match the two calling conventions as long as any hash references come first.</p>

<pre>    extend(
        { },
        $mixed,
        $a,
        $b,
        c =&gt; 30,
        d =&gt; 40,
    );
</pre>
<p><i>merge($hash, </i><i>$another_hash</i><i>, </i><i>$yet_another_hash</i><i>, ...)</i></p>
<p>This function is a version of <b>extend()</b> that merges nested hash arrays to any depth.</p>

<pre>    my $one = {
        a =&gt; 10,
        b =&gt; {
            c =&gt; 20,
            d =&gt; {
                e =&gt; 30,
            }
        },
    };
    my $two = {
        b =&gt; {
            d =&gt; {
                f =&gt; 40
            },
            g =&gt; 50,
        },
        h =&gt; 60
    };
    merge($one, $two);
</pre>
<p>After merging $one will contain:</p>

<pre>    {
        a =&gt; 10,
        b =&gt; {
            c =&gt; 20,
            d =&gt; {
                e =&gt; 30,
                f =&gt; 40
            }
            g =&gt; 50,
        },
        h =&gt; 60
    }
</pre>
<p><i>hash_each($hash,$function)</i></p>
<p>Iterates over each key/value pair in the hash array referenced by the first argument, $hash, calling the function passed as the second argument, $function.</p>
<p>The function is called with 3 arguments: a reference to the hash array, the key of the current item and the value.</p>

<pre>    hash_each(
        { a =&gt; 10, b =&gt; 20 },
        sub {
            my ($hash, $key, $value) = @_;
            print &quot;hash item $key is $value\n&quot;;
        }
    );
</pre> <h3>List Utility Functions</h3>
<p><i>list_each($list,$function)</i></p>
<p>Iterates over each item in the array referenced by the first argument, $list, calling the function passed as the second argument, $function.</p>
<p>The function is called with 3 arguments: a reference to the list, the index of the current index (from 0 to size-1) and the item in the list at that index.</p>

<pre>    list_each(
        [10,20,30],
        sub {
            my ($list, $index, $item) = @_;
            print &quot;list item #$index is $item\n&quot;;
        }
    );
</pre>
<p><i>split_to_list($list)</i></p>
<p>This splits a string of words separated by whitespace (and/or commas) into a list reference. The following are all valid and equivalent:</p>

<pre>    my $list = split_to_list(&quot;foo bar baz&quot;);    # =&gt; ['foo', 'bar', 'baz']
    my $list = split_to_list(&quot;foo,bar,baz&quot;);
    my $list = split_to_list(&quot;foo, bar, baz&quot;);
</pre>
<p>If the argument is already a list then it is returned unmodified.</p> <h3>Object Utility Functions</h3>
<p><i>is_object($class,$object)</i></p>
<p>Returns true if the $object is a blessed reference which isa $class.</p>

<pre>    use Badger::Filesystem 'FS';
    use Badger::Utils 'is_object';
    if (is_object( FS =&gt; $object )) {       # FS == Badger::Filesystem
        print $object, ' isa ', FS, &quot;\n&quot;;
    }
</pre> <h3>Parameter Handling Functions</h3>
<p><i>params(@args)</i></p>
<p>Method to coerce a list of named parameters to a hash array reference. If the first argument is a reference to a hash array then it is returned. Otherwise the arguments are folded into a hash reference.</p>

<pre>    use Badger::Utils 'params';
    params({ a =&gt; 10 });            # { a =&gt; 10 }
    params( a =&gt; 10 );              # { a =&gt; 10 }
</pre>
<p>Pro Tip: If you're getting warnings about an &quot;Odd number of elements in anonymous hash&quot; then try enabling debugging in &quot;Badger::Utils&quot;. To do this, add the following to the start of your program before you've loaded &quot;Badger::Utils&quot;:</p>

<pre>    use Badger::Debug
        modules =&gt; 'Badger::Utils'
</pre>
<p>When debugging is enabled in &quot;Badger::Utils&quot; you'll get a full stack backtrace showing you where the subroutine was called from. e.g.</p>

<pre>    Badger::Utils::self_params() called with an odd number of arguments: &lt;undef&gt;
    #1: Called from Foo::bar in /path/to/Foo/Bar.pm at line 210
    #2: Called from Wam::bam in /path/to/Wam/Bam.pm at line 420
    #3: Called from main in /path/to/your/script.pl at line 217
</pre>
<p><i>self_params(@args)</i></p>
<p>Similar to <b>params()</b> but also expects a $self reference at the start of the argument list.</p>

<pre>    use Badger::Utils 'self_params';
    sub example {
        my ($self, $params) = self_params(@_);
        # do something...
    }
</pre>
<p>If you enable debugging in &quot;Badger::Utils&quot; then you'll get a stack backtrace in the event of an odd number of parameters being passed to this function. See <b>params()</b> for further details.</p>
<p><i>odd_params(@_)</i></p>
<p>This is an internal function used by <b>params()</b> and <b>self_params()</b> to report any attempt to pass an odd number of arguments to either of them. It can be enabled by setting $Badger::Utils::DEBUG to a true value.</p>

<pre>    use Badger::Utils 'params';
    $Badger::Utils::DEBUG = 1;
    my $hash = params( foo =&gt; 10, 20 );    # oops!
</pre>
<p>The above code will raise a warning showing the arguments passed and a stack backtrace, allowing you to easily track down and fix the offending code. Apart from obvious typos like the above, this is most likely to happen if you call a function or methods that returns an empty list. e.g.</p>

<pre>    params(
        foo =&gt; 10,
        bar =&gt; get_the_bar_value(),
    );
</pre>
<p>If get_the_bar_value() returns an empty list then you'll end up with an odd number of elements being passed to params(). You can correct this by providing &quot;undef&quot; as an alternative value. e.g.</p>

<pre>    params(
        foo =&gt; 10,
        bar =&gt; get_the_bar_value() || undef,
    );
</pre> <h3>URI Utility Functions</h3>
<p>The following functions are provided for very simple manipulation of URI paths. You should consider using the URI module for anything non-trivial.</p>
<p><i>join_uri(frag1, frag2, etc)</i></p>
<p>Joins the elements of a URI passed as arguments into a single URI.</p>

<pre>    use Contentity::Utils 'join_uri';
    print join_uri('/foo', 'bar');     # /foo/bar
</pre>
<p><i>resolve_uri(base, frag1, frag2, etc)</i></p>
<p>The first argument is a base URI. The remaining argument(s) are joined (via <b>join_uri()</b>) to construct a relative URI. If the relative URI begins with &quot;/&quot; then it is considered absolute and is returned unchanged. Otherwise it is appended to the base URI.</p>

<pre>    use Contentity::Utils 'resolve_uri';
    print resolve_uri('/foo', 'bar/baz');     # /foo/bar/baz
    print resolve_uri('/foo', '/bar/baz');    # /bar/baz
</pre> <h3>Miscellanesou Utility Functions</h3>
<p><i>module_file($name)</i></p>
<p>Returns the module name passed as an argument as a relative filesystem path suitable for feeding into require()</p>

<pre>    print module_file('My::Module');     # My/Module.pm
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2013 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
