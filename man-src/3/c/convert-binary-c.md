---
title: "Convert::Binary::C(3)"
name: "convert-binary-c"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-binary-c/"
description: "Convert::Binary::C – Binary Data Conversion using C Types"
---

<p>Convert::Binary::C – Binary Data Conversion using C Types</p> <h2>SYNOPSIS</h2>
<h3>Simple</h3><pre><code>  use Convert::Binary::C;
  
  #---------------------------------------------
  # Create a new object and parse embedded code
  #---------------------------------------------
  my $c = Convert::Binary::C-&gt;new-&gt;parse(&lt;&lt;ENDC);
  
  enum Month { JAN, FEB, MAR, APR, MAY, JUN,
               JUL, AUG, SEP, OCT, NOV, DEC };
  
  struct Date {
    int        year;
    enum Month month;
    int        day;
  };
  
  ENDC
  
  #-----------------------------------------------
  # Pack Perl data structure into a binary string
  #-----------------------------------------------
  my $date = { year =&gt; 2002, month =&gt; 'DEC', day =&gt; 24 };
  
  my $packed = $c-&gt;pack('Date', $date);</code></pre><h3>Advanced</h3><pre><code>  use Convert::Binary::C;
  use Data::Dumper;
  
  #---------------------
  # Create a new object
  #---------------------
  my $c = Convert::Binary::C-&gt;new(ByteOrder =&gt; 'BigEndian');
  
  #---------------------------------------------------
  # Add include paths and global preprocessor defines
  #---------------------------------------------------
  $c-&gt;Include('/usr/lib/gcc/x86_64-pc-linux-gnu/10.2.0/include',
              '/usr/lib/gcc/x86_64-pc-linux-gnu/10.2.0/include-fixed',
              '/usr/include')
    -&gt;Define(qw( __USE_POSIX __USE_ISOC99=1 ));
  
  #----------------------------------
  # Parse the 'time.h' header file
  #----------------------------------
  $c-&gt;parse_file('time.h');
  
  #---------------------------------------
  # See which files the object depends on
  #---------------------------------------
  print Dumper([$c-&gt;dependencies]);
  
  #-----------------------------------------------------------
  # See if struct timespec is defined and dump its definition
  #-----------------------------------------------------------
  if ($c-&gt;def('struct timespec')) {
    print Dumper($c-&gt;struct('timespec'));
  }
  
  #-------------------------------
  # Create some binary dummy data
  #-------------------------------
  my $data = "binary_test_string";
  
  #--------------------------------------------------------
  # Unpack $data according to 'struct timespec' definition
  #--------------------------------------------------------
  if (length($data) &gt;= $c-&gt;sizeof('timespec')) {
    my $perl = $c-&gt;unpack('timespec', $data);
    print Dumper($perl);
  }
  
  #--------------------------------------------------------
  # See which member lies at offset 5 of 'struct timespec'
  #--------------------------------------------------------
  my $member = $c-&gt;member('timespec', 5);
  print "member('timespec', 5) = '$member'\n";</code></pre><h2>DESCRIPTION</h2>
<p>Convert::Binary::C is a preprocessor and parser for C type definitions. It is highly configurable and supports arbitrarily complex data structures. Its object-oriented interface has &quot;pack&quot; and &quot;unpack&quot; methods that act as replacements for Perl's &quot;pack&quot; and &quot;unpack&quot; and allow one to use C types instead of a string representation of the data structure for conversion of binary data from and to Perl's complex data structures.</p>
<p>Actually, what Convert::Binary::C does is not very different from what a C compiler does, just that it doesn't compile the source code into an object file or executable, but only parses the code and allows Perl to use the enumerations, structs, unions and typedefs that have been defined within your C source for binary data conversion, similar to Perl's &quot;pack&quot; and &quot;unpack&quot;.</p>
<p>Beyond that, the module offers a lot of convenience methods to retrieve information about the C types that have been parsed.</p> <h3>Background and History</h3>
<p>In late 2000 I wrote a real-time debugging interface for an embedded medical device that allowed me to send out data from that device over its integrated Ethernet adapter. The interface was printf()-like, so you could easily send out strings or numbers. But you could also send out what I called <i>arbitrary data</i>, which was intended for arbitrary blocks of the device's memory.</p>
<p>Another part of this real-time debugger was a Perl application running on my workstation that gathered all the messages that were sent out from the embedded device. It printed all the strings and numbers, and hex-dumped the arbitrary data. However, manually parsing a couple of 300 byte hex-dumps of a complex C structure is not only frustrating, but also error-prone and time consuming.</p>
<p>Using &quot;unpack&quot; to retrieve the contents of a C structure works fine for small structures and if you don't have to deal with struct member alignment. But otherwise, maintaining such code can be as awful as deciphering hex-dumps.</p>
<p>As I didn't find anything to solve my problem on the CPAN, I wrote a little module that translated simple C structs into &quot;unpack&quot; strings. It worked, but it was slow. And since it couldn't deal with struct member alignment, I soon found myself adding padding bytes everywhere. So again, I had to maintain two sources, and changing one of them forced me to touch the other one.</p>
<p>All in all, this little module seemed to make my task a bit easier, but it was far from being what I was thinking of:</p>
<ul> <li>A module that could directly use the source I've been coding for the embedded device without any modifications.</li> <li>A module that could be configured to match the properties of the different compilers and target platforms I was using.</li> <li>A module that was fast enough to decode a great amount of binary data even on my slow workstation.</li>
</ul>
<p>I didn't know how to accomplish these tasks until I read something about XS. At least, it seemed as if it could solve my performance problems. However, writing a C parser in C isn't easier than it is in Perl. But writing a C preprocessor from scratch is even worse.</p>
<p>Fortunately enough, after a few weeks of searching I found both, a lean, open-source C preprocessor library, and a reusable YACC grammar for ANSI-C. That was the beginning of the development of Convert::Binary::C in late 2001.</p>
<p>Now, I'm successfully using the module in my embedded environment since long before it appeared on CPAN. From my point of view, it is exactly what I had in mind. It's fast, flexible, easy to use and portable. It doesn't require external programs or other Perl modules.</p> <h3>About this document</h3>
<p>This document describes how to use Convert::Binary::C. A lot of different features are presented, and the example code sometimes uses Perl's more advanced language elements. If your experience with Perl is rather limited, you should know how to use Perl's very good documentation system.</p>
<p>To look up one of the manpages, use the &quot;perldoc&quot; command. For example,</p>

<pre>  perldoc perl
</pre>
<p>will show you Perl's main manpage. To look up a specific Perl function, use &quot;perldoc -f&quot;:</p>

<pre>  perldoc -f map
</pre>
<p>gives you more information about the &quot;map&quot; function. You can also search the FAQ using &quot;perldoc -q&quot;:</p>

<pre>  perldoc -q array
</pre>
<p>will give you everything you ever wanted to know about Perl arrays. But now, let's go on with some real stuff!</p> <h3>Why use Convert::Binary::C?</h3>
<p>Say you want to pack (or unpack) data according to the following C structure:</p>

<pre>  struct foo {
    char ary[3];
    unsigned short baz;
    int bar;
  };
</pre>
<p>You could of course use Perl's &quot;pack&quot; and &quot;unpack&quot; functions:</p>

<pre>  @ary = (1, 2, 3);
  $baz = 40000;
  $bar = -4711;
  $binary = pack 'c3 S i', @ary, $baz, $bar;
</pre>
<p>But this implies that the struct members are byte aligned. If they were long aligned (which is the default for most compilers), you'd have to write</p>

<pre>  $binary = pack 'c3 x S x2 i', @ary, $baz, $bar;
</pre>
<p>which doesn't really increase readability.</p>
<p>Now imagine that you need to pack the data for a completely different architecture with different byte order. You would look into the &quot;pack&quot; manpage again and perhaps come up with this:</p>

<pre>  $binary = pack 'c3 x n x2 N', @ary, $baz, $bar;
</pre>
<p>However, if you try to unpack $foo again, your signed values have turned into unsigned ones.</p>
<p>All this can still be managed with Perl. But imagine your structures get more complex? Imagine you need to support different platforms? Imagine you need to make changes to the structures? You'll not only have to change the C source but also dozens of &quot;pack&quot; strings in your Perl code. This is no fun. And Perl should be fun.</p>
<p>Now, wouldn't it be great if you could just read in the C source you've already written and use all the types defined there for packing and unpacking? That's what Convert::Binary::C does.</p> <h3>Creating a Convert::Binary::C object</h3>
<p>To use Convert::Binary::C just say</p>

<pre>  use Convert::Binary::C;
</pre>
<p>to load the module. Its interface is completely object oriented, so it doesn't export any functions.</p>
<p>Next, you need to create a new Convert::Binary::C object. This can be done by either</p>

<pre>  $c = Convert::Binary::C-&gt;new;
</pre>
<p>or</p>

<pre>  $c = Convert::Binary::C-&gt;new;
</pre>
<p>You can optionally pass configuration options to the constructor as described in the next section.</p> <h3>Configuring the object</h3>
<p>To configure a Convert::Binary::C object, you can either call the &quot;configure&quot; method or directly pass the configuration options to the constructor. If you want to change byte order and alignment, you can use</p>

<pre>  $c-&gt;configure(ByteOrder =&gt; 'LittleEndian',
                Alignment =&gt; 2);
</pre>
<p>or you can change the construction code to</p>

<pre>  $c = Convert::Binary::C-&gt;new(ByteOrder =&gt; 'LittleEndian',
                               Alignment =&gt; 2);
</pre>
<p>Either way, the object will now know that it should use little endian (Intel) byte order and 2-byte struct member alignment for packing and unpacking.</p>
<p>Alternatively, you can use the option names as names of methods to configure the object, like:</p>

<pre>  $c-&gt;ByteOrder('LittleEndian');
</pre>
<p>You can also retrieve information about the current configuration of a Convert::Binary::C object. For details, see the section about the &quot;configure&quot; method.</p> <h3>Parsing C code</h3>
<p>Convert::Binary::C allows two ways of parsing C source. Either by parsing external C header or C source files:</p>

<pre>  $c-&gt;parse_file('header.h');
</pre>
<p>Or by parsing C code embedded in your script:</p>

<pre>  $c-&gt;parse(&lt;&lt;'CCODE');
  struct foo {
    char ary[3];
    unsigned short baz;
    int bar;
  };
  CCODE
</pre>
<p>Now the object $c will know everything about &quot;struct foo&quot;. The example above uses a so-called here-document. It allows one to easily embed multi-line strings in your code. You can find more about here-documents in perldata or perlop.</p>
<p>Since the &quot;parse&quot; and &quot;parse_file&quot; methods throw an exception when a parse error occurs, you usually want to catch these in an &quot;eval&quot; block:</p>

<pre>  eval { $c-&gt;parse_file('header.h') };
  if ($@) {
    # handle error appropriately
  }
</pre>
<p>Perl's special $@ variable will contain an empty string (which evaluates to a false value in boolean context) on success or an error string on failure.</p>
<p>As another feature, &quot;parse&quot; and &quot;parse_file&quot; return a reference to their object on success, just like &quot;configure&quot; does when you're configuring the object. This will allow you to write constructs like this:</p>

<pre>  my $c = eval {
    Convert::Binary::C-&gt;new(Include =&gt; ['/usr/include'])
                      -&gt;parse_file('header.h')
  };
  if ($@) {
    # handle error appropriately
  }
</pre> <h3>Packing and unpacking</h3>
<p>Convert::Binary::C has two methods, &quot;pack&quot; and &quot;unpack&quot;, that act similar to the functions of same denominator in Perl. To perform the packing described in the example above, you could write:</p>

<pre>  $data = {
    ary =&gt; [1, 2, 3],
    baz =&gt; 40000,
    bar =&gt; -4711,
  };
  $binary = $c-&gt;pack('foo', $data);
</pre>
<p>Unpacking will work exactly the same way, just that the &quot;unpack&quot; method will take a byte string as its input and will return a reference to a (possibly very complex) Perl data structure.</p>

<pre>  $binary = get_data_from_memory();
  $data = $c-&gt;unpack('foo', $binary);
</pre>
<p>You can now easily access all of the values:</p>

<pre>  print &quot;foo.ary[1] = $data-&gt;{ary}[1]\n&quot;;
</pre>
<p>Or you can even more conveniently use the Data::Dumper module:</p>

<pre>  use Data::Dumper;
  print Dumper($data);
</pre>
<p>The output would look something like this:</p>

<pre>  $VAR1 = {
    'ary' =&gt; [
      42,
      48,
      100
    ],
    'baz' =&gt; 5000,
    'bar' =&gt; -271
  };
</pre> <h3>Preprocessor configuration</h3>
<p>Convert::Binary::C uses Thomas Pornin's &quot;ucpp&quot; as an internal C preprocessor. It is compliant to ISO-C99, so you don't have to worry about using even weird preprocessor constructs in your code.</p>
<p>If your C source contains includes or depends upon preprocessor defines, you may need to configure the internal preprocessor. Use the &quot;Include&quot; and &quot;Define&quot; configuration options for that:</p>

<pre>  $c-&gt;configure(Include =&gt; ['/usr/include',
                            '/home/mhx/include'],
                Define  =&gt; [qw( NDEBUG FOO=42 )]);
</pre>
<p>If your code uses system includes, it is most likely that you will need to define the symbols that are usually defined by the compiler.</p>
<p>On some operating systems, the system includes require the preprocessor to predefine a certain set of assertions. Assertions are supported by &quot;ucpp&quot;, and you can define them either in the source code using &quot;#assert&quot; or as a property of the Convert::Binary::C object using &quot;Assert&quot;:</p>

<pre>  $c-&gt;configure(Assert =&gt; ['predicate(answer)']);
</pre>
<p>Information about defined macros can be retrieved from the preprocessor as long as its configuration isn't changed. The preprocessor is implicitly reset if you change one of the following configuration options:</p>

<pre>  Include
  Define
  Assert
  HasCPPComments
  HasMacroVAARGS
</pre> <h3>Supported pragma directives</h3>
<p>Convert::Binary::C supports the &quot;pack&quot; pragma to locally override struct member alignment. The supported syntax is as follows:</p>
<dl> 
<dt>#pragma pack( ALIGN )</dt> 
<dd>Sets the new alignment to ALIGN. If ALIGN is 0, resets the alignment to its original value.</dd> 
<dt>#pragma pack</dt> 
<dd>Resets the alignment to its original value.</dd> 
<dt>#pragma pack( push, ALIGN )</dt> 
<dd>Saves the current alignment on a stack and sets the new alignment to ALIGN. If ALIGN is 0, sets the alignment to the default alignment.</dd> 
<dt>#pragma pack( pop )</dt> 
<dd>Restores the alignment to the last value saved on the stack.</dd>
</dl>

<pre>  /*  Example assumes sizeof( short ) == 2, sizeof( long ) == 4.  */
  
  #pragma pack(1)
  
  struct nopad {
    char a;               /* no padding bytes between 'a' and 'b' */
    long b;
  };
  
  #pragma pack            /* reset to &quot;native&quot; alignment          */
  
  #pragma pack( push, 2 )
  
  struct pad {
    char    a;            /* one padding byte between 'a' and 'b' */
    long    b;
  
  #pragma pack( push, 1 )
  
    struct {
      char  c;            /* no padding between 'c' and 'd'       */
      short d;
    }       e;            /* sizeof( e ) == 3                     */
  
  #pragma pack( pop );    /* back to pack( 2 )                    */
  
    long    f;            /* one padding byte between 'e' and 'f' */
  };
  
  #pragma pack( pop );    /* back to &quot;native&quot;                     */
</pre>
<p>The &quot;pack&quot; pragma as it is currently implemented only affects the <i>maximum</i> struct member alignment. There are compilers that also allow one to specify the <i>minimum</i> struct member alignment. This is not supported by Convert::Binary::C.</p> <h3>Automatic configuration using &quot;ccconfig&quot;</h3>
<p>As there are over 20 different configuration options, setting all of them correctly can be a lengthy and tedious task.</p>
<p>The &quot;ccconfig&quot; script, which is bundled with this module, aims at automatically determining the correct compiler configuration by testing the compiler executable. It works for both, native and cross compilers.</p> <h2>UNDERSTANDING TYPES</h2>
<p>This section covers one of the fundamental features of Convert::Binary::C. It's how <i>type expressions</i>, referred to as TYPEs in the method reference, are handled by the module.</p>
<p>Many of the methods, namely &quot;pack&quot;, &quot;unpack&quot;, &quot;sizeof&quot;, &quot;typeof&quot;, &quot;member&quot;, &quot;offsetof&quot;, &quot;def&quot;, &quot;initializer&quot; and &quot;tag&quot;, are passed a TYPE to operate on as their first argument.</p> <h3>Standard Types</h3>
<p>These are trivial. Standard types are simply enum names, struct names, union names, or typedefs. Almost every method that wants a TYPE will accept a standard type.</p>
<p>For enums, structs and unions, the prefixes &quot;enum&quot;, &quot;struct&quot; and &quot;union&quot; are optional. However, if a typedef with the same name exists, like in</p>

<pre>  struct foo {
    int bar;
  };
  
  typedef int foo;
</pre>
<p>you will have to use the prefix to distinguish between the struct and the typedef. Otherwise, a typedef is always given preference.</p> <h3>Basic Types</h3>
<p>Basic types, or atomic types, are &quot;int&quot; or &quot;char&quot;, for example. It's possible to use these basic types without having parsed any code. You can simply do</p>

<pre>  $c = Convert::Binary::C-&gt;new;
  $size = $c-&gt;sizeof('unsigned long');
  $data = $c-&gt;pack('short int', 42);
</pre>
<p>Even though the above works fine, it is not possible to define more complex types on the fly, so</p>

<pre>  $size = $c-&gt;sizeof('struct { int a, b; }');
</pre>
<p>will result in an error.</p>
<p>Basic types are not supported by all methods. For example, it makes no sense to use &quot;member&quot; or &quot;offsetof&quot; on a basic type. Using &quot;typeof&quot; isn't very useful, but supported.</p> <h3>Member Expressions</h3>
<p>This is by far the most complex part, depending on the complexity of your data structures. Any standard type that defines a compound or an array may be followed by a member expression to select only a certain part of the data type. Say you have parsed the following C code:</p>

<pre>  struct foo {
    long type;
    struct {
      short x, y;
    } array[20];
  };
  
  typedef struct foo matrix[8][8];
</pre>
<p>You may want to know the size of the &quot;array&quot; member of &quot;struct foo&quot;. This is quite easy:</p>

<pre>  print $c-&gt;sizeof('foo.array'), &quot; bytes&quot;;
</pre>
<p>will print</p>

<pre>  80 bytes
</pre>
<p>depending of course on the &quot;ShortSize&quot; you configured.</p>
<p>If you wanted to unpack only a single column of &quot;matrix&quot;, that's easy as well (and of course it doesn't matter which index you use):</p>

<pre>  $column = $c-&gt;unpack('matrix[2]', $data);
</pre>
<p>Just like in C, it is possible to use out-of-bounds array indices. This means that, for example, despite &quot;array&quot; is declared to have 20 elements, the following code</p>

<pre>  $size   = $c-&gt;sizeof('foo.array[4711]');
  $offset = $c-&gt;offsetof('foo', 'array[-13]');
</pre>
<p>is perfectly valid and will result in:</p>

<pre>  $size   = 4
  $offset = -44
</pre>
<p>Member expressions can be arbitrarily complex:</p>

<pre>  $type = $c-&gt;typeof('matrix[2][3].array[7].y');
  print &quot;the type is $type&quot;;
</pre>
<p>will, for example, print</p>

<pre>  the type is short
</pre>
<p>Member expressions are also used as the second argument to &quot;offsetof&quot;.</p> <h3>Offsets</h3>
<p>Members returned by the &quot;member&quot; method have an optional offset suffix to indicate that the given offset doesn't point to the start of that member. For example,</p>

<pre>  $member = $c-&gt;member('matrix', 1431);
  print $member;
</pre>
<p>will print</p>

<pre>  [2][0].array[3].y+1
</pre>
<p>If you would use this as a member expression, like in</p>

<pre>  $size = $c-&gt;sizeof(&quot;matrix $member&quot;);
</pre>
<p>the offset suffix will simply be ignored. Actually, it will be ignored for all methods if it's used in the first argument.</p>
<p>When used in the second argument to &quot;offsetof&quot;, it will usually do what you mean, i. e. the offset suffix, if present, will be considered when determining the offset. This behaviour ensures that</p>

<pre>  $member = $c-&gt;member('foo', 43);
  $offset = $c-&gt;offsetof('foo', $member);
  print &quot;'$member' is located at offset $offset of struct foo&quot;;
</pre>
<p>will always correctly set $offset:</p>

<pre>  '.array[8].y+1' is located at offset 43 of struct foo
</pre>
<p>If this is not what you mean, e.g. because you want to know the offset where the member returned by &quot;member&quot; starts, you just have to remove the suffix:</p>

<pre>  $member =~ s/\+\d+$//;
  $offset = $c-&gt;offsetof('foo', $member);
  print &quot;'$member' starts at offset $offset of struct foo&quot;;
</pre>
<p>This would then print:</p>

<pre>  '.array[8].y' starts at offset 42 of struct foo
</pre> <h2>USING TAGS</h2>
<p>In a nutshell, tags are properties that you can attach to types.</p>
<p>You can add tags to types using the &quot;tag&quot; method, and remove them using &quot;tag&quot; or &quot;untag&quot;, for example:</p>

<pre>  # Attach 'Format' and 'Hooks' tags
  $c-&gt;tag('type', Format =&gt; 'String', Hooks =&gt; { pack =&gt; \&amp;rout });
  
  $c-&gt;untag('type', 'Format');  # Remove only 'Format' tag
  $c-&gt;untag('type');            # Remove all tags
</pre>
<p>You can also use &quot;tag&quot; to see which tags are attached to a type, for example:</p>

<pre>  $tags = $c-&gt;tag('type');
</pre>
<p>This would give you:</p>

<pre>  $tags = {
    'Hooks' =&gt; {
      'pack' =&gt; \&amp;rout
    },
    'Format' =&gt; 'String'
  };
</pre>
<p>Currently, there are only a couple of different tags that influence the way data is packed and unpacked. There are probably more tags to come in the future.</p> <h3>The Format Tag</h3>
<p>One of the tags currently available is the &quot;Format&quot; tag. Using this tag, you can tell a Convert::Binary::C object to pack and unpack a certain data type in a special way.</p>
<p>For example, if you have a (fixed length) string type</p>

<pre>  typedef char str_type[40];
</pre>
<p>this type would, by default, be unpacked as an array of &quot;char&quot;s. That's because it <b>is</b> only an array of &quot;char&quot;s, and Convert::Binary::C doesn't know it is actually used as a string.</p>
<p>But you can tell Convert::Binary::C that &quot;str_type&quot; is a C string using the &quot;Format&quot; tag:</p>

<pre>  $c-&gt;tag('str_type', Format =&gt; 'String');
</pre>
<p>This will make &quot;unpack&quot; (and of course also &quot;pack&quot;) treat the binary data like a null-terminated C string:</p>

<pre>  $binary = &quot;Hello World!\n\0 this is just some dummy data&quot;;
  $hello = $c-&gt;unpack('str_type', $binary);
  print $hello;
</pre>
<p>would thusly print:</p>

<pre>  Hello World!
</pre>
<p>Of course, this also works the other way round:</p>

<pre>  use Data::Hexdumper;
  
  $binary = $c-&gt;pack('str_type', &quot;Just another C::B::C hacker&quot;);
  print hexdump(data =&gt; $binary);
</pre>
<p>would print:</p>

<pre>    0x0000 : 4A 75 73 74 20 61 6E 6F 74 68 65 72 20 43 3A 3A : Just.another.C::
    0x0010 : 42 3A 3A 43 20 68 61 63 6B 65 72 00 00 00 00 00 : B::C.hacker.....
    0x0020 : 00 00 00 00 00 00 00 00                         : ........
</pre>
<p>If you want Convert::Binary::C to not interpret the binary data at all, you can set the &quot;Format&quot; tag to &quot;Binary&quot;. This might not be seem very useful, as &quot;pack&quot; and &quot;unpack&quot; would just pass through the unmodified binary data. But you can tag not only whole types, but also compound members. For example</p>

<pre>  $c-&gt;parse(&lt;&lt;ENDC);
  struct packet {
    unsigned short header;
    unsigned short flags;
    unsigned char  payload[28];
  };
  ENDC
  
  $c-&gt;tag('packet.payload', Format =&gt; 'Binary');
</pre>
<p>would allow you to write:</p>

<pre>  read FILE, $payload, $c-&gt;sizeof('packet.payload');
  
  $packet = {
              header  =&gt; 4711,
              flags   =&gt; 0xf00f,
              payload =&gt; $payload,
            };
  
  $binary = $c-&gt;pack('packet', $packet);
  
  print hexdump(data =&gt; $binary);
</pre>
<p>This would print something like:</p>

<pre>    0x0000 : 12 67 F0 0F 6E 6F 0A 6E 6F 0A 6E 6F 0A 6E 6F 0A : .g..no.no.no.no.
    0x0010 : 6E 6F 0A 6E 6F 0A 6E 6F 0A 6E 6F 0A 6E 6F 0A 6E : no.no.no.no.no.n
</pre>
<p>For obvious reasons, it is not allowed to attach a &quot;Format&quot; tag to bitfield members. Trying to do so will result in an exception being thrown by the &quot;tag&quot; method.</p> <h3>The ByteOrder Tag</h3>
<p>The &quot;ByteOrder&quot; tag allows you to override the byte order of certain types or members. The implementation of this tag is considered <b>experimental</b> and may be subject to changes in the future.</p>
<p>Usually it doesn't make much sense to override the byte order, but there may be applications where a sub-structure is packed in a different byte order than the surrounding structure.</p>
<p>Take, for example, the following code:</p>

<pre>  $c = Convert::Binary::C-&gt;new(ByteOrder =&gt; 'BigEndian',
                               OrderMembers =&gt; 1);
  $c-&gt;parse(&lt;&lt;'ENDC');
  
  typedef unsigned short u_16;
  
  struct coords_3d {
    int x, y, z;
  };
  
  struct coords_msg {
    u_16 header;
    u_16 length;
    struct coords_3d coords;
  };
  
  ENDC
</pre>
<p>Assume that while &quot;coords_msg&quot; is big endian, the embedded coordinates &quot;coords_3d&quot; are stored in little endian format for some reason. In C, you'll have to handle this manually.</p>
<p>But using Convert::Binary::C, you can simply attach a &quot;ByteOrder&quot; tag to either the &quot;coords_3d&quot; structure or to the &quot;coords&quot; member of the &quot;coords_msg&quot; structure. Both will work in this case. The only difference is that if you tag the &quot;coords&quot; member, &quot;coords_3d&quot; will only be treated as little endian if you &quot;pack&quot; or &quot;unpack&quot; the &quot;coords_msg&quot; structure. (BTW, you could also tag all members of &quot;coords_3d&quot; individually, but that would be inefficient.)</p>
<p>So, let's attach the &quot;ByteOrder&quot; tag to the &quot;coords&quot; member:</p>

<pre>  $c-&gt;tag('coords_msg.coords', ByteOrder =&gt; 'LittleEndian');
</pre>
<p>Assume the following binary message:</p>

<pre>    0x0000 : 00 2A 00 0C FF FF FF FF 02 00 00 00 2A 00 00 00 : .*..........*...
</pre>
<p>If you unpack this message...</p>

<pre>  $msg = $c-&gt;unpack('coords_msg', $binary);
</pre>
<p>...you will get the following data structure:</p>

<pre>  $msg = {
    'header' =&gt; 42,
    'length' =&gt; 12,
    'coords' =&gt; {
      'x' =&gt; -1,
      'y' =&gt; 2,
      'z' =&gt; 42
    }
  };
</pre>
<p>Without the &quot;ByteOrder&quot; tag, you would get:</p>

<pre>  $msg = {
    'header' =&gt; 42,
    'length' =&gt; 12,
    'coords' =&gt; {
      'x' =&gt; -1,
      'y' =&gt; 33554432,
      'z' =&gt; 704643072
    }
  };
</pre>
<p>The &quot;ByteOrder&quot; tag is a <i>recursive</i> tag, i.e. it applies to all children of the tagged object recursively. Of course, it is also possible to override a &quot;ByteOrder&quot; tag by attaching another &quot;ByteOrder&quot; tag to a child type. Confused? Here's an example. In addition to tagging the &quot;coords&quot; member as little endian, we now tag &quot;coords_3d.y&quot; as big endian:</p>

<pre>  $c-&gt;tag('coords_3d.y', ByteOrder =&gt; 'BigEndian');
  $msg = $c-&gt;unpack('coords_msg', $binary);
</pre>
<p>This will return the following data structure:</p>

<pre>  $msg = {
    'header' =&gt; 42,
    'length' =&gt; 12,
    'coords' =&gt; {
      'x' =&gt; -1,
      'y' =&gt; 33554432,
      'z' =&gt; 42
    }
  };
</pre>
<p>Note that if you tag both a type and a member of that type within a compound, the tag attached to the type itself has higher precedence. Using the example above, if you would attach a &quot;ByteOrder&quot; tag to both &quot;coords_msg.coords&quot; and &quot;coords_3d&quot;, the tag attached to &quot;coords_3d&quot; would always win.</p>
<p>Also note that the &quot;ByteOrder&quot; tag might not work as expected along with bitfields, which is why the implementation is considered experimental. Bitfields are currently <b>not</b> affected by the &quot;ByteOrder&quot; tag at all. This is because the byte order would affect the bitfield layout, and a consistent implementation supporting multiple layouts of the same struct would be quite bulky and probably slow down the whole module.</p>
<p>If you really need the correct behaviour, you can use the following trick:</p>

<pre>  $le = Convert::Binary::C-&gt;new(ByteOrder =&gt; 'LittleEndian');
  
  $le-&gt;parse(&lt;&lt;'ENDC');
  
  typedef unsigned short u_16;
  typedef unsigned long  u_32;
  
  struct message {
    u_16 header;
    u_16 length;
    struct {
      u_32 a;
      u_32 b;
      u_32 c :  7;
      u_32 d :  5;
      u_32 e : 20;
    } data;
  };
  
  ENDC
  
  $be = $le-&gt;clone-&gt;ByteOrder('BigEndian');
  
  $le-&gt;tag('message.data', Format =&gt; 'Binary', Hooks =&gt; {
      unpack =&gt; sub { $be-&gt;unpack('message.data', @_) },
      pack   =&gt; sub { $be-&gt;pack('message.data', @_) },
    });
  
  
  $msg = $le-&gt;unpack('message', $binary);
</pre>
<p>This uses the &quot;Format&quot; and &quot;Hooks&quot; tags along with a big endian &quot;clone&quot; of the original little endian object. It attaches hooks to the little endian object and in the hooks it uses the big endian object to &quot;pack&quot; and &quot;unpack&quot; the binary data.</p> <h3>The Dimension Tag</h3>
<p>The &quot;Dimension&quot; tag allows you to override the declared dimension of an array for packing or unpacking data. The implementation of this tag is considered <b>very experimental</b> and will <b>definitely change</b> in a future release.</p>
<p>That being said, the &quot;Dimension&quot; tag is primarily useful to support variable length arrays. Usually, you have to write the following code for such a variable length array in C:</p>

<pre>  struct c_message
  {
    unsigned count;
    char data[1];
  };
</pre>
<p>So, because you cannot declare an empty array, you declare an array with a single element. If you have a ISO-C99 compliant compiler, you can write this code instead:</p>

<pre>  struct c99_message
  {
    unsigned count;
    char data[];
  };
</pre>
<p>This explicitly tells the compiler that &quot;data&quot; is a flexible array member. Convert::Binary::C already uses this information to handle flexible array members in a special way.</p>
<p>As you can see in the following example, the two types are treated differently:</p>

<pre>  $data = pack 'NC*', 3, 1..8;
  $uc   = $c-&gt;unpack('c_message', $data);
  $uc99 = $c-&gt;unpack('c99_message', $data);
</pre>
<p>This will result in:</p>

<pre>  $uc = {'count' =&gt; 3,'data' =&gt; [1]};
  $uc99 = {'count' =&gt; 3,'data' =&gt; [1,2,3,4,5,6,7,8]};
</pre>
<p>However, only few compilers support ISO-C99, and you probably don't want to change your existing code only to get some extra features when using Convert::Binary::C.</p>
<p>So it is possible to attach a tag to the &quot;data&quot; member of the &quot;c_message&quot; struct that tells Convert::Binary::C to treat the array as if it were flexible:</p>

<pre>  $c-&gt;tag('c_message.data', Dimension =&gt; '*');
</pre>
<p>Now both &quot;c_message&quot; and &quot;c99_message&quot; will behave exactly the same when using &quot;pack&quot; or &quot;unpack&quot;. Repeating the above code:</p>

<pre>  $uc = $c-&gt;unpack('c_message', $data);
</pre>
<p>This will result in:</p>

<pre>  $uc = {'count' =&gt; 3,'data' =&gt; [1,2,3,4,5,6,7,8]};
</pre>
<p>But there's more you can do. Even though it probably doesn't make much sense, you can tag a fixed dimension to an array:</p>

<pre>  $c-&gt;tag('c_message.data', Dimension =&gt; '5');
</pre>
<p>This will obviously result in:</p>

<pre>  $uc = {'count' =&gt; 3,'data' =&gt; [1,2,3,4,5]};
</pre>
<p>A more useful way to use the &quot;Dimension&quot; tag is to set it to the name of a member in the same compound:</p>

<pre>  $c-&gt;tag('c_message.data', Dimension =&gt; 'count');
</pre>
<p>Convert::Binary::C will now use the value of that member to determine the size of the array, so unpacking will result in:</p>

<pre>  $uc = {'count' =&gt; 3,'data' =&gt; [1,2,3]};
</pre>
<p>Of course, you can also tag flexible array members. And yes, it's also possible to use more complex member expressions:</p>

<pre>  $c-&gt;parse(&lt;&lt;ENDC);
  struct msg_header
  {
    unsigned len[2];
  };
  
  struct more_complex
  {
    struct msg_header hdr;
    char data[];
  };
  ENDC
  
  $data = pack 'NNC*', 42, 7, 1 .. 10;
  
  $c-&gt;tag('more_complex.data', Dimension =&gt; 'hdr.len[1]');
  
  $u = $c-&gt;unpack('more_complex', $data);
</pre>
<p>The result will be:</p>

<pre>  $u = {
    'hdr' =&gt; {
      'len' =&gt; [
        42,
        7
      ]
    },
    'data' =&gt; [
      1,
      2,
      3,
      4,
      5,
      6,
      7
    ]
  };
</pre>
<p>By the way, it's also possible to tag arrays that are not embedded inside a compound:</p>

<pre>  $c-&gt;parse(&lt;&lt;ENDC);
  typedef unsigned short short_array[];
  ENDC
  
  $c-&gt;tag('short_array', Dimension =&gt; '5');
  
  $u = $c-&gt;unpack('short_array', $data);
</pre>
<p>Resulting in:</p>

<pre>  $u = [0,42,0,7,258];
</pre>
<p>The final and most powerful way to define a &quot;Dimension&quot; tag is to pass it a subroutine reference. The referenced subroutine can execute whatever code is necessary to determine the size of the tagged array:</p>

<pre>  sub get_size
  {
    my $m = shift;
    return $m-&gt;{hdr}{len}[0] / $m-&gt;{hdr}{len}[1];
  }
  
  $c-&gt;tag('more_complex.data', Dimension =&gt; \&amp;get_size);
  
  $u = $c-&gt;unpack('more_complex', $data);
</pre>
<p>As you can guess from the above code, the subroutine is being passed a reference to hash that stores the already unpacked part of the compound embedding the tagged array. This is the result:</p>

<pre>  $u = {
    'hdr' =&gt; {
      'len' =&gt; [
        42,
        7
      ]
    },
    'data' =&gt; [
      1,
      2,
      3,
      4,
      5,
      6
    ]
  };
</pre>
<p>You can also pass custom arguments to the subroutines by using the &quot;arg&quot; method. This is similar to the functionality offered by the &quot;Hooks&quot; tag.</p>
<p>Of course, all that also works for the &quot;pack&quot; method as well.</p>
<p>However, the current implementation has at least one shortcomings, which is why it's experimental: The &quot;Dimension&quot; tag doesn't impact compound layout. This means that while you can alter the size of an array in the middle of a compound, the offset of the members after that array won't be impacted. I'd rather like to see the layout adapt dynamically, so this is what I'm hoping to implement in the future.</p> <h3>The Hooks Tag</h3>
<p>Hooks are a special kind of tag that can be extremely useful.</p>
<p>Using hooks, you can easily override the way &quot;pack&quot; and &quot;unpack&quot; handle data using your own subroutines. If you define hooks for a certain data type, each time this data type is processed the corresponding hook will be called to allow you to modify that data.</p>
<p><i>Basic Hooks</i></p>
<p>Here's an example. Let's assume the following C code has been parsed:</p>

<pre>  typedef unsigned int u_32;
  typedef u_32         ProtoId;
  typedef ProtoId      MyProtoId;
  
  struct MsgHeader {
    MyProtoId id;
    u_32      len;
  };
  struct String {
    u_32 len;
    char buf[];
  };
</pre>
<p>You could now use the types above and, for example, unpack binary data representing a &quot;MsgHeader&quot; like this:</p>

<pre>  $msg_header = $c-&gt;unpack('MsgHeader', $data);
</pre>
<p>This would give you:</p>

<pre>  $msg_header = {
    'id' =&gt; 42,
    'len' =&gt; 13
  };
</pre>
<p>Instead of dealing with &quot;ProtoId&quot;'s as integers, you would rather like to have them as clear text. You could provide subroutines to convert between clear text and integers:</p>

<pre>  %proto = (
    CATS      =&gt;    1,
    DOGS      =&gt;   42,
    HEDGEHOGS =&gt; 4711,
  );
  
  %rproto = reverse %proto;
  
  sub ProtoId_unpack {
    $rproto{$_[0]} || 'unknown protocol'
  }
  
  sub ProtoId_pack {
    $proto{$_[0]} or die 'unknown protocol'
  }
</pre>
<p>You can now register these subroutines by attaching a &quot;Hooks&quot; tag to &quot;ProtoId&quot; using the &quot;tag&quot; method:</p>

<pre>  $c-&gt;tag('ProtoId', Hooks =&gt; { pack   =&gt; \&amp;ProtoId_pack,
                                unpack =&gt; \&amp;ProtoId_unpack });
</pre>
<p>Doing exactly the same unpack on &quot;MsgHeader&quot; again would now return:</p>

<pre>  $msg_header = {
    'id' =&gt; 'DOGS',
    'len' =&gt; 13
  };
</pre>
<p>Actually, if you don't need the reverse operation, you don't even have to register a &quot;pack&quot; hook. Or, even better, you can have a more intelligent &quot;unpack&quot; hook that creates a dual-typed variable:</p>

<pre>  use Scalar::Util qw(dualvar);
  
  sub ProtoId_unpack2 {
    dualvar $_[0], $rproto{$_[0]} || 'unknown protocol'
  }
  
  $c-&gt;tag('ProtoId', Hooks =&gt; { unpack =&gt; \&amp;ProtoId_unpack2 });
  
  $msg_header = $c-&gt;unpack('MsgHeader', $data);
</pre>
<p>Just as before, this would print</p>

<pre>  $msg_header = {
    'id' =&gt; 'DOGS',
    'len' =&gt; 13
  };
</pre>
<p>but without requiring a &quot;pack&quot; hook for packing, at least as long as you keep the variable dual-typed.</p>
<p>Hooks are usually called with exactly one argument, which is the data that should be processed (see &quot;Advanced Hooks&quot; for details on how to customize hook arguments). They are called in scalar context and expected to return the processed data.</p>
<p>To get rid of registered hooks, you can either undefine only certain hooks</p>

<pre>  $c-&gt;tag('ProtoId', Hooks =&gt; { pack =&gt; undef });
</pre>
<p>or all hooks:</p>

<pre>  $c-&gt;tag('ProtoId', Hooks =&gt; undef);
</pre>
<p>Of course, hooks are not restricted to handling integer values. You could just as well attach hooks for the &quot;String&quot; struct from the code above. A useful example would be to have these hooks:</p>

<pre>  sub string_unpack {
    my $s = shift;
    pack &quot;c$s-&gt;{len}&quot;, @{$s-&gt;{buf}};
  }
  
  sub string_pack {
    my $s = shift;
    return {
      len =&gt; length $s,
      buf =&gt; [ unpack 'c*', $s ],
    }
  }
</pre>
<p>(Don't be confused by the fact that the &quot;unpack&quot; hook uses &quot;pack&quot; and the &quot;pack&quot; hook uses &quot;unpack&quot;. And also see &quot;Advanced Hooks&quot; for a more clever approach.)</p>
<p>While you would normally get the following output when unpacking a &quot;String&quot;</p>

<pre>  $string = {
    'len' =&gt; 12,
    'buf' =&gt; [
      72,
      101,
      108,
      108,
      111,
      32,
      87,
      111,
      114,
      108,
      100,
      33
    ]
  };
</pre>
<p>you could just register the hooks using</p>

<pre>  $c-&gt;tag('String', Hooks =&gt; { pack   =&gt; \&amp;string_pack,
                               unpack =&gt; \&amp;string_unpack });
</pre>
<p>and you would get a nice human-readable Perl string:</p>

<pre>  $string = 'Hello World!';
</pre>
<p>Packing a string turns out to be just as easy:</p>

<pre>  use Data::Hexdumper;
  
  $data = $c-&gt;pack('String', 'Just another Perl hacker,');
  
  print hexdump(data =&gt; $data);
</pre>
<p>This would print:</p>

<pre>    0x0000 : 00 00 00 19 4A 75 73 74 20 61 6E 6F 74 68 65 72 : ....Just.another
    0x0010 : 20 50 65 72 6C 20 68 61 63 6B 65 72 2C          : .Perl.hacker,
</pre>
<p>If you want to find out if or which hooks are registered for a certain type, you can also use the &quot;tag&quot; method:</p>

<pre>  $hooks = $c-&gt;tag('String', 'Hooks');
</pre>
<p>This would return:</p>

<pre>  $hooks = {
    'unpack' =&gt; \&amp;string_unpack,
    'pack' =&gt; \&amp;string_pack
  };
</pre>
<p><i>Advanced Hooks</i></p>
<p>It is also possible to combine hooks with using the &quot;Format&quot; tag. This can be useful if you know better than Convert::Binary::C how to interpret the binary data. In the previous section, we've handled this type</p>

<pre>  struct String {
    u_32 len;
    char buf[];
  };
</pre>
<p>with the following hooks:</p>

<pre>  sub string_unpack {
    my $s = shift;
    pack &quot;c$s-&gt;{len}&quot;, @{$s-&gt;{buf}};
  }
  
  sub string_pack {
    my $s = shift;
    return {
      len =&gt; length $s,
      buf =&gt; [ unpack 'c*', $s ],
    }
  }
  $c-&gt;tag('String', Hooks =&gt; { pack   =&gt; \&amp;string_pack,
                               unpack =&gt; \&amp;string_unpack });
</pre>
<p>As you can see in the hook code, &quot;buf&quot; is expected to be an array of characters. For the &quot;unpack&quot; case Convert::Binary::C first turns the binary data into a Perl array, and then the hook packs it back into a string. The intermediate array creation and destruction is completely useless. Same thing, of course, for the &quot;pack&quot; case.</p>
<p>Here's a clever way to handle this. Just tag &quot;buf&quot; as binary</p>

<pre>  $c-&gt;tag('String.buf', Format =&gt; 'Binary');
</pre>
<p>and use the following hooks instead:</p>

<pre>  sub string_unpack2 {
    my $s = shift;
    substr $s-&gt;{buf}, 0, $s-&gt;{len};
  }
  
  sub string_pack2 {
    my $s = shift;
    return {
      len =&gt; length $s,
      buf =&gt; $s,
    }
  }
  
  $c-&gt;tag('String', Hooks =&gt; { pack   =&gt; \&amp;string_pack2,
                               unpack =&gt; \&amp;string_unpack2 });
</pre>
<p>This will be exactly equivalent to the old code, but faster and probably even much easier to understand.</p>
<p>But hooks are even more powerful. You can customize the arguments that are passed to your hooks and you can use &quot;arg&quot; to pass certain special arguments, such as the name of the type that is currently being processed by the hook.</p>
<p>The following example shows how it is easily possible to peek into the perl internals using hooks.</p>

<pre>  use Config;
  
  $c = Convert::Binary::C-&gt;new(%CC, OrderMembers =&gt; 1);
  $c-&gt;Include([&quot;$Config{archlib}/CORE&quot;, @{$c-&gt;Include}]);
  $c-&gt;parse(&lt;&lt;ENDC);
  #include &quot;EXTERN.h&quot;
  #include &quot;perl.h&quot;
  ENDC
  
  $c-&gt;tag($_, Hooks =&gt; { unpack_ptr =&gt; [\&amp;unpack_ptr,
                                        $c-&gt;arg(qw(SELF TYPE DATA))] })
      for qw( XPVAV XPVHV );
</pre>
<p>First, we add the perl core include path and parse <i>perl.h</i>. Then, we add an &quot;unpack_ptr&quot; hook for a couple of the internal data types.</p>
<p>The &quot;unpack_ptr&quot; and &quot;pack_ptr&quot; hooks are called whenever a pointer to a certain data structure is processed. This is by far the most experimental part of the hooks feature, as this includes <b>any</b> kind of pointer. There's no way for the hook to know the difference between a plain pointer, or a pointer to a pointer, or a pointer to an array (this is because the difference doesn't matter anywhere else in Convert::Binary::C).</p>
<p>But the hook above makes use of another very interesting feature: It uses &quot;arg&quot; to pass special arguments to the hook subroutine. Usually, the hook subroutine is simply passed a single data argument. But using the above definition, it'll get a reference to the calling object (&quot;SELF&quot;), the name of the type being processed (&quot;TYPE&quot;) and the data (&quot;DATA&quot;).</p>
<p>But how does our hook look like?</p>

<pre>  sub unpack_ptr {
    my($self, $type, $ptr) = @_;
    $ptr or return '&lt;NULL&gt;';
    my $size = $self-&gt;sizeof($type);
    $self-&gt;unpack($type, unpack(&quot;P$size&quot;, pack('Q', $ptr)));
  }
</pre>
<p>As you can see, the hook is rather simple. First, it receives the arguments mentioned above. It performs a quick check if the pointer is &quot;NULL&quot; and shouldn't be processed any further. Next, it determines the size of the type being processed. And finally, it'll just use the &quot;P&quot;<i>n</i> unpack template to read from that memory location and recursively call &quot;unpack&quot; to unpack the type. (And yes, this may of course again call other hooks.)</p>
<p>Now, let's test that:</p>

<pre>  my $ref = { foo =&gt; 42, bar =&gt; 4711 };
  my $ptr = hex((&quot;$ref&quot; =~ /\(0x([[:xdigit:]]+)\)$/)[0]);
  
  print Dumper(unpack_ptr($c, 'AV', $ptr));
</pre>
<p>Just for the fun of it, we create a blessed array reference. But how do we get a pointer to the corresponding &quot;AV&quot;? This is rather easy, as the address of the &quot;AV&quot; is just the hex value that appears when using the array reference in string context. So we just grab that and turn it into decimal. All that's left to do is just call our hook, as it can already handle &quot;AV&quot; pointers. And this is what we get:</p>

<pre>  $VAR1 = {
    'sv_any' =&gt; {
      'xmg_stash' =&gt; 0,
      'xmg_u' =&gt; {
        'xmg_magic' =&gt; 0,
        'xmg_hash_index' =&gt; 0
      },
      'xav_fill' =&gt; 2,
      'xav_max' =&gt; 7,
      'xav_alloc' =&gt; 0
    },
    'sv_refcnt' =&gt; 1,
    'sv_flags' =&gt; 536870924,
    'sv_u' =&gt; {
      'svu_pv' =&gt; '94716517508048',
      'svu_iv' =&gt; '94716517508048',
      'svu_uv' =&gt; '94716517508048',
      'svu_nv' =&gt; '4.67961773944475e-310',
      'svu_rv' =&gt; '94716517508048',
      'svu_array' =&gt; '94716517508048',
      'svu_hash' =&gt; '94716517508048',
      'svu_gp' =&gt; '94716517508048',
      'svu_fp' =&gt; '94716517508048'
    }
  };
</pre>
<p>Even though it is rather easy to do such stuff using &quot;unpack_ptr&quot; hooks, you should really know what you're doing and do it with extreme care because of the limitations mentioned above. It's really easy to run into segmentation faults when you're dereferencing pointers that point to memory which you don't own.</p>
<p><i>Performance</i></p>
<p>Using hooks isn't for free. In performance-critical applications you have to keep in mind that hooks are actually perl subroutines and that they are called once for every value of a registered type that is being packed or unpacked. If only about 10% of the values require hooks to be called, you'll hardly notice the difference (if your hooks are implemented efficiently, that is). But if all values would require hooks to be called, that alone could easily make packing and unpacking very slow.</p> <h3>Tag Order</h3>
<p>Since it is possible to attach multiple tags to a single type, the order in which the tags are processed is important. Here's a small table that shows the processing order.</p>

<pre>  pack        unpack
  ---------------------
  Hooks       Format
  Format      ByteOrder
  ByteOrder   Hooks
</pre>
<p>As a general rule, the &quot;Hooks&quot; tag is always the first thing processed when packing data, and the last thing processed when unpacking data.</p>
<p>The &quot;Format&quot; and &quot;ByteOrder&quot; tags are exclusive, but when both are given the &quot;Format&quot; tag wins.</p> <h2>METHODS</h2> <h3>new</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
 
<dt>&quot;new&quot; OPTION1 =&gt; VALUE1, OPTION2 =&gt; VALUE2, ...</dt> 
<dd>The constructor is used to create a new Convert::Binary::C object. You can simply use  <pre>  $c = Convert::Binary::C-&gt;new;
    </pre> <p>without additional arguments to create an object, or you can optionally pass any arguments to the constructor that are described for the &quot;configure&quot; method.</p> </dd>
</dl> <h3>configure</h3>
<dl> 
<dt>&quot;configure&quot;</dt> 
 
<dt>&quot;configure&quot; OPTION</dt> 
 
<dt>&quot;configure&quot; OPTION1 =&gt; VALUE1, OPTION2 =&gt; VALUE2, ...</dt> 
<dd>This method can be used to configure an existing Convert::Binary::C object or to retrieve its current configuration. <p>To configure the object, the list of options consists of key and value pairs and must therefore contain an even number of elements. &quot;configure&quot; (and also &quot;new&quot; if used with configuration options) will throw an exception if you pass an odd number of elements. Configuration will normally look like this:</p>  <pre>  $c-&gt;configure(ByteOrder =&gt; 'BigEndian', IntSize =&gt; 2);
    </pre> <p>To retrieve the current value of a configuration option, you must pass a single argument to &quot;configure&quot; that holds the name of the option, just like</p>  <pre>  $order = $c-&gt;configure('ByteOrder');
    </pre> <p>If you want to get the values of all configuration options at once, you can call &quot;configure&quot; without any arguments and it will return a reference to a hash table that holds the whole object configuration. This can be conveniently used with the Data::Dumper module, for example:</p>  <pre>  use Convert::Binary::C;
  use Data::Dumper;
  
  $c = Convert::Binary::C-&gt;new(Define  =&gt; ['DEBUGGING', 'FOO=123'],
                               Include =&gt; ['/usr/include']);
  
  print Dumper($c-&gt;configure);
    </pre> <p>Which will print something like this:</p>  <pre>  $VAR1 = {
    'DisabledKeywords' =&gt; [],
    'HasCPPComments' =&gt; 1,
    'UnsignedChars' =&gt; 0,
    'LongDoubleSize' =&gt; 16,
    'OrderMembers' =&gt; 1,
    'CompoundAlignment' =&gt; 1,
    'UnsignedBitfields' =&gt; 0,
    'DoubleSize' =&gt; 8,
    'Assert' =&gt; [],
    'PointerSize' =&gt; 8,
    'ByteOrder' =&gt; 'LittleEndian',
    'Warnings' =&gt; 0,
    'LongSize' =&gt; 8,
    'Include' =&gt; [
      '/usr/include'
    ],
    'EnumType' =&gt; 'Integer',
    'EnumSize' =&gt; 4,
    'ShortSize' =&gt; 2,
    'IntSize' =&gt; 4,
    'StdCVersion' =&gt; 199901,
    'HostedC' =&gt; 1,
    'Alignment' =&gt; 1,
    'HasMacroVAARGS' =&gt; 1,
    'KeywordMap' =&gt; {},
    'Define' =&gt; [
      'DEBUGGING',
      'FOO=123'
    ],
    'LongLongSize' =&gt; 8,
    'CharSize' =&gt; 1,
    'FloatSize' =&gt; 4,
    'Bitfields' =&gt; {
      'Engine' =&gt; 'Generic'
    }
  };
    </pre> <p>Since you may not always want to write a &quot;configure&quot; call when you only want to change a single configuration item, you can use any configuration option name as a method name, like:</p>  <pre>  $c-&gt;ByteOrder('LittleEndian') if $c-&gt;IntSize &lt; 4;
    </pre> <p>(Yes, the example doesn't make very much sense... ;-)</p> <p>However, you should keep in mind that configuration methods that can take lists (namely &quot;Include&quot;, &quot;Define&quot; and &quot;Assert&quot;, but not &quot;DisabledKeywords&quot;) may behave slightly different than their &quot;configure&quot; equivalent. If you pass these methods a single argument that is an array reference, the current list will be <b>replaced</b> by the new one, which is just the behaviour of the corresponding &quot;configure&quot; call. So the following are equivalent:</p>  <pre>  $c-&gt;configure(Define =&gt; ['foo', 'bar=123']);
  $c-&gt;Define(['foo', 'bar=123']);
    </pre> <p>But if you pass a list of strings instead of an array reference (which cannot be done when using &quot;configure&quot;), the new list items are <b>appended</b> to the current list, so</p>  <pre>  $c = Convert::Binary::C-&gt;new(Include =&gt; ['/include']);
  $c-&gt;Include('/usr/include', '/usr/local/include');
  print Dumper($c-&gt;Include);
  
  $c-&gt;Include(['/usr/local/include']);
  print Dumper($c-&gt;Include);
    </pre> <p>will first print all three include paths, but finally only &quot;/usr/local/include&quot; will be configured:</p>  <pre>  $VAR1 = [
    '/include',
    '/usr/include',
    '/usr/local/include'
  ];
  $VAR1 = [
    '/usr/local/include'
  ];
    </pre> <p>Furthermore, configuration methods can be chained together, as they return a reference to their object if called as a set method. So, if you like, you can configure your object like this:</p>  <pre>  $c = Convert::Binary::C-&gt;new(IntSize =&gt; 4)
         -&gt;Define(qw( __DEBUG__ DB_LEVEL=3 ))
         -&gt;ByteOrder('BigEndian');
  
  $c-&gt;configure(EnumType =&gt; 'Both', Alignment =&gt; 4)
    -&gt;Include('/usr/include', '/usr/local/include');
    </pre> <p>In the example above, qw( ... ) is the word list quoting operator. It returns a list of all non-whitespace sequences, and is especially useful for configuring preprocessor defines or assertions. The following assignments are equivalent:</p>  <pre>  @array = ('one', 'two', 'three');
  @array = qw(one two three);
    </pre> <p>You can configure the following options. Unknown options, as well as invalid values for an option, will cause the object to throw exceptions.</p> </dd>
</dl> <dl> 
<dt>&quot;IntSize&quot; =&gt; 0 | 1 | 2 | 4 | 8</dt> 
<dd>Set the number of bytes that are occupied by an integer. This is in most cases 2 or 4. If you set it to zero, the size of an integer on the host system will be used. This is also the default unless overridden by &quot;CBC_DEFAULT_INT_SIZE&quot; at compile time.</dd> 
<dt>&quot;CharSize&quot; =&gt; 0 | 1 | 2 | 4 | 8</dt> 
<dd>Set the number of bytes that are occupied by a &quot;char&quot;. This rarely needs to be changed, except for some platforms that don't care about bytes, for example DSPs. If you set this to zero, the size of a &quot;char&quot; on the host system will be used. This is also the default unless overridden by &quot;CBC_DEFAULT_CHAR_SIZE&quot; at compile time.</dd> 
<dt>&quot;ShortSize&quot; =&gt; 0 | 1 | 2 | 4 | 8</dt> 
<dd>Set the number of bytes that are occupied by a short integer. Although integers explicitly declared as &quot;short&quot; should be always 16 bit, there are compilers that make a short 8 bit wide. If you set it to zero, the size of a short integer on the host system will be used. This is also the default unless overridden by &quot;CBC_DEFAULT_SHORT_SIZE&quot; at compile time.</dd> 
<dt>&quot;LongSize&quot; =&gt; 0 | 1 | 2 | 4 | 8</dt> 
<dd>Set the number of bytes that are occupied by a long integer. If set to zero, the size of a long integer on the host system will be used. This is also the default unless overridden by &quot;CBC_DEFAULT_LONG_SIZE&quot; at compile time.</dd> 
<dt>&quot;LongLongSize&quot; =&gt; 0 | 1 | 2 | 4 | 8</dt> 
<dd>Set the number of bytes that are occupied by a long long integer. If set to zero, the size of a long long integer on the host system, or 8, will be used. This is also the default unless overridden by &quot;CBC_DEFAULT_LONG_LONG_SIZE&quot; at compile time.</dd> 
<dt>&quot;FloatSize&quot; =&gt; 0 | 1 | 2 | 4 | 8 | 12 | 16</dt> 
<dd>Set the number of bytes that are occupied by a single precision floating point value. If you set it to zero, the size of a &quot;float&quot; on the host system will be used. This is also the default unless overridden by &quot;CBC_DEFAULT_FLOAT_SIZE&quot; at compile time. For details on floating point support, see &quot;FLOATING POINT VALUES&quot;.</dd> 
<dt>&quot;DoubleSize&quot; =&gt; 0 | 1 | 2 | 4 | 8 | 12 | 16</dt> 
<dd>Set the number of bytes that are occupied by a double precision floating point value. If you set it to zero, the size of a &quot;double&quot; on the host system will be used. This is also the default unless overridden by &quot;CBC_DEFAULT_DOUBLE_SIZE&quot; at compile time. For details on floating point support, see &quot;FLOATING POINT VALUES&quot;.</dd> 
<dt>&quot;LongDoubleSize&quot; =&gt; 0 | 1 | 2 | 4 | 8 | 12 | 16</dt> 
<dd>Set the number of bytes that are occupied by a double precision floating point value. If you set it to zero, the size of a &quot;long double&quot; on the host system, or 12 will be used. This is also the default unless overridden by &quot;CBC_DEFAULT_LONG_DOUBLE_SIZE&quot; at compile time. For details on floating point support, see &quot;FLOATING POINT VALUES&quot;.</dd> 
<dt>&quot;PointerSize&quot; =&gt; 0 | 1 | 2 | 4 | 8</dt> 
<dd>Set the number of bytes that are occupied by a pointer. This is in most cases 2 or 4. If you set it to zero, the size of a pointer on the host system will be used. This is also the default unless overridden by &quot;CBC_DEFAULT_PTR_SIZE&quot; at compile time.</dd> 
<dt>&quot;EnumSize&quot; =&gt; -1 | 0 | 1 | 2 | 4 | 8</dt> 
<dd>Set the number of bytes that are occupied by an enumeration type. On most systems, this is equal to the size of an integer, which is also the default. However, for some compilers, the size of an enumeration type depends on the size occupied by the largest enumerator. So the size may vary between 1 and 8. If you have  <pre>  enum foo {
    ONE = 100, TWO = 200
  };
    </pre> <p>this will occupy one byte because the enum can be represented as an unsigned one-byte value. However,</p>  <pre>  enum foo {
    ONE = -100, TWO = 200
  };
    </pre> <p>will occupy two bytes, because the -100 forces the type to be signed, and 200 doesn't fit into a signed one-byte value. Therefore, the type used is a signed two-byte value. If this is the behaviour you need, set the EnumSize to 0.</p> <p>Some compilers try to follow this strategy, but don't care whether the enumeration has signed values or not. They always declare an enum as signed. On such a compiler, given</p>  <pre>  enum one { ONE = -100, TWO = 100 };
  enum two { ONE =  100, TWO = 200 };
    </pre> <p>enum &quot;one&quot; will occupy only one byte, while enum &quot;two&quot; will occupy two bytes, even though it could be represented by a unsigned one-byte value. If this is the behaviour of your compiler, set EnumSize to -1.</p> </dd> 
<dt>&quot;Alignment&quot; =&gt; 0 | 1 | 2 | 4 | 8 | 16</dt> 
<dd>Set the struct member alignment. This option controls where padding bytes are inserted between struct members. It globally sets the alignment for all structs/unions. However, this can be overridden from within the source code with the common &quot;pack&quot; pragma as explained in &quot;Supported pragma directives&quot;. The default alignment is 1, which means no padding bytes are inserted. A setting of 0 means <i>native</i> alignment, i.e. the alignment of the system that Convert::Binary::C has been compiled on. You can determine the native properties using the &quot;native&quot; function. <p>The &quot;Alignment&quot; option is similar to the &quot;-Zp[n]&quot; option of the Intel compiler. It globally specifies the maximum boundary to which struct members are aligned. Consider the following structure and the sizes of &quot;char&quot;, &quot;short&quot;, &quot;long&quot; and &quot;double&quot; being 1, 2, 4 and 8, respectively.</p>  <pre>  struct align {
    char   a;
    short  b, c;
    long   d;
    double e;
  };
    </pre> <p>With an alignment of 1 (the default), the struct members would be packed tightly:</p>  <pre>  0   1   2   3   4   5   6   7   8   9  10  11  12
  +---+---+---+---+---+---+---+---+---+---+---+---+
  | a |   b   |   c   |       d       |             ...
  +---+---+---+---+---+---+---+---+---+---+---+---+
  
     12  13  14  15  16  17
      +---+---+---+---+---+
  ...     e               |
      +---+---+---+---+---+
    </pre> <p>With an alignment of 2, the struct members larger than one byte would be aligned to 2-byte boundaries, which results in a single padding byte between &quot;a&quot; and &quot;b&quot;.</p>  <pre>  0   1   2   3   4   5   6   7   8   9  10  11  12
  +---+---+---+---+---+---+---+---+---+---+---+---+
  | a | * |   b   |   c   |       d       |         ...
  +---+---+---+---+---+---+---+---+---+---+---+---+
  
     12  13  14  15  16  17  18
      +---+---+---+---+---+---+
  ...         e               |
      +---+---+---+---+---+---+
    </pre> <p>With an alignment of 4, the struct members of size 2 would be aligned to 2-byte boundaries and larger struct members would be aligned to 4-byte boundaries:</p>  <pre>  0   1   2   3   4   5   6   7   8   9  10  11  12
  +---+---+---+---+---+---+---+---+---+---+---+---+
  | a | * |   b   |   c   | * | * |       d       | ...
  +---+---+---+---+---+---+---+---+---+---+---+---+
  
     12  13  14  15  16  17  18  19  20
      +---+---+---+---+---+---+---+---+
  ... |               e               |
      +---+---+---+---+---+---+---+---+
    </pre> <p>This layout of the struct members allows the compiler to generate optimized code because aligned members can be accessed more easily by the underlying architecture.</p> <p>Finally, setting the alignment to 8 will align &quot;double&quot;s to 8-byte boundaries:</p>  <pre>  0   1   2   3   4   5   6   7   8   9  10  11  12
  +---+---+---+---+---+---+---+---+---+---+---+---+
  | a | * |   b   |   c   | * | * |       d       | ...
  +---+---+---+---+---+---+---+---+---+---+---+---+
  
     12  13  14  15  16  17  18  19  20  21  22  23  24
      +---+---+---+---+---+---+---+---+---+---+---+---+
  ... | * | * | * | * |               e               |
      +---+---+---+---+---+---+---+---+---+---+---+---+
    </pre> <p>Further increasing the alignment does not alter the layout of our structure, as only members larger that 8 bytes would be affected.</p> <p>The alignment of a structure depends on its largest member and on the setting of the &quot;Alignment&quot; option. With &quot;Alignment&quot; set to 2, a structure holding a &quot;long&quot; would be aligned to a 2-byte boundary, while a structure containing only &quot;char&quot;s would have no alignment restrictions. (Unfortunately, that's not the whole story. See the &quot;CompoundAlignment&quot; option for details.)</p> <p>Here's another example. Assuming 8-byte alignment, the following two structs will both have a size of 16 bytes:</p>  <pre>  struct one {
    char   c;
    double d;
  };
  
  struct two {
    double d;
    char   c;
  };
    </pre> <p>This is clear for &quot;struct one&quot;, because the member &quot;d&quot; has to be aligned to an 8-byte boundary, and thus 7 padding bytes are inserted after &quot;c&quot;. But for &quot;struct two&quot;, the padding bytes are inserted <b>at the end</b> of the structure, which doesn't make much sense immediately. However, it makes perfect sense if you think about an array of &quot;struct two&quot;. Each &quot;double&quot; has to be aligned to an 8-byte boundary, an thus each array element would have to occupy 16 bytes. With that in mind, it would be strange if a &quot;struct two&quot; variable would have a different size. And it would make the widely used construct</p>  <pre>  struct two array[] = { {1.0, 0}, {2.0, 1} };
  int elements = sizeof(array) / sizeof(struct two);
    </pre> <p>impossible.</p> <p>The alignment behaviour described here seems to be common for all compilers. However, not all compilers have an option to configure their default alignment.</p> </dd> 
<dt>&quot;CompoundAlignment&quot; =&gt; 0 | 1 | 2 | 4 | 8 | 16</dt> 
<dd>Usually, the alignment of a compound (i.e. a &quot;struct&quot; or a &quot;union&quot;) depends only on its largest member and on the setting of the &quot;Alignment&quot; option. There are, however, architectures and compilers where compounds can have different alignment constraints. <p>For most platforms and compilers, the alignment constraint for compounds is 1 byte. That is, on most platforms</p>  <pre>  struct onebyte {
    char byte;
  };
    </pre> <p>will have an alignment of 1 and also a size of 1. But if you take an ARM architecture, the above &quot;struct onebyte&quot; will have an alignment of 4, and thus also a size of 4.</p> <p>You can configure this by setting &quot;CompoundAlignment&quot; to 4. This will ensure that the alignment of compounds is always 4.</p> <p>Setting &quot;CompoundAlignment&quot; to 0 means <i>native</i> compound alignment, i.e. the compound alignment of the system that Convert::Binary::C has been compiled on. You can determine the native properties using the &quot;native&quot; function.</p> <p>There are also compilers for certain platforms that allow you to adjust the compound alignment. If you're not aware of the fact that your compiler/architecture has a compound alignment other than 1, strange things can happen. If, for example, the compound alignment is 2 and you have something like</p>  <pre>  typedef unsigned char U8;
  
  struct msg_head {
    U8 cmd;
    struct {
      U8 hi;
      U8 low;
    } crc16;
    U8 len;
  };
    </pre> <p>there will be one padding byte inserted before the embedded &quot;crc16&quot; struct and after the &quot;len&quot; member, which is most probably not what was intended:</p>  <pre>  0     1     2     3     4     5     6
  +-----+-----+-----+-----+-----+-----+
  | cmd |  *  | hi  | low | len |  *  |
  +-----+-----+-----+-----+-----+-----+
    </pre> <p>Note that both &quot;#pragma pack&quot; and the &quot;Alignment&quot; option can override &quot;CompoundAlignment&quot;. If you set &quot;CompoundAlignment&quot; to 4, but &quot;Alignment&quot; to 2, compounds will actually be aligned on 2-byte boundaries.</p> </dd> 
<dt>&quot;ByteOrder&quot; =&gt; 'BigEndian' | 'LittleEndian'</dt> 
<dd>Set the byte order for integers larger than a single byte. Little endian (Intel, least significant byte first) and big endian (Motorola, most significant byte first) byte order are supported. The default byte order is the same as the byte order of the host system unless overridden by &quot;CBC_DEFAULT_BYTEORDER&quot; at compile time.</dd> 
<dt>&quot;EnumType&quot; =&gt; 'Integer' | 'String' | 'Both'</dt> 
<dd>This option controls the type that enumeration constants will have in data structures returned by the &quot;unpack&quot; method. If you have the following definitions:  <pre>  typedef enum {
    SUNDAY, MONDAY, TUESDAY, WEDNESDAY,
    THURSDAY, FRIDAY, SATURDAY
  } Weekday;
  
  typedef enum {
    JANUARY, FEBRUARY, MARCH, APRIL, MAY, JUNE, JULY,
    AUGUST, SEPTEMBER, OCTOBER, NOVEMBER, DECEMBER
  } Month;
  
  typedef struct {
    int     year;
    Month   month;
    int     day;
    Weekday weekday;
  } Date;
    </pre> <p>and a byte string that holds a packed Date struct, then you'll get the following results from a call to the &quot;unpack&quot; method.</p> </dd>
</dl> <dl> 
<dt>&quot;Integer&quot;</dt> 
<dd>Enumeration constants are returned as plain integers. This is fast, but may be not very useful. It is also the default.  <pre>  $date = {
    'year' =&gt; 2002,
    'month' =&gt; 0,
    'day' =&gt; 7,
    'weekday' =&gt; 1
  };
    </pre> </dd> 
<dt>&quot;String&quot;</dt> 
<dd>Enumeration constants are returned as strings. This will create a string constant for every unpacked enumeration constant and thus consumes more time and memory. However, the result may be more useful.  <pre>  $date = {
    'year' =&gt; 2002,
    'month' =&gt; 'JANUARY',
    'day' =&gt; 7,
    'weekday' =&gt; 'MONDAY'
  };
    </pre> </dd> 
<dt>&quot;Both&quot;</dt> 
<dd>Enumeration constants are returned as double typed scalars. If evaluated in string context, the enumeration constant will be a string, if evaluated in numeric context, the enumeration constant will be an integer.  <pre>  $date = $c-&gt;EnumType('Both')-&gt;unpack('Date', $binary);
  
  printf &quot;Weekday = %s (%d)\n\n&quot;, $date-&gt;{weekday},
                                  $date-&gt;{weekday};
  
  if ($date-&gt;{month} == 0) {
    print &quot;It's $date-&gt;{month}, happy new year!\n\n&quot;;
  }
  
  print Dumper($date);
    </pre> <p>This will print:</p>  <pre>  Weekday = MONDAY (1)
  
  It's JANUARY, happy new year!
  
  $VAR1 = {
    'year' =&gt; 2002,
    'month' =&gt; 'JANUARY',
    'day' =&gt; 7,
    'weekday' =&gt; 'MONDAY'
  };
    </pre> </dd>
</dl> 
<dl> 
<dt>&quot;DisabledKeywords&quot; =&gt; [ KEYWORDS ]</dt> 
<dd>This option allows you to selectively deactivate certain keywords in the C parser. Some C compilers don't have the complete ANSI keyword set, i.e. they don't recognize the keywords &quot;const&quot; or &quot;void&quot;, for example. If you do  <pre>  typedef int void;
    </pre> <p>on such a compiler, this will usually be ok. But if you parse this with an ANSI compiler, it will be a syntax error. To parse the above code correctly, you have to disable the &quot;void&quot; keyword in the Convert::Binary::C parser:</p>  <pre>  $c-&gt;DisabledKeywords([qw( void )]);
    </pre> <p>By default, the Convert::Binary::C parser will recognize the keywords &quot;inline&quot; and &quot;restrict&quot;. If your compiler doesn't have these new keywords, it usually doesn't matter. Only if you're using the keywords as identifiers, like in</p>  <pre>  typedef struct inline {
    int a, b;
  } restrict;
    </pre> <p>you'll have to disable these ISO-C99 keywords:</p>  <pre>  $c-&gt;DisabledKeywords([qw( inline restrict )]);
    </pre> <p>The parser allows you to disable the following keywords:</p>  <pre>  asm
  auto
  const
  double
  enum
  extern
  float
  inline
  long
  register
  restrict
  short
  signed
  static
  unsigned
  void
  volatile
    </pre> </dd> 
<dt>&quot;KeywordMap&quot; =&gt; { KEYWORD =&gt; TOKEN, ... }</dt> 
<dd>This option allows you to add new keywords to the parser. These new keywords can either be mapped to existing tokens or simply ignored. For example, recent versions of the GNU compiler recognize the keywords &quot;__signed__&quot; and &quot;__extension__&quot;. The first one obviously is a synonym for &quot;signed&quot;, while the second one is only a marker for a language extension. <p>Using the preprocessor, you could of course do the following:</p>  <pre>  $c-&gt;Define(qw( __signed__=signed __extension__= ));
    </pre> <p>However, the preprocessor symbols could be undefined or redefined in the code, and</p>  <pre>  #ifdef __signed__
  # undef __signed__
  #endif
  
  typedef __extension__ __signed__ long long s_quad;
    </pre> <p>would generate a parse error, because &quot;__signed__&quot; is an unexpected identifier.</p> <p>Instead of utilizing the preprocessor, you'll have to create mappings for the new keywords directly in the parser using &quot;KeywordMap&quot;. In the above example, you want to map &quot;__signed__&quot; to the built-in C keyword &quot;signed&quot; and ignore &quot;__extension__&quot;. This could be done with the following code:</p>  <pre>  $c-&gt;KeywordMap({ __signed__    =&gt; 'signed',
                   __extension__ =&gt; undef });
    </pre> <p>You can specify any valid identifier as hash key, and either a valid C keyword or &quot;undef&quot; as hash value. Having configured the object that way, you could parse even</p>  <pre>  #ifdef __signed__
  # undef __signed__
  #endif
  
  typedef __extension__ __signed__ long long s_quad;
    </pre> <p>without problems.</p> <p>Note that &quot;KeywordMap&quot; and &quot;DisabledKeywords&quot; perfectly work together. You could, for example, disable the &quot;signed&quot; keyword, but still have &quot;__signed__&quot; mapped to the original &quot;signed&quot; token:</p>  <pre>  $c-&gt;configure(DisabledKeywords =&gt; [ 'signed' ],
                KeywordMap       =&gt; { __signed__  =&gt; 'signed' });
    </pre> <p>This would allow you to define</p>  <pre>  typedef __signed__ long signed;
    </pre> <p>which would normally be a syntax error because &quot;signed&quot; cannot be used as an identifier.</p> </dd> 
<dt>&quot;UnsignedChars&quot; =&gt; 0 | 1</dt> 
<dd>Use this boolean option if you want characters to be unsigned if specified without an explicit &quot;signed&quot; or &quot;unsigned&quot; type specifier. By default, characters are signed.</dd> 
<dt>&quot;UnsignedBitfields&quot; =&gt; 0 | 1</dt> 
<dd>Use this boolean option if you want bitfields to be unsigned if specified without an explicit &quot;signed&quot; or &quot;unsigned&quot; type specifier. By default, bitfields are signed.</dd> 
<dt>&quot;Warnings&quot; =&gt; 0 | 1</dt> 
<dd>Use this boolean option if you want warnings to be issued during the parsing of source code. Currently, warnings are only reported by the preprocessor, so don't expect the output to cover everything. <p>By default, warnings are turned off and only errors will be reported. However, even these errors are turned off if you run without the &quot;-w&quot; flag.</p> </dd> 
<dt>&quot;HasCPPComments&quot; =&gt; 0 | 1</dt> 
<dd>Use this option to turn C++ comments on or off. By default, C++ comments are enabled. Disabling C++ comments may be necessary if your code includes strange things like:  <pre>  one = 4 //* &lt;- divide */ 4;
  two = 2;
    </pre> <p>With C++ comments, the above will be interpreted as</p>  <pre>  one = 4
  two = 2;
    </pre> <p>which will obviously be a syntax error, but without C++ comments, it will be interpreted as</p>  <pre>  one = 4 / 4;
  two = 2;
    </pre> <p>which is correct.</p> </dd> 
<dt>&quot;HasMacroVAARGS&quot; =&gt; 0 | 1</dt> 
<dd>Use this option to turn the &quot;__VA_ARGS__&quot; macro expansion on or off. If this is enabled (which is the default), you can use variable length argument lists in your preprocessor macros.  <pre>  #define DEBUG( ... )  fprintf( stderr, __VA_ARGS__ )
    </pre> <p>There's normally no reason to turn that feature off.</p> </dd> 
<dt>&quot;StdCVersion&quot; =&gt; undef | INTEGER</dt> 
<dd>Use this option to change the value of the preprocessor's predefined &quot;__STDC_VERSION__&quot; macro. When set to &quot;undef&quot;, the macro will not be defined.</dd> 
<dt>&quot;HostedC&quot; =&gt; undef | 0 | 1</dt> 
<dd>Use this option to change the value of the preprocessor's predefined &quot;__STDC_HOSTED__&quot; macro. When set to &quot;undef&quot;, the macro will not be defined.</dd> 
<dt>&quot;Include&quot; =&gt; [ INCLUDES ]</dt> 
<dd>Use this option to set the include path for the internal preprocessor. The option value is a reference to an array of strings, each string holding a directory that should be searched for includes.</dd> 
<dt>&quot;Define&quot; =&gt; [ DEFINES ]</dt> 
<dd>Use this option to define symbols in the preprocessor. The option value is, again, a reference to an array of strings. Each string can be either just a symbol or an assignment to a symbol. This is completely equivalent to what the &quot;-D&quot; option does for most preprocessors. <p>The following will define the symbol &quot;FOO&quot; and define &quot;BAR&quot; to be 12345:</p>  <pre>  $c-&gt;configure(Define =&gt; [qw( FOO BAR=12345 )]);
    </pre> </dd> 
<dt>&quot;Assert&quot; =&gt; [ ASSERTIONS ]</dt> 
<dd>Use this option to make assertions in the preprocessor. If you don't know what assertions are, don't be concerned, since they're deprecated anyway. They are, however, used in some system's include files. The value is an array reference, just like for the macro definitions. Only the way the assertions are defined is a bit different and mimics the way they are defined with the &quot;#assert&quot; directive:  <pre>  $c-&gt;configure(Assert =&gt; ['foo(bar)']);
    </pre> </dd> 
<dt>&quot;OrderMembers&quot; =&gt; 0 | 1</dt> 
<dd>When using &quot;unpack&quot; on compounds and iterating over the returned hash, the order of the compound members is generally not preserved due to the nature of hash tables. It is not even guaranteed that the order is the same between different runs of the same program. This can be very annoying if you simply use to dump your data structures and the compound members always show up in a different order. <p>By setting &quot;OrderMembers&quot; to a non-zero value, all hashes returned by &quot;unpack&quot; are tied to a class that preserves the order of the hash keys. This way, all compound members will be returned in the correct order just as they are defined in your C code.</p>  <pre>  use Convert::Binary::C;
  use Data::Dumper;
  
  $c = Convert::Binary::C-&gt;new-&gt;parse(&lt;&lt;'ENDC');
  struct test {
    char one;
    char two;
    struct {
      char never;
      char change;
      char this;
      char order;
    } three;
    char four;
  };
  ENDC
  
  $data = &quot;Convert&quot;;
  
  $u1 = $c-&gt;unpack('test', $data);
  $c-&gt;OrderMembers(1);
  $u2 = $c-&gt;unpack('test', $data);
  
  print Data::Dumper-&gt;Dump([$u1, $u2], [qw(u1 u2)]);
    </pre> <p>This will print something like:</p>  <pre>  $u1 = {
    'one' =&gt; 67,
    'two' =&gt; 111,
    'three' =&gt; {
      'never' =&gt; 110,
      'change' =&gt; 118,
      'this' =&gt; 101,
      'order' =&gt; 114
    },
    'four' =&gt; 116
  };
  $u2 = {
    'one' =&gt; 67,
    'two' =&gt; 111,
    'three' =&gt; {
      'never' =&gt; 110,
      'change' =&gt; 118,
      'this' =&gt; 101,
      'order' =&gt; 114
    },
    'four' =&gt; 116
  };
    </pre> <p>To be able to use this option, you have to install one of the following modules: Tie::Hash::Indexed, Hash::Ordered or Tie::IxHash. If more than one of these modules is installed, Convert::Binary::C will use them in that order of preference.</p> <p>When using this option, you should keep in mind that tied hashes are significantly slower and consume more memory than ordinary hashes, even when the class they're tied to is implemented efficiently. So don't turn this option on if you don't have to.</p> <p>You can also influence hash member ordering by using the &quot;CBC_ORDER_MEMBERS&quot; environment variable.</p> </dd> 
<dt>&quot;Bitfields&quot; =&gt; { OPTION =&gt; VALUE, ... }</dt> 
<dd>Use this option to specify and configure a bitfield layouting engine. You can choose an engine by passing its name to the &quot;Engine&quot; option, like:  <pre>  $c-&gt;configure(Bitfields =&gt; { Engine =&gt; 'Generic' });
    </pre> <p>Each engine can have its own set of options, although currently none of them does.</p> <p>You can choose between the following bitfield engines:</p> </dd>
</dl> <dl> 
<dt>&quot;Generic&quot;</dt> 
<dd>This engine implements the behaviour of most UNIX C compilers, including GCC. It does not handle packed bitfields yet.</dd> 
<dt>&quot;Microsoft&quot;</dt> 
<dd>This engine implements the behaviour of Microsoft's &quot;cl&quot; compiler. It should be fairly complete and can handle packed bitfields.</dd> 
<dt>&quot;Simple&quot;</dt> 
<dd>This engine is only used for testing the bitfield infrastructure in Convert::Binary::C. There's usually no reason to use it.</dd>
</dl>  <p>You can reconfigure all options even after you have parsed some code. The changes will be applied to the already parsed definitions. This works as long as array lengths are not affected by the changes. If you have Alignment and IntSize set to 4 and parse code like this</p>

<pre>  typedef struct {
    char abc;
    int  day;
  } foo;
  
  struct bar {
    foo  zap[2*sizeof(foo)];
  };
</pre>
<p>the array &quot;zap&quot; in &quot;struct bar&quot; will obviously have 16 elements. If you reconfigure the alignment to 1 now, the size of &quot;foo&quot; is now 5 instead of 8. While the alignment is adjusted correctly, the number of elements in array &quot;zap&quot; will still be 16 and will not be changed to 10.</p> <h3>parse</h3>
<dl> 
<dt>&quot;parse&quot; CODE</dt> 
<dd>Parses a string of valid C code. All enumeration, compound and type definitions are extracted. You can call the &quot;parse&quot; and &quot;parse_file&quot; methods as often as you like to add further definitions to the Convert::Binary::C object. <p>&quot;parse&quot; will throw an exception if an error occurs. On success, the method returns a reference to its object.</p> <p>See &quot;Parsing C code&quot; for an example.</p> </dd>
</dl> <h3>parse_file</h3>
<dl> 
<dt>&quot;parse_file&quot; FILE</dt> 
<dd>Parses a C source file. All enumeration, compound and type definitions are extracted. You can call the &quot;parse&quot; and &quot;parse_file&quot; methods as often as you like to add further definitions to the Convert::Binary::C object. <p>&quot;parse_file&quot; will search the include path given via the &quot;Include&quot; option for the file if it cannot find it in the current directory.</p> <p>&quot;parse_file&quot; will throw an exception if an error occurs. On success, the method returns a reference to its object.</p> <p>See &quot;Parsing C code&quot; for an example.</p> <p>When calling &quot;parse&quot; or &quot;parse_file&quot; multiple times, you may use types previously defined, but you are not allowed to redefine types. The state of the preprocessor is also saved, so you may also use defines from a previous parse. This works only as long as the preprocessor is not reset. See &quot;Preprocessor configuration&quot; for details.</p> <p>When you're parsing C source files instead of C header files, note that local definitions are ignored. This means that type definitions hidden within functions will not be recognized by Convert::Binary::C. This is necessary because different functions (even different blocks within the same function) can define types with the same name:</p>  <pre>  void my_func(int i)
  {
    if (i &lt; 10)
    {
      enum digit { ONE, TWO, THREE } x = ONE;
      printf(&quot;%d, %d\n&quot;, i, x);
    }
    else
    {
      enum digit { THREE, TWO, ONE } x = ONE;
      printf(&quot;%d, %d\n&quot;, i, x);
    }
  }
    </pre> <p>The above is a valid piece of C code, but it's not possible for Convert::Binary::C to distinguish between the different definitions of &quot;enum digit&quot;, as they're only defined locally within the corresponding block.</p> </dd>
</dl> <h3>clean</h3>
<dl> 
<dt>&quot;clean&quot;</dt> 
<dd>Clears all information that has been collected during previous calls to &quot;parse&quot; or &quot;parse_file&quot;. You can use this method if you want to parse some entirely different code, but with the same configuration. <p>The &quot;clean&quot; method returns a reference to its object.</p> </dd>
</dl> <h3>clone</h3>
<dl> 
<dt>&quot;clone&quot;</dt> 
<dd>Makes the object return an exact independent copy of itself.  <pre>  $c = Convert::Binary::C-&gt;new(Include =&gt; ['/usr/include']);
  $c-&gt;parse_file('definitions.c');
  $clone = $c-&gt;clone;
    </pre> <p>The above code is technically equivalent (Mostly. Actually, using &quot;sourcify&quot; and &quot;parse&quot; might alter the order of the parsed data, which would make methods such as &quot;compound&quot; return the definitions in a different order.) to:</p>  <pre>  $c = Convert::Binary::C-&gt;new(Include =&gt; ['/usr/include']);
  $c-&gt;parse_file('definitions.c');
  $clone = Convert::Binary::C-&gt;new(%{$c-&gt;configure});
  $clone-&gt;parse($c-&gt;sourcify);
    </pre> <p>Using &quot;clone&quot; is just a lot faster.</p> </dd>
</dl> <h3>def</h3>
<dl> 
<dt>&quot;def&quot; NAME</dt> 
 
<dt>&quot;def&quot; TYPE</dt> 
<dd>If you need to know if a definition for a certain type name exists, use this method. You pass it the name of an enum, struct, union or typedef, and it will return a non-empty string being either &quot;enum&quot;, &quot;struct&quot;, &quot;union&quot;, or &quot;typedef&quot; if there's a definition for the type in question, an empty string if there's no such definition, or &quot;undef&quot; if the name is completely unknown. If the type can be interpreted as a basic type, &quot;basic&quot; will be returned. <p>If you pass in a TYPE, the output will be slightly different. If the specified member exists, the &quot;def&quot; method will return &quot;member&quot;. If the member doesn't exist, or if the type cannot have members, the empty string will be returned. Again, if the name of the type is completely unknown, &quot;undef&quot; will be returned. This may be useful if you want to check if a certain member exists within a compound, for example.</p>  <pre>  use Convert::Binary::C;
  
  my $c = Convert::Binary::C-&gt;new-&gt;parse(&lt;&lt;'ENDC');
  
  typedef struct __not  not;
  typedef struct __not *ptr;
  
  struct foo {
    enum bar *xxx;
  };
  
  typedef int quad[4];
  
  ENDC
  
  for my $type (qw( not ptr foo bar xxx foo.xxx foo.abc xxx.yyy
                    quad quad[3] quad[5] quad[-3] short[1] ),
                'unsigned long')
  {
    my $def = $c-&gt;def($type);
    printf &quot;%-14s  =&gt;  %s\n&quot;,
            $type,     defined $def ? &quot;'$def'&quot; : 'undef';
  }
    </pre> <p>The following would be returned by the &quot;def&quot; method:</p>  <pre>  not             =&gt;  ''
  ptr             =&gt;  'typedef'
  foo             =&gt;  'struct'
  bar             =&gt;  ''
  xxx             =&gt;  undef
  foo.xxx         =&gt;  'member'
  foo.abc         =&gt;  ''
  xxx.yyy         =&gt;  undef
  quad            =&gt;  'typedef'
  quad[3]         =&gt;  'member'
  quad[5]         =&gt;  'member'
  quad[-3]        =&gt;  'member'
  short[1]        =&gt;  undef
  unsigned long   =&gt;  'basic'
    </pre> <p>So, if &quot;def&quot; returns a non-empty string, you can safely use any other method with that type's name or with that member expression.</p> <p>Concerning arrays, note that the index into an array doesn't need to be within the bounds of the array's definition, just like in C. In the above example, &quot;quad[5]&quot; and &quot;quad[-3]&quot; are valid members of the &quot;quad&quot; array, even though it is declared to have only four elements.</p> <p>In cases where the typedef namespace overlaps with the namespace of enums/structs/unions, the &quot;def&quot; method will give preference to the typedef and will thus return the string &quot;typedef&quot;. You could however force interpretation as an enum, struct or union by putting &quot;enum&quot;, &quot;struct&quot; or &quot;union&quot; in front of the type's name.</p> </dd>
</dl> <h3>defined</h3>
<dl> 
<dt>&quot;defined&quot; MACRO</dt> 
<dd>You can use the &quot;defined&quot; method to find out if a certain macro is defined, just like you would use the &quot;defined&quot; operator of the preprocessor. For example, the following code  <pre>  use Convert::Binary::C;
  
  my $c = Convert::Binary::C-&gt;new-&gt;parse(&lt;&lt;'ENDC');
  
  #define ADD(a, b) ((a) + (b))
  
  #if 1
  # define DEFINED
  #else
  # define UNDEFINED
  #endif
  
  ENDC
  
  for my $macro (qw( ADD DEFINED UNDEFINED )) {
    my $not = $c-&gt;defined($macro) ? '' : ' not';
    print &quot;Macro '$macro' is$not defined.\n&quot;;
  }
    </pre> <p>would print:</p>  <pre>  Macro 'ADD' is defined.
  Macro 'DEFINED' is defined.
  Macro 'UNDEFINED' is not defined.
    </pre> <p>You have to keep in mind that this works only as long as the preprocessor is not reset. See &quot;Preprocessor configuration&quot; for details.</p> </dd>
</dl> <h3>pack</h3>
<dl> 
<dt>&quot;pack&quot; TYPE</dt> 
 
<dt>&quot;pack&quot; TYPE, DATA</dt> 
 
<dt>&quot;pack&quot; TYPE, DATA, STRING</dt> 
<dd>Use this method to pack a complex data structure into a binary string according to a type definition that has been previously parsed. DATA must be a scalar matching the type definition. C structures and unions are represented by references to Perl hashes, C arrays by references to Perl arrays.  <pre>  use Convert::Binary::C;
  use Data::Dumper;
  use Data::Hexdumper;
  
  $c = Convert::Binary::C-&gt;new( ByteOrder =&gt; 'BigEndian'
                              , LongSize  =&gt; 4
                              , ShortSize =&gt; 2
                              )
                         -&gt;parse(&lt;&lt;'ENDC');
  struct test {
    char    ary[3];
    union {
      short word[2];
      long  quad;
    }       uni;
  };
  ENDC
    </pre> <p>Hashes don't have to contain a key for each compound member and arrays may be truncated:</p>  <pre>  $binary = $c-&gt;pack('test', { ary =&gt; [1, 2], uni =&gt; { quad =&gt; 42 } });
    </pre> <p>Elements not defined in the Perl data structure will be set to zero in the packed byte string. If you pass &quot;undef&quot; as or simply omit the second parameter, the whole string will be initialized with zero bytes. On success, the packed byte string is returned.</p>  <pre>  print hexdump(data =&gt; $binary);
    </pre> <p>The above code would print:</p>  <pre>    0x0000 : 01 02 00 00 00 00 2A                            : ......*
    </pre> <p>You could also use &quot;unpack&quot; and dump the data structure.</p>  <pre>  $unpacked = $c-&gt;unpack('test', $binary);
  print Data::Dumper-&gt;Dump([$unpacked], ['unpacked']);
    </pre> <p>This would print:</p>  <pre>  $unpacked = {
    'ary' =&gt; [
      1,
      2,
      0
    ],
    'uni' =&gt; {
      'word' =&gt; [
        0,
        42
      ],
      'quad' =&gt; 42
    }
  };
    </pre> <p>If TYPE refers to a compound object, you may pack any member of that compound object. Simply add a member expression to the type name, just as you would access the member in C:</p>  <pre>  $array = $c-&gt;pack('test.ary', [1, 2, 3]);
  print hexdump(data =&gt; $array);
  
  $value = $c-&gt;pack('test.uni.word[1]', 2);
  print hexdump(data =&gt; $value);
    </pre> <p>This would give you:</p>  <pre>    0x0000 : 01 02 03                                        : ...
    0x0000 : 00 02                                           : ..
    </pre> <p>Call &quot;pack&quot; with the optional STRING argument if you want to use an existing binary string to insert the data. If called in a void context, &quot;pack&quot; will directly modify the string you passed as the third argument. Otherwise, a copy of the string is created, and &quot;pack&quot; will modify and return the copy, so the original string will remain unchanged.</p> <p>The 3-argument version may be useful if you want to change only a few members of a complex data structure without having to &quot;unpack&quot; everything, change the members, and then &quot;pack&quot; again (which could waste lots of memory and CPU cycles). So, instead of doing something like</p>  <pre>  $test = $c-&gt;unpack('test', $binary);
  $test-&gt;{uni}{quad} = 4711;
  $new = $c-&gt;pack('test', $test);
    </pre> <p>to change the &quot;uni.quad&quot; member of $packed, you could simply do either</p>  <pre>  $new = $c-&gt;pack('test', { uni =&gt; { quad =&gt; 4711 } }, $binary);
    </pre> <p>or</p>  <pre>  $c-&gt;pack('test', { uni =&gt; { quad =&gt; 4711 } }, $binary);
    </pre> <p>while the latter would directly modify $packed. Besides this code being a lot shorter (and perhaps even more readable), it can be significantly faster if you're dealing with really big data blocks.</p> <p>If the length of the input string is less than the size required by the type, the string (or its copy) is extended and the extended part is initialized to zero. If the length is more than the size required by the type, the string is kept at that length, and also a copy would be an exact copy of that string.</p>  <pre>  $too_short = pack &quot;C*&quot;, (1 .. 4);
  $too_long  = pack &quot;C*&quot;, (1 .. 20);
  
  $c-&gt;pack('test', { uni =&gt; { quad =&gt; 0x4711 } }, $too_short);
  print &quot;too_short:\n&quot;, hexdump(data =&gt; $too_short);
  
  $copy = $c-&gt;pack('test', { uni =&gt; { quad =&gt; 0x4711 } }, $too_long);
  print &quot;\ncopy:\n&quot;, hexdump(data =&gt; $copy);
    </pre> <p>This would print:</p>  <pre>  too_short:
    0x0000 : 01 02 03 00 00 47 11                            : .....G.
  
  copy:
    0x0000 : 01 02 03 00 00 47 11 08 09 0A 0B 0C 0D 0E 0F 10 : .....G..........
    0x0010 : 11 12 13 14                                     : ....
    </pre> </dd>
</dl> <h3>unpack</h3>
<dl> 
<dt>&quot;unpack&quot; TYPE, STRING</dt> 
<dd>Use this method to unpack a binary string and create an arbitrarily complex Perl data structure based on a previously parsed type definition.  <pre>  use Convert::Binary::C;
  use Data::Dumper;
  
  $c = Convert::Binary::C-&gt;new( ByteOrder =&gt; 'BigEndian'
                              , LongSize  =&gt; 4
                              , ShortSize =&gt; 2
                              )
                         -&gt;parse( &lt;&lt;'ENDC' );
  struct test {
    char    ary[3];
    union {
      short word[2];
      long *quad;
    }       uni;
  };
  ENDC
  
  # Generate some binary dummy data
  $binary = pack &quot;C*&quot;, 1 .. $c-&gt;sizeof('test');
    </pre> <p>On failure, e.g. if the specified type cannot be found, the method will throw an exception. On success, a reference to a complex Perl data structure is returned, which can directly be dumped using the Data::Dumper module:</p>  <pre>  $unpacked = $c-&gt;unpack('test', $binary);
  print Dumper($unpacked);
    </pre> <p>This would print:</p>  <pre>  $VAR1 = {
    'ary' =&gt; [
      1,
      2,
      3
    ],
    'uni' =&gt; {
      'word' =&gt; [
        1029,
        1543
      ],
      'quad' =&gt; '289644378304612875'
    }
  };
    </pre> <p>If TYPE refers to a compound object, you may unpack any member of that compound object. Simply add a member expression to the type name, just as you would access the member in C:</p>  <pre>  $binary2 = substr $binary, $c-&gt;offsetof('test', 'uni.word');
  
  $unpack1 = $unpacked-&gt;{uni}{word};
  $unpack2 = $c-&gt;unpack('test.uni.word', $binary2);
  
  print Data::Dumper-&gt;Dump([$unpack1, $unpack2], [qw(unpack1 unpack2)]);
    </pre> <p>You will find that the output is exactly the same for both $unpack1 and $unpack2:</p>  <pre>  $unpack1 = [
    1029,
    1543
  ];
  $unpack2 = [
    1029,
    1543
  ];
    </pre> <p>When &quot;unpack&quot; is called in list context, it will unpack as many elements as possible from STRING, including zero if STRING is not long enough.</p> </dd>
</dl> <h3>initializer</h3>
<dl> 
<dt>&quot;initializer&quot; TYPE</dt> 
 
<dt>&quot;initializer&quot; TYPE, DATA</dt> 
<dd>The &quot;initializer&quot; method can be used retrieve an initializer string for a certain TYPE. This can be useful if you have to initialize only a couple of members in a huge compound type or if you simply want to generate initializers automatically.  <pre>  struct date {
    unsigned year : 12;
    unsigned month:  4;
    unsigned day  :  5;
    unsigned hour :  5;
    unsigned min  :  6;
  };
  
  typedef struct {
    enum { DATE, QWORD } type;
    short number;
    union {
      struct date   date;
      unsigned long qword;
    } choice;
  } data;
    </pre> <p>Given the above code has been parsed</p>  <pre>  $init = $c-&gt;initializer('data');
  print &quot;data x = $init;\n&quot;;
    </pre> <p>would print the following:</p>  <pre>  data x = {
        0,
        0,
        {
                {
                        0,
                        0,
                        0,
                        0,
                        0
                }
        }
  };
    </pre> <p>You could directly put that into a C program, although it probably isn't very useful yet. It becomes more useful if you actually specify how you want to initialize the type:</p>  <pre>  $data = {
    type   =&gt; 'QWORD',
    choice =&gt; {
      date  =&gt; { month =&gt; 12, day =&gt; 24 },
      qword =&gt; 4711,
    },
    stuff =&gt; 'yes?',
  };
  
  $init = $c-&gt;initializer('data', $data);
  print &quot;data x = $init;\n&quot;;
    </pre> <p>This would print the following:</p>  <pre>  data x = {
        QWORD,
        0,
        {
                {
                        0,
                        12,
                        24,
                        0,
                        0
                }
        }
  };
    </pre> <p>As only the first member of a &quot;union&quot; can be initialized, &quot;choice.qword&quot; is ignored. You will not be warned about the fact that you probably tried to initialize a member other than the first. This is considered a feature, because it allows you to use &quot;unpack&quot; to generate the initializer data:</p>  <pre>  $data = $c-&gt;unpack('data', $binary);
  $init = $c-&gt;initializer('data', $data);
    </pre> <p>Since &quot;unpack&quot; unpacks all union members, you would otherwise have to delete all but the first one previous to feeding it into &quot;initializer&quot;.</p> <p>Also, &quot;stuff&quot; is ignored, because it actually isn't a member of &quot;data&quot;. You won't be warned about that either.</p> </dd>
</dl> <h3>sizeof</h3>
<dl> 
<dt>&quot;sizeof&quot; TYPE</dt> 
<dd>This method will return the size of a C type in bytes. If it cannot find the type, it will throw an exception. <p>If the type defines some kind of compound object, you may ask for the size of a member of that compound object:</p>  <pre>  $size = $c-&gt;sizeof('test.uni.word[1]');
    </pre> <p>This would set $size to 2.</p> </dd>
</dl> <h3>typeof</h3>
<dl> 
<dt>&quot;typeof&quot; TYPE</dt> 
<dd>This method will return the type of a C member. While this only makes sense for compound types, it's legal to also use it for non-compound types. If it cannot find the type, it will throw an exception. <p>The &quot;typeof&quot; method can be used on any valid member, even on arrays or unnamed types. It will always return a string that holds the name (or in case of unnamed types only the class) of the type, optionally followed by a '*' character to indicate it's a pointer type, and optionally followed by one or more array dimensions if it's an array type. If the type is a bitfield, the type name is followed by a colon and the number of bits.</p>  <pre>  struct test {
    char    ary[3];
    union {
      short word[2];
      long *quad;
    }       uni;
    struct {
      unsigned short six:6;
      unsigned short ten:10;
    }       bits;
  };
    </pre> <p>Given the above C code has been parsed, calls to &quot;typeof&quot; would return the following values:</p>  <pre>  $c-&gt;typeof('test')             =&gt; 'struct test'
  $c-&gt;typeof('test.ary')         =&gt; 'char [3]'
  $c-&gt;typeof('test.uni')         =&gt; 'union'
  $c-&gt;typeof('test.uni.quad')    =&gt; 'long *'
  $c-&gt;typeof('test.uni.word')    =&gt; 'short [2]'
  $c-&gt;typeof('test.uni.word[1]') =&gt; 'short'
  $c-&gt;typeof('test.bits')        =&gt; 'struct'
  $c-&gt;typeof('test.bits.six')    =&gt; 'unsigned short :6'
  $c-&gt;typeof('test.bits.ten')    =&gt; 'unsigned short :10'
    </pre> </dd>
</dl> <h3>offsetof</h3>
<dl> 
<dt>&quot;offsetof&quot; TYPE, MEMBER</dt> 
<dd>You can use &quot;offsetof&quot; just like the C macro of same denominator. It will simply return the offset (in bytes) of MEMBER relative to TYPE.  <pre>  use Convert::Binary::C;
  
  $c = Convert::Binary::C-&gt;new( Alignment   =&gt; 4
                              , LongSize    =&gt; 4
                              , PointerSize =&gt; 4
                              )
                         -&gt;parse(&lt;&lt;'ENDC');
  typedef struct {
    char abc;
    long day;
    int *ptr;
  } week;
  
  struct test {
    week zap[8];
  };
  ENDC
  
  @args = (
    ['test',        'zap[5].day'  ],
    ['test.zap[2]', 'day'         ],
    ['test',        'zap[5].day+1'],
    ['test',        'zap[-3].ptr' ],
  );
  
  for (@args) {
    my $offset = eval { $c-&gt;offsetof(@$_) };
    printf &quot;\$c-&gt;offsetof('%s', '%s') =&gt; $offset\n&quot;, @$_;
  }
    </pre> <p>The final loop will print:</p>  <pre>  $c-&gt;offsetof('test', 'zap[5].day') =&gt; 64
  $c-&gt;offsetof('test.zap[2]', 'day') =&gt; 4
  $c-&gt;offsetof('test', 'zap[5].day+1') =&gt; 65
  $c-&gt;offsetof('test', 'zap[-3].ptr') =&gt; -28
    </pre> </dd>
</dl> <ul> <li>The first iteration simply shows that the offset of &quot;zap[5].day&quot; is 64 relative to the beginning of &quot;struct test&quot;.</li> <li>You may additionally specify a member for the type passed as the first argument, as shown in the second iteration.</li> <li>The offset suffix is also supported by &quot;offsetof&quot;, so the third iteration will correctly print 65.</li> <li>The last iteration demonstrates that even out-of-bounds array indices are handled correctly, just as they are handled in C.</li>
</ul> <p>Unlike the C macro, &quot;offsetof&quot; also works on array types.</p>

<pre>  $offset = $c-&gt;offsetof('test.zap', '[3].ptr+2');
  print &quot;offset = $offset&quot;;
</pre>
<p>This will print:</p>

<pre>  offset = 46
</pre>
<p>If TYPE is a compound, MEMBER may optionally be prefixed with a dot, so</p>

<pre>  printf &quot;offset = %d\n&quot;, $c-&gt;offsetof('week', 'day');
  printf &quot;offset = %d\n&quot;, $c-&gt;offsetof('week', '.day');
</pre>
<p>are both equivalent and will print</p>

<pre>  offset = 4
  offset = 4
</pre>
<p>This allows one to</p>
<ul> <li>use the C macro style, without a leading dot, and</li> <li>directly use the output of the &quot;member&quot; method, which includes a leading dot for compound types, as input for the MEMBER argument.</li>
</ul>  <h3>member</h3>
<dl> 
<dt>&quot;member&quot; TYPE</dt> 
 
<dt>&quot;member&quot; TYPE, OFFSET</dt> 
<dd>You can think of &quot;member&quot; as being the reverse of the &quot;offsetof&quot; method. However, as this is more complex, there's no equivalent to &quot;member&quot; in the C language. <p>Usually this method is used if you want to retrieve the name of the member that is located at a specific offset of a previously parsed type.</p>  <pre>  use Convert::Binary::C;
  
  $c = Convert::Binary::C-&gt;new( Alignment   =&gt; 4
                              , LongSize    =&gt; 4
                              , PointerSize =&gt; 4
                              )
                         -&gt;parse(&lt;&lt;'ENDC');
  typedef struct {
    char abc;
    long day;
    int *ptr;
  } week;
  
  struct test {
    week zap[8];
  };
  ENDC
  
  for my $offset (24, 39, 69, 99) {
    print &quot;\$c-&gt;member('test', $offset)&quot;;
    my $member = eval { $c-&gt;member('test', $offset) };
    print $@ ? &quot;\n  exception: $@&quot; : &quot; =&gt; '$member'\n&quot;;
  }
    </pre> <p>This will print:</p>  <pre>  $c-&gt;member('test', 24) =&gt; '.zap[2].abc'
  $c-&gt;member('test', 39) =&gt; '.zap[3]+3'
  $c-&gt;member('test', 69) =&gt; '.zap[5].ptr+1'
  $c-&gt;member('test', 99)
    exception: Offset 99 out of range (0 &lt;= offset &lt; 96)
    </pre> </dd>
</dl> <ul> <li>The output of the first iteration is obvious. The member &quot;zap[2].abc&quot; is located at offset 24 of &quot;struct test&quot;.</li> <li>In the second iteration, the offset points into a region of padding bytes and thus no member of &quot;week&quot; can be named. Instead of a member name the offset relative to &quot;zap[3]&quot; is appended.</li> <li>In the third iteration, the offset points to &quot;zap[5].ptr&quot;. However, &quot;zap[5].ptr&quot; is located at 68, not at 69, and thus the remaining offset of 1 is also appended.</li> <li>The last iteration causes an exception because the offset of 99 is not valid for &quot;struct test&quot; since the size of &quot;struct test&quot; is only 96. You might argue that this is inconsistent, since &quot;offsetof&quot; can also handle out-of-bounds array members. But as soon as you have more than one level of array nesting, there's an infinite number of out-of-bounds members for a single given offset, so it would be impossible to return a list of all members.</li>
</ul> <p>You can additionally specify a member for the type passed as the first argument:</p>

<pre>  $member = $c-&gt;member('test.zap[2]', 6);
  print $member;
</pre>
<p>This will print:</p>

<pre>  .day+2
</pre>
<p>Like &quot;offsetof&quot;, &quot;member&quot; also works on array types:</p>

<pre>  $member = $c-&gt;member('test.zap', 42);
  print $member;
</pre>
<p>This will print:</p>

<pre>  [3].day+2
</pre>
<p>While the behaviour for &quot;struct&quot;s is quite obvious, the behaviour for &quot;union&quot;s is rather tricky. As a single offset usually references more than one member of a union, there are certain rules that the algorithm uses for determining the <i>best</i> member.</p>
<ul> <li>The first non-compound member that is referenced without an offset has the highest priority.</li> <li>If no member is referenced without an offset, the first non-compound member that is referenced with an offset will be returned.</li> <li>Otherwise the first padding region that is encountered will be taken.</li>
</ul> <p>As an example, given 4-byte-alignment and the union</p>

<pre>  union choice {
    struct {
      char  color[2];
      long  size;
      char  taste;
    }       apple;
    char    grape[3];
    struct {
      long  weight;
      short price[3];
    }       melon;
  };
</pre>
<p>the &quot;member&quot; method would return what is shown in the <i>Member</i> column of the following table. The <i>Type</i> column shows the result of the &quot;typeof&quot; method when passing the corresponding member.</p>

<pre>  Offset   Member               Type
  --------------------------------------
     0     .apple.color[0]      'char'
     1     .apple.color[1]      'char'
     2     .grape[2]            'char'
     3     .melon.weight+3      'long'
     4     .apple.size          'long'
     5     .apple.size+1        'long'
     6     .melon.price[1]      'short'
     7     .apple.size+3        'long'
     8     .apple.taste         'char'
     9     .melon.price[2]+1    'short'
    10     .apple+10            'struct'
    11     .apple+11            'struct'
</pre>
<p>It's like having a stack of all the union members and looking through the stack for the shiniest piece you can see. The beginning of a member (denoted by uppercase letters) is always shinier than the rest of a member, while padding regions (denoted by dashes) aren't shiny at all.</p>

<pre>  Offset   0   1   2   3   4   5   6   7   8   9  10  11
  -------------------------------------------------------
  apple   (C) (C)  -   -  (S) (s)  s  (s) (T)  -  (-) (-)
  grape    G   G  (G)
  melon    W   w   w  (w)  P   p  (P)  p   P  (p)  -   -
</pre>
<p>If you look through that stack from top to bottom, you'll end up at the parenthesized members.</p>
<p>Alternatively, if you're not only interested in the <i>best</i> member, you can call &quot;member&quot; in list context, which makes it return <i>all</i> members referenced by the given offset.</p>

<pre>  Offset   Member               Type
  --------------------------------------
     0     .apple.color[0]      'char'
           .grape[0]            'char'
           .melon.weight        'long'
     1     .apple.color[1]      'char'
           .grape[1]            'char'
           .melon.weight+1      'long'
     2     .grape[2]            'char'
           .melon.weight+2      'long'
           .apple+2             'struct'
     3     .melon.weight+3      'long'
           .apple+3             'struct'
     4     .apple.size          'long'
           .melon.price[0]      'short'
     5     .apple.size+1        'long'
           .melon.price[0]+1    'short'
     6     .melon.price[1]      'short'
           .apple.size+2        'long'
     7     .apple.size+3        'long'
           .melon.price[1]+1    'short'
     8     .apple.taste         'char'
           .melon.price[2]      'short'
     9     .melon.price[2]+1    'short'
           .apple+9             'struct'
    10     .apple+10            'struct'
           .melon+10            'struct'
    11     .apple+11            'struct'
           .melon+11            'struct'
</pre>
<p>The first member returned is always the <i>best</i> member. The other members are sorted according to the rules given above. This means that members referenced without an offset are followed by members referenced with an offset. Padding regions will be at the end.</p>
<p>If OFFSET is not given in the method call, &quot;member&quot; will return a list of <i>all</i> possible members of TYPE.</p>

<pre>  print &quot;$_\n&quot; for $c-&gt;member('choice');
</pre>
<p>This will print:</p>

<pre>  .apple.color[0]
  .apple.color[1]
  .apple.size
  .apple.taste
  .grape[0]
  .grape[1]
  .grape[2]
  .melon.weight
  .melon.price[0]
  .melon.price[1]
  .melon.price[2]
</pre>
<p>In scalar context, the number of possible members is returned.</p> <h3>tag</h3>
<dl> 
<dt>&quot;tag&quot; TYPE</dt> 
 
<dt>&quot;tag&quot; TYPE, TAG</dt> 
 
<dt>&quot;tag&quot; TYPE, TAG1 =&gt; VALUE1, TAG2 =&gt; VALUE2, ...</dt> 
<dd>The &quot;tag&quot; method can be used to tag properties to a TYPE. It's a bit like having &quot;configure&quot; for individual types. <p>See &quot;USING TAGS&quot; for an example.</p> <p>Note that while you can tag whole types as well as compound members, it is not possible to tag array members, i.e. you cannot treat, for example, &quot;a[1]&quot; and &quot;a[2]&quot; differently.</p> <p>Also note that in code like this</p>  <pre>  struct test {
    int a;
    struct {
      int x;
    } b, c;
  };
    </pre> <p>if you tag &quot;test.b.x&quot;, this will also tag &quot;test.c.x&quot; implicitly.</p> <p>It is also possible to tag basic types if you really want to do that, for example:</p>  <pre>  $c-&gt;tag('int', Format =&gt; 'Binary');
    </pre> <p>To remove a tag from a type, you can either set that tag to &quot;undef&quot;, for example</p>  <pre>  $c-&gt;tag('test', Hooks =&gt; undef);
    </pre> <p>or use &quot;untag&quot;.</p> <p>To see if a tag is attached to a type or to get the value of a tag, pass only the type and tag name to &quot;tag&quot;:</p>  <pre>  $c-&gt;tag('test.a', Format =&gt; 'Binary');
  
  $hooks = $c-&gt;tag('test.a', 'Hooks');
  $format = $c-&gt;tag('test.a', 'Format');
    </pre> <p>This will give you:</p>  <pre>  $hooks = undef;
  $format = 'Binary';
    </pre> <p>To see which tags are attached to a type, pass only the type. The &quot;tag&quot; method will now return a hash reference containing all tags attached to the type:</p>  <pre>  $tags = $c-&gt;tag('test.a');
    </pre> <p>This will give you:</p>  <pre>  $tags = {
    'Format' =&gt; 'Binary'
  };
    </pre> <p>&quot;tag&quot; will throw an exception if an error occurs. If called as a 'set' method, it will return a reference to its object, allowing you to chain together consecutive method calls.</p> <p>Note that when a compound is inlined, tags attached to the inlined compound are ignored, for example:</p>  <pre>  $c-&gt;parse(&lt;&lt;ENDC);
  struct header {
    int id;
    int len;
    unsigned flags;
  };
  
  struct message {
    struct header;
    short samples[32];
  };
  ENDC
  
  for my $type (qw( header message header.len )) {
    $c-&gt;tag($type, Hooks =&gt; { unpack =&gt; sub { print &quot;unpack: $type\n&quot;; @_ } });
  }
  
  for my $type (qw( header message )) {
    print &quot;[unpacking $type]\n&quot;;
    $u = $c-&gt;unpack($type, $data);
  }
    </pre> <p>This will print:</p>  <pre>  [unpacking header]
  unpack: header.len
  unpack: header
  [unpacking message]
  unpack: header.len
  unpack: message
    </pre> <p>As you can see from the above output, tags attached to members of inlined compounds (&quot;header.len&quot; are still handled.</p> <p>The following tags can be configured:</p> </dd>
</dl> <dl> 
<dt>&quot;Format&quot; =&gt; 'Binary' | 'String'</dt> 
<dd>The &quot;Format&quot; tag allows you to control the way binary data is converted by &quot;pack&quot; and &quot;unpack&quot;. <p>If you tag a &quot;TYPE&quot; as &quot;Binary&quot;, it will not be converted at all, i.e. it will be passed through as a binary string.</p> <p>If you tag it as &quot;String&quot;, it will be treated like a null-terminated C string, i.e. &quot;unpack&quot; will convert the C string to a Perl string and vice versa.</p> <p>See &quot;The Format Tag&quot; for an example.</p> </dd> 
<dt>&quot;ByteOrder&quot; =&gt; 'BigEndian' | 'LittleEndian'</dt> 
<dd>The &quot;ByteOrder&quot; tag allows you to explicitly set the byte order of a TYPE. <p>See &quot;The ByteOrder Tag&quot; for an example.</p> </dd> 
<dt>&quot;Dimension&quot; =&gt; '*'</dt> 
 
<dt>&quot;Dimension&quot; =&gt; VALUE</dt> 
 
<dt>&quot;Dimension&quot; =&gt; MEMBER</dt> 
 
<dt>&quot;Dimension&quot; =&gt; SUB</dt> 
 
<dt>&quot;Dimension&quot; =&gt; [ SUB, ARGS ]</dt> 
<dd>The &quot;Dimension&quot; tag allows you to alter the size of an array dynamically. <p>You can tag fixed size arrays as being flexible using '*'. This is useful if you cannot use flexible array members in your source code.</p>  <pre>  $c-&gt;tag('type.array', Dimension =&gt; '*');
    </pre> <p>You can also tag an array to have a fixed size different from the one it was originally declared with.</p>  <pre>  $c-&gt;tag('type.array', Dimension =&gt; 42);
    </pre> <p>If the array is a member of a compound, you can also tag it with to have a size corresponding to the value of another member in that compound.</p>  <pre>  $c-&gt;tag('type.array', Dimension =&gt; 'count');
    </pre> <p>Finally, you can specify a subroutine that is called when the size of the array needs to be determined.</p>  <pre>  $c-&gt;tag('type.array', Dimension =&gt; \&amp;get_count);
    </pre> <p>By default, and if the array is a compound member, that subroutine will be passed a reference to the hash storing the data for the compound.</p> <p>You can also instruct Convert::Binary::C to pass additional arguments to the subroutine by passing an array reference instead of the subroutine reference. This array contains the subroutine reference as well as a list of arguments. It is possible to define certain special arguments using the &quot;arg&quot; method.</p>  <pre>  $c-&gt;tag('type.array', Dimension =&gt; [\&amp;get_count, $c-&gt;arg('SELF'), 42]);
    </pre> <p>See &quot;The Dimension Tag&quot; for various examples.</p> </dd> 
<dt>&quot;Hooks&quot; =&gt; { HOOK =&gt; SUB, HOOK =&gt; [ SUB, ARGS ], ... }, ...</dt> 
<dd>The &quot;Hooks&quot; tag allows you to register subroutines as hooks. <p>Hooks are called whenever a certain &quot;TYPE&quot; is packed or unpacked. Hooks are currently considered an <b>experimental</b> feature.</p> <p>&quot;HOOK&quot; can be one of the following:</p>  <pre>  pack
  unpack
  pack_ptr
  unpack_ptr
    </pre> <p>&quot;pack&quot; and &quot;unpack&quot; hooks are called when processing their &quot;TYPE&quot;, while &quot;pack_ptr&quot; and &quot;unpack_ptr&quot; hooks are called when processing pointers to their &quot;TYPE&quot;.</p> <p>&quot;SUB&quot; is a reference to a subroutine that usually takes one input argument, processes it and returns one output argument.</p> <p>Alternatively, you can pass a custom list of arguments to the hook by using an array reference instead of &quot;SUB&quot; that holds the subroutine reference in the first element and the arguments to be passed to the subroutine as the other elements. This way, you can even pass special arguments to the hook using the &quot;arg&quot; method.</p> <p>Here are a few examples for registering hooks:</p>  <pre>  $c-&gt;tag('ObjectType', Hooks =&gt; {
            pack   =&gt; \&amp;obj_pack,
            unpack =&gt; \&amp;obj_unpack
          });
  
  $c-&gt;tag('ProtocolId', Hooks =&gt; {
            unpack =&gt; sub { $protos[$_[0]] }
          });
  
  $c-&gt;tag('ProtocolId', Hooks =&gt; {
            unpack_ptr =&gt; [sub {
                             sprintf &quot;$_[0]:{0x%X}&quot;, $_[1]
                           },
                           $c-&gt;arg('TYPE', 'DATA')
                          ],
          });
    </pre> <p>Note that the above example registers both an &quot;unpack&quot; hook and an &quot;unpack_ptr&quot; hook for &quot;ProtocolId&quot; with two separate calls to &quot;tag&quot;. As long as you don't explicitly overwrite a previously registered hook, it won't be modified or removed by registering other hooks for the same &quot;TYPE&quot;.</p> <p>To remove all registered hooks for a type, simply remove the &quot;Hooks&quot; tag:</p>  <pre>  $c-&gt;untag('ProtocolId', 'Hooks');
    </pre> <p>To remove only a single hook, pass &quot;undef&quot; as &quot;SUB&quot; instead of a subroutine reference:</p>  <pre>  $c-&gt;tag('ObjectType', Hooks =&gt; { pack =&gt; undef });
    </pre> <p>If all hooks are removed, the whole &quot;Hooks&quot; tag is removed.</p> <p>See &quot;The Hooks Tag&quot; for examples on how to use hooks.</p> </dd>
</dl>  <h3>untag</h3>
<dl> 
<dt>&quot;untag&quot; TYPE</dt> 
 
<dt>&quot;untag&quot; TYPE, TAG1, TAG2, ...</dt> 
<dd>Use the &quot;untag&quot; method to remove one, more, or all tags from a type. If you don't pass any tag names, all tags attached to the type will be removed. Otherwise only the listed tags will be removed. <p>See &quot;USING TAGS&quot; for an example.</p> </dd>
</dl> <h3>arg</h3>
<dl> 
<dt>&quot;arg&quot; 'ARG', ...</dt> 
<dd>Creates placeholders for special arguments to be passed to hooks or other subroutines. These arguments are currently:</dd>
</dl> <dl> 
<dt>&quot;SELF&quot;</dt> 
<dd>A reference to the calling Convert::Binary::C object. This may be useful if you need to work with the object inside the subroutine.</dd> 
<dt>&quot;TYPE&quot;</dt> 
<dd>The name of the type that is currently being processed by the hook.</dd> 
<dt>&quot;DATA&quot;</dt> 
<dd>The data argument that is passed to the subroutine.</dd> 
<dt>&quot;HOOK&quot;</dt> 
<dd>The type of the hook as which the subroutine has been called, for example &quot;pack&quot; or &quot;unpack_ptr&quot;.</dd>
</dl> <p>&quot;arg&quot; will return a placeholder for each argument it is being passed. Note that not all arguments may be supported depending on the context of the subroutine.</p> <h3>dependencies</h3>
<dl> 
<dt>&quot;dependencies&quot;</dt> 
<dd>After some code has been parsed using either the &quot;parse&quot; or &quot;parse_file&quot; methods, the &quot;dependencies&quot; method can be used to retrieve information about all files that the object depends on, i.e. all files that have been parsed. <p>In scalar context, the method returns a hash reference. Each key is the name of a file. The values are again hash references, each of which holds the size, modification time (mtime), and change time (ctime) of the file at the moment it was parsed.</p>  <pre>  use Convert::Binary::C;
  use Data::Dumper;
  
  #----------------------------------------------------------
  # Create object, set include path, parse 'string.h' header
  #----------------------------------------------------------
  my $c = Convert::Binary::C-&gt;new
          -&gt;Include('/usr/lib/gcc/x86_64-pc-linux-gnu/10.2.0/include',
                    '/usr/lib/gcc/x86_64-pc-linux-gnu/10.2.0/include-fixed',
                    '/usr/include')
          -&gt;parse_file('string.h');
  
  #----------------------------------------------------------
  # Get dependencies of the object, extract dependency files
  #----------------------------------------------------------
  my $depend = $c-&gt;dependencies;
  my @files  = keys %$depend;
  
  #-----------------------------
  # Dump dependencies and files
  #-----------------------------
  print Data::Dumper-&gt;Dump([$depend, \@files],
                        [qw( depend   *files )]);
    </pre> <p>The above code would print something like this:</p>  <pre>  $depend = {
    '/usr/include/sys/cdefs.h' =&gt; {
      'size' =&gt; 20051,
      'mtime' =&gt; 1604969938,
      'ctime' =&gt; 1604969964
    },
    '/usr/include/gnu/stubs-32.h' =&gt; {
      'size' =&gt; 449,
      'mtime' =&gt; 1604969908,
      'ctime' =&gt; 1604969964
    },
    '/usr/include/bits/wordsize.h' =&gt; {
      'size' =&gt; 442,
      'mtime' =&gt; 1604969934,
      'ctime' =&gt; 1604969964
    },
    '/usr/lib/gcc/x86_64-pc-linux-gnu/10.2.0/include/stddef.h' =&gt; {
      'size' =&gt; 12959,
      'mtime' =&gt; 1604974286,
      'ctime' =&gt; 1604975398
    },
    '/usr/include/stdc-predef.h' =&gt; {
      'size' =&gt; 2290,
      'mtime' =&gt; 1604969927,
      'ctime' =&gt; 1604969964
    },
    '/usr/include/string.h' =&gt; {
      'size' =&gt; 18766,
      'mtime' =&gt; 1604969936,
      'ctime' =&gt; 1604969964
    },
    '/usr/include/bits/types/locale_t.h' =&gt; {
      'size' =&gt; 983,
      'mtime' =&gt; 1604969927,
      'ctime' =&gt; 1604969964
    },
    '/usr/include/bits/long-double.h' =&gt; {
      'size' =&gt; 970,
      'mtime' =&gt; 1604969933,
      'ctime' =&gt; 1604969964
    },
    '/usr/include/bits/libc-header-start.h' =&gt; {
      'size' =&gt; 3288,
      'mtime' =&gt; 1604969927,
      'ctime' =&gt; 1604969964
    },
    '/usr/include/strings.h' =&gt; {
      'size' =&gt; 4753,
      'mtime' =&gt; 1604969936,
      'ctime' =&gt; 1604969964
    },
    '/usr/include/gnu/stubs.h' =&gt; {
      'size' =&gt; 384,
      'mtime' =&gt; 1604969927,
      'ctime' =&gt; 1604969964
    },
    '/usr/include/bits/types/__locale_t.h' =&gt; {
      'size' =&gt; 1722,
      'mtime' =&gt; 1604969927,
      'ctime' =&gt; 1604969964
    },
    '/usr/include/features.h' =&gt; {
      'size' =&gt; 17235,
      'mtime' =&gt; 1604969927,
      'ctime' =&gt; 1604969964
    }
  };
  @files = (
    '/usr/include/sys/cdefs.h',
    '/usr/include/gnu/stubs-32.h',
    '/usr/include/bits/wordsize.h',
    '/usr/lib/gcc/x86_64-pc-linux-gnu/10.2.0/include/stddef.h',
    '/usr/include/stdc-predef.h',
    '/usr/include/string.h',
    '/usr/include/bits/types/locale_t.h',
    '/usr/include/bits/long-double.h',
    '/usr/include/bits/libc-header-start.h',
    '/usr/include/strings.h',
    '/usr/include/gnu/stubs.h',
    '/usr/include/bits/types/__locale_t.h',
    '/usr/include/features.h'
  );
    </pre> <p>In list context, the method returns the names of all files that have been parsed, i.e. the following lines are equivalent:</p>  <pre>  @files = keys %{$c-&gt;dependencies};
  @files = $c-&gt;dependencies;
    </pre> </dd>
</dl> <h3>sourcify</h3>
<dl> 
<dt>&quot;sourcify&quot;</dt> 
 
<dt>&quot;sourcify&quot; CONFIG</dt> 
<dd>Returns a string that holds the C source code necessary to represent all parsed C data structures.  <pre>  use Convert::Binary::C;
  
  $c = Convert::Binary::C-&gt;new;
  $c-&gt;parse(&lt;&lt;'END');
  
  #define ADD(a, b) ((a) + (b))
  #define NUMBER 42
  
  typedef struct _mytype mytype;
  
  struct _mytype {
    union {
      int         iCount;
      enum count *pCount;
    } counter;
  #pragma pack( push, 1 )
    struct {
      char string[NUMBER];
      int  array[NUMBER/sizeof(int)];
    } storage;
  #pragma pack( pop )
    mytype *next;
  };
  
  enum count { ZERO, ONE, TWO, THREE };
  
  END
  
  print $c-&gt;sourcify;
    </pre> <p>The above code would print something like this:</p>  <pre>  /* typedef predeclarations */
  
  typedef struct _mytype mytype;
  
  /* defined enums */
  
  enum count
  {
        ZERO,
        ONE,
        TWO,
        THREE
  };
  
  
  /* defined structs and unions */
  
  struct _mytype
  {
        union
        {
                int iCount;
                enum count *pCount;
        } counter;
  #pragma pack(push, 1)
        struct
        {
                char string[42];
                int array[10];
        } storage;
  #pragma pack(pop)
        mytype *next;
  };
    </pre> <p>The purpose of the &quot;sourcify&quot; method is to enable some kind of platform-independent caching. The C code generated by &quot;sourcify&quot; can be parsed by any standard C compiler, as well as of course by the Convert::Binary::C parser. However, the code may be significantly shorter than the code that has originally been parsed.</p> <p>When parsing a typical header file, it's easily possible that you need to open dozens of other files that are included from that file, and end up parsing several hundred kilobytes of C code. Since most of it is usually preprocessor directives, function prototypes and comments, the &quot;sourcify&quot; function strips this down to a few kilobytes. Saving the &quot;sourcify&quot; string and parsing it next time instead of the original code may be a lot faster.</p> <p>The &quot;sourcify&quot; method takes a hash reference as an optional argument. It can be used to tweak the method's output. The following options can be configured.</p> </dd>
</dl> <dl> 
<dt>&quot;Context&quot; =&gt; 0 | 1</dt> 
<dd>Turns preprocessor context information on or off. If this is turned on, &quot;sourcify&quot; will insert &quot;#line&quot; preprocessor directives in its output. So in the above example  <pre>  print $c-&gt;sourcify({ Context =&gt; 1 });
    </pre> <p>would print:</p>  <pre>  /* typedef predeclarations */
  
  typedef struct _mytype mytype;
  
  /* defined enums */
  
  
  #line 21 &quot;[buffer]&quot;
  enum count
  {
        ZERO,
        ONE,
        TWO,
        THREE
  };
  
  
  /* defined structs and unions */
  
  
  #line 7 &quot;[buffer]&quot;
  struct _mytype
  {
  #line 8 &quot;[buffer]&quot;
        union
        {
                int iCount;
                enum count *pCount;
        } counter;
  #pragma pack(push, 1)
  #line 13 &quot;[buffer]&quot;
        struct
        {
                char string[42];
                int array[10];
        } storage;
  #pragma pack(pop)
        mytype *next;
  };
    </pre> <p>Note that &quot;[buffer]&quot; refers to the here-doc buffer when using &quot;parse&quot;.</p> </dd> 
<dt>&quot;Defines&quot; =&gt; 0 | 1</dt> 
<dd>Turn this on if you want all the defined macros to be part of the source code output. Given the example code above  <pre>  print $c-&gt;sourcify({ Defines =&gt; 1 });
    </pre> <p>would print:</p>  <pre>  /* typedef predeclarations */
  
  typedef struct _mytype mytype;
  
  /* defined enums */
  
  enum count
  {
        ZERO,
        ONE,
        TWO,
        THREE
  };
  
  
  /* defined structs and unions */
  
  struct _mytype
  {
        union
        {
                int iCount;
                enum count *pCount;
        } counter;
  #pragma pack(push, 1)
        struct
        {
                char string[42];
                int array[10];
        } storage;
  #pragma pack(pop)
        mytype *next;
  };
  
  /* preprocessor defines */
  
  #define ADD(a, b) ((a) + (b))
  #define NUMBER 42
    </pre> <p>The macro definitions always appear at the end of the source code. The order of the macro definitions is undefined.</p> </dd>
</dl> 
<p>The following methods can be used to retrieve information about the definitions that have been parsed. The examples given in the description for &quot;enum&quot;, &quot;compound&quot; and &quot;typedef&quot; all assume this piece of C code has been parsed:</p>

<pre>  #define ABC_SIZE 2
  #define MULTIPLY(x, y) ((x)*(y))
  
  #ifdef ABC_SIZE
  # define DEFINED
  #else
  # define NOT_DEFINED
  #endif
  
  typedef unsigned long U32;
  typedef void *any;
  
  enum __socket_type
  {
    SOCK_STREAM    = 1,
    SOCK_DGRAM     = 2,
    SOCK_RAW       = 3,
    SOCK_RDM       = 4,
    SOCK_SEQPACKET = 5,
    SOCK_PACKET    = 10
  };
  
  struct STRUCT_SV {
    void *sv_any;
    U32   sv_refcnt;
    U32   sv_flags;
  };
  
  typedef union {
    int abc[ABC_SIZE];
    struct xxx {
      int a;
      int b;
    }   ab[3][4];
    any ptr;
  } test;
</pre> <h3>enum_names</h3>
<dl> 
<dt>&quot;enum_names&quot;</dt> 
<dd>Returns a list of identifiers of all defined enumeration objects. Enumeration objects don't necessarily have an identifier, so something like  <pre>  enum { A, B, C };
    </pre> <p>will obviously not appear in the list returned by the &quot;enum_names&quot; method. Also, enumerations that are not defined within the source code - like in</p>  <pre>  struct foo {
    enum weekday *pWeekday;
    unsigned long year;
  };
    </pre> <p>where only a pointer to the &quot;weekday&quot; enumeration object is used - will not be returned, even though they have an identifier. So for the above two enumerations, &quot;enum_names&quot; will return an empty list:</p>  <pre>  @names = $c-&gt;enum_names;
    </pre> <p>The only way to retrieve a list of all enumeration identifiers is to use the &quot;enum&quot; method without additional arguments. You can get a list of all enumeration objects that have an identifier by using</p>  <pre>  @enums = map { $_-&gt;{identifier} || () } $c-&gt;enum;
    </pre> <p>but these may not have a definition. Thus, the two arrays would look like this:</p>  <pre>  @names = ();
  @enums = ('weekday');
    </pre> <p>The &quot;def&quot; method returns a true value for all identifiers returned by &quot;enum_names&quot;.</p> </dd>
</dl> <h3>enum</h3>
<dl> 
<dt>enum</dt> 
 
<dt>&quot;enum&quot; LIST</dt> 
<dd>Returns a list of references to hashes containing detailed information about all enumerations that have been parsed. <p>If a list of enumeration identifiers is passed to the method, the returned list will only contain hash references for those enumerations. The enumeration identifiers may optionally be prefixed by &quot;enum&quot;.</p> <p>If an enumeration identifier cannot be found, the returned list will contain an undefined value at that position.</p> <p>In scalar context, the number of enumerations will be returned as long as the number of arguments to the method call is not 1. In the latter case, a hash reference holding information for the enumeration will be returned.</p> <p>The list returned by the &quot;enum&quot; method looks similar to this:</p>  <pre>  @enum = (
    {
      'enumerators' =&gt; {
        'SOCK_STREAM' =&gt; 1,
        'SOCK_DGRAM' =&gt; 2,
        'SOCK_PACKET' =&gt; 10,
        'SOCK_SEQPACKET' =&gt; 5,
        'SOCK_RDM' =&gt; 4,
        'SOCK_RAW' =&gt; 3
      },
      'identifier' =&gt; '__socket_type',
      'size' =&gt; 4,
      'sign' =&gt; 0,
      'context' =&gt; 'definitions.c(13)'
    }
  );
    </pre> </dd>
</dl> <dl> 
<dt>&quot;identifier&quot;</dt> 
<dd>holds the enumeration identifier. This key is not present if the enumeration has no identifier.</dd> 
<dt>&quot;context&quot;</dt> 
<dd>is the context in which the enumeration is defined. This is the filename followed by the line number in parentheses.</dd> 
<dt>&quot;enumerators&quot;</dt> 
<dd>is a reference to a hash table that holds all enumerators of the enumeration.</dd> 
<dt>&quot;sign&quot;</dt> 
<dd>is a boolean indicating if the enumeration is signed (i.e. has negative values).</dd>
</dl> <p>One useful application may be to create a hash table that holds all enumerators of all defined enumerations:</p>

<pre>  %enum = map %{ $_-&gt;{enumerators} || {} }, $c-&gt;enum;
</pre>
<p>The %enum hash table would then be:</p>

<pre>  %enum = (
    'SOCK_RDM' =&gt; 4,
    'SOCK_SEQPACKET' =&gt; 5,
    'SOCK_PACKET' =&gt; 10,
    'SOCK_STREAM' =&gt; 1,
    'SOCK_DGRAM' =&gt; 2,
    'SOCK_RAW' =&gt; 3
  );
</pre> <h3>compound_names</h3>
<dl> 
<dt>&quot;compound_names&quot;</dt> 
<dd>Returns a list of identifiers of all structs and unions (compound data structures) that are defined in the parsed source code. Like enumerations, compounds don't need to have an identifier, nor do they need to be defined. <p>Again, the only way to retrieve information about all struct and union objects is to use the &quot;compound&quot; method and don't pass it any arguments. If you should need a list of all struct and union identifiers, you can use:</p>  <pre>  @compound = map { $_-&gt;{identifier} || () } $c-&gt;compound;
    </pre> <p>The &quot;def&quot; method returns a true value for all identifiers returned by &quot;compound_names&quot;.</p> <p>If you need the names of only the structs or only the unions, use the &quot;struct_names&quot; and &quot;union_names&quot; methods respectively.</p> </dd>
</dl> <h3>compound</h3>
<dl> 
<dt>&quot;compound&quot;</dt> 
 
<dt>&quot;compound&quot; LIST</dt> 
<dd>Returns a list of references to hashes containing detailed information about all compounds (structs and unions) that have been parsed. <p>If a list of struct/union identifiers is passed to the method, the returned list will only contain hash references for those compounds. The identifiers may optionally be prefixed by &quot;struct&quot; or &quot;union&quot;, which limits the search to the specified kind of compound.</p> <p>If an identifier cannot be found, the returned list will contain an undefined value at that position.</p> <p>In scalar context, the number of compounds will be returned as long as the number of arguments to the method call is not 1. In the latter case, a hash reference holding information for the compound will be returned.</p> <p>The list returned by the &quot;compound&quot; method looks similar to this:</p>  <pre>  @compound = (
    {
      'identifier' =&gt; 'STRUCT_SV',
      'align' =&gt; 1,
      'declarations' =&gt; [
        {
          'type' =&gt; 'void',
          'declarators' =&gt; [
            {
              'size' =&gt; 8,
              'offset' =&gt; 0,
              'declarator' =&gt; '*sv_any'
            }
          ]
        },
        {
          'type' =&gt; 'U32',
          'declarators' =&gt; [
            {
              'size' =&gt; 8,
              'offset' =&gt; 8,
              'declarator' =&gt; 'sv_refcnt'
            }
          ]
        },
        {
          'type' =&gt; 'U32',
          'declarators' =&gt; [
            {
              'size' =&gt; 8,
              'offset' =&gt; 16,
              'declarator' =&gt; 'sv_flags'
            }
          ]
        }
      ],
      'type' =&gt; 'struct',
      'size' =&gt; 24,
      'context' =&gt; 'definitions.c(23)',
      'pack' =&gt; 0
    },
    {
      'identifier' =&gt; 'xxx',
      'align' =&gt; 1,
      'declarations' =&gt; [
        {
          'type' =&gt; 'int',
          'declarators' =&gt; [
            {
              'size' =&gt; 4,
              'offset' =&gt; 0,
              'declarator' =&gt; 'a'
            }
          ]
        },
        {
          'type' =&gt; 'int',
          'declarators' =&gt; [
            {
              'size' =&gt; 4,
              'offset' =&gt; 4,
              'declarator' =&gt; 'b'
            }
          ]
        }
      ],
      'type' =&gt; 'struct',
      'size' =&gt; 8,
      'context' =&gt; 'definitions.c(31)',
      'pack' =&gt; 0
    },
    {
      'align' =&gt; 1,
      'declarations' =&gt; [
        {
          'type' =&gt; 'int',
          'declarators' =&gt; [
            {
              'size' =&gt; 8,
              'offset' =&gt; 0,
              'declarator' =&gt; 'abc[2]'
            }
          ]
        },
        {
          'type' =&gt; 'struct xxx',
          'declarators' =&gt; [
            {
              'size' =&gt; 96,
              'offset' =&gt; 0,
              'declarator' =&gt; 'ab[3][4]'
            }
          ]
        },
        {
          'type' =&gt; 'any',
          'declarators' =&gt; [
            {
              'size' =&gt; 8,
              'offset' =&gt; 0,
              'declarator' =&gt; 'ptr'
            }
          ]
        }
      ],
      'type' =&gt; 'union',
      'size' =&gt; 96,
      'context' =&gt; 'definitions.c(29)',
      'pack' =&gt; 0
    }
  );
    </pre> </dd>
</dl> <dl> 
<dt>&quot;identifier&quot;</dt> 
<dd>holds the struct or union identifier. This key is not present if the compound has no identifier.</dd> 
<dt>&quot;context&quot;</dt> 
<dd>is the context in which the struct or union is defined. This is the filename followed by the line number in parentheses.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>is either 'struct' or 'union'.</dd> 
<dt>&quot;size&quot;</dt> 
<dd>is the size of the struct or union.</dd> 
<dt>&quot;align&quot;</dt> 
<dd>is the alignment of the struct or union.</dd> 
<dt>&quot;pack&quot;</dt> 
<dd>is the struct member alignment if the compound is packed, or zero otherwise.</dd> 
<dt>&quot;declarations&quot;</dt> 
<dd>is an array of hash references describing each struct declaration:</dd>
</dl> <dl> 
<dt>&quot;type&quot;</dt> 
<dd>is the type of the struct declaration. This may be a string or a reference to a hash describing the type.</dd> 
<dt>&quot;declarators&quot;</dt> 
<dd>is an array of hashes describing each declarator:</dd>
</dl> <dl> 
<dt>&quot;declarator&quot;</dt> 
<dd>is a string representation of the declarator.</dd> 
<dt>&quot;offset&quot;</dt> 
<dd>is the offset of the struct member represented by the current declarator relative to the beginning of the struct or union.</dd> 
<dt>&quot;size&quot;</dt> 
<dd>is the size occupied by the struct member represented by the current declarator.</dd>
</dl>   <p>It may be useful to have separate lists for structs and unions. One way to retrieve such lists would be to use</p>

<pre>  push @{$_-&gt;{type} eq 'union' ? \@unions : \@structs}, $_
      for $c-&gt;compound;
</pre>
<p>However, you should use the &quot;struct&quot; and &quot;union&quot; methods, which is a lot simpler:</p>

<pre>  @structs = $c-&gt;struct;
  @unions  = $c-&gt;union;
</pre> <h3>struct_names</h3>
<dl> 
<dt>&quot;struct_names&quot;</dt> 
<dd>Returns a list of all defined struct identifiers. This is equivalent to calling &quot;compound_names&quot;, just that it only returns the names of the struct identifiers and doesn't return the names of the union identifiers.</dd>
</dl> <h3>struct</h3>
<dl> 
<dt>&quot;struct&quot;</dt> 
 
<dt>&quot;struct&quot; LIST</dt> 
<dd>Like the &quot;compound&quot; method, but only allows for structs.</dd>
</dl> <h3>union_names</h3>
<dl> 
<dt>&quot;union_names&quot;</dt> 
<dd>Returns a list of all defined union identifiers. This is equivalent to calling &quot;compound_names&quot;, just that it only returns the names of the union identifiers and doesn't return the names of the struct identifiers.</dd>
</dl> <h3>union</h3>
<dl> 
<dt>&quot;union&quot;</dt> 
 
<dt>&quot;union&quot; LIST</dt> 
<dd>Like the &quot;compound&quot; method, but only allows for unions.</dd>
</dl> <h3>typedef_names</h3>
<dl> 
<dt>&quot;typedef_names&quot;</dt> 
<dd>Returns a list of all defined typedef identifiers. Typedefs that do not specify a type that you could actually work with will not be returned. <p>The &quot;def&quot; method returns a true value for all identifiers returned by &quot;typedef_names&quot;.</p> </dd>
</dl> <h3>typedef</h3>
<dl> 
<dt>&quot;typedef&quot;</dt> 
 
<dt>&quot;typedef&quot; LIST</dt> 
<dd>Returns a list of references to hashes containing detailed information about all typedefs that have been parsed. <p>If a list of typedef identifiers is passed to the method, the returned list will only contain hash references for those typedefs.</p> <p>If an identifier cannot be found, the returned list will contain an undefined value at that position.</p> <p>In scalar context, the number of typedefs will be returned as long as the number of arguments to the method call is not 1. In the latter case, a hash reference holding information for the typedef will be returned.</p> <p>The list returned by the &quot;typedef&quot; method looks similar to this:</p>  <pre>  @typedef = (
    {
      'type' =&gt; 'unsigned long',
      'declarator' =&gt; 'U32'
    },
    {
      'type' =&gt; 'void',
      'declarator' =&gt; '*any'
    },
    {
      'type' =&gt; {
        'align' =&gt; 1,
        'declarations' =&gt; [
          {
            'type' =&gt; 'int',
            'declarators' =&gt; [
              {
                'size' =&gt; 8,
                'offset' =&gt; 0,
                'declarator' =&gt; 'abc[2]'
              }
            ]
          },
          {
            'type' =&gt; 'struct xxx',
            'declarators' =&gt; [
              {
                'size' =&gt; 96,
                'offset' =&gt; 0,
                'declarator' =&gt; 'ab[3][4]'
              }
            ]
          },
          {
            'type' =&gt; 'any',
            'declarators' =&gt; [
              {
                'size' =&gt; 8,
                'offset' =&gt; 0,
                'declarator' =&gt; 'ptr'
              }
            ]
          }
        ],
        'type' =&gt; 'union',
        'size' =&gt; 96,
        'context' =&gt; 'definitions.c(29)',
        'pack' =&gt; 0
      },
      'declarator' =&gt; 'test'
    }
  );
    </pre> </dd>
</dl> <dl> 
<dt>&quot;declarator&quot;</dt> 
<dd>is the type declarator.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>is the type specification. This may be a string or a reference to a hash describing the type. See &quot;enum&quot; and &quot;compound&quot; for a description on how to interpret this hash.</dd>
</dl>  <h3>macro_names</h3>
<dl> 
<dt>&quot;macro_names&quot;</dt> 
<dd>Returns a list of all defined macro names. <p>The list returned by the &quot;macro_names&quot; method looks similar to this:</p>  <pre>  @macro_names = (
    '__STDC_VERSION__',
    '__STDC_HOSTED__',
    'DEFINED',
    'MULTIPLY',
    'ABC_SIZE'
  );
    </pre> <p>This works only as long as the preprocessor is not reset. See &quot;Preprocessor configuration&quot; for details.</p> </dd>
</dl> <h3>macro</h3>
<dl> 
<dt>&quot;macro&quot;</dt> 
 
<dt>&quot;macro&quot; LIST</dt> 
<dd>Returns the definitions for all defined macros. <p>If a list of macro names is passed to the method, the returned list will only contain the definitions for those macros. For undefined macros, &quot;undef&quot; will be returned.</p> <p>The list returned by the &quot;macro&quot; method looks similar to this:</p>  <pre>  @macro = (
    '__STDC_VERSION__ 199901L',
    '__STDC_HOSTED__ 1',
    'DEFINED',
    'MULTIPLY(x, y) ((x)*(y))',
    'ABC_SIZE 2'
  );
    </pre> <p>This works only as long as the preprocessor is not reset. See &quot;Preprocessor configuration&quot; for details.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<p>You can alternatively call the following functions as methods on Convert::Binary::C objects.</p> <h3>feature</h3>
<dl> 
<dt>&quot;feature&quot; STRING</dt> 
<dd>Checks if Convert::Binary::C was built with certain features. For example,  <pre>  print &quot;debugging version&quot;
      if Convert::Binary::C::feature('debug');
    </pre> <p>will check if Convert::Binary::C was built with debugging support enabled. The &quot;feature&quot; function returns 1 if the feature is enabled, 0 if the feature is disabled, and &quot;undef&quot; if the feature is unknown. Currently the only features that can be checked are &quot;ieeefp&quot; and &quot;debug&quot;.</p> <p>You can enable or disable certain features at compile time of the module by using the</p>  <pre>  perl Makefile.PL enable-feature disable-feature
    </pre> <p>syntax.</p> </dd>
</dl> <h3>native</h3>
<dl> 
<dt>&quot;native&quot;</dt> 
 
<dt>&quot;native&quot; STRING</dt> 
<dd>Returns the value of a property of the native system that Convert::Binary::C was built on. For example,  <pre>  $size = Convert::Binary::C::native('IntSize');
    </pre> <p>will fetch the size of an &quot;int&quot; on the native system. The following properties can be queried:</p>  <pre>  Alignment
  ByteOrder
  CharSize
  CompoundAlignment
  DoubleSize
  EnumSize
  FloatSize
  HostedC
  IntSize
  LongDoubleSize
  LongLongSize
  LongSize
  PointerSize
  ShortSize
  StdCVersion
  UnsignedBitfields
  UnsignedChars
    </pre> <p>You can also call &quot;native&quot; without arguments, in which case it will return a reference to a hash with all properties, like:</p>  <pre>  $native = {
    'EnumSize' =&gt; 4,
    'ShortSize' =&gt; 2,
    'UnsignedChars' =&gt; 0,
    'IntSize' =&gt; 4,
    'LongDoubleSize' =&gt; 16,
    'StdCVersion' =&gt; 201710,
    'HostedC' =&gt; 1,
    'CompoundAlignment' =&gt; 1,
    'UnsignedBitfields' =&gt; 0,
    'DoubleSize' =&gt; 8,
    'Alignment' =&gt; 16,
    'PointerSize' =&gt; 8,
    'ByteOrder' =&gt; 'LittleEndian',
    'LongLongSize' =&gt; 8,
    'CharSize' =&gt; 1,
    'LongSize' =&gt; 8,
    'FloatSize' =&gt; 4
  };
    </pre> <p>The contents of that hash are suitable for passing them to the &quot;configure&quot; method.</p> </dd>
</dl> <h2>DEBUGGING</h2>
<p>Like perl itself, Convert::Binary::C can be compiled with debugging support that can then be selectively enabled at runtime. You can specify whether you like to build Convert::Binary::C with debugging support or not by explicitly giving an argument to <i>Makefile.PL</i>. Use</p>

<pre>  perl Makefile.PL enable-debug
</pre>
<p>to enable debugging, or</p>

<pre>  perl Makefile.PL disable-debug
</pre>
<p>to disable debugging. The default will depend on how your perl binary was built. If it was built with &quot;-DDEBUGGING&quot;, Convert::Binary::C will be built with debugging support, too.</p>
<p>Once you have built Convert::Binary::C with debugging support, you can use the following syntax to enable debug output. Instead of</p>

<pre>  use Convert::Binary::C;
</pre>
<p>you simply say</p>

<pre>  use Convert::Binary::C debug =&gt; 'all';
</pre>
<p>which will enable all debug output. However, I don't recommend to enable all debug output, because that can be a fairly large amount.</p> <h3>Debugging options</h3>
<p>Instead of saying &quot;all&quot;, you can pass a string that consists of one or more of the following characters:</p>

<pre>  m   enable memory allocation tracing
  M   enable memory allocation &amp; assertion tracing
  
  h   enable hash table debugging
  H   enable hash table dumps
  
  d   enable debug output from the XS module
  c   enable debug output from the ctlib
  t   enable debug output about type objects
  
  l   enable debug output from the C lexer
  p   enable debug output from the C parser
  P   enable debug output from the C preprocessor
  r   enable debug output from the #pragma parser
  
  y   enable debug output from yacc (bison)
</pre>
<p>So the following might give you a brief overview of what's going on inside Convert::Binary::C:</p>

<pre>  use Convert::Binary::C debug =&gt; 'dct';
</pre>
<p>When you want to debug memory allocation using</p>

<pre>  use Convert::Binary::C debug =&gt; 'm';
</pre>
<p>you can use the Perl script <i>check_alloc.pl</i> that resides in the <i>ctlib/util/tool</i> directory to extract statistics about memory usage and information about memory leaks from the resulting debug output.</p> <h3>Redirecting debug output</h3>
<p>By default, all debug output is written to &quot;stderr&quot;. You can, however, redirect the debug output to a file with the &quot;debugfile&quot; option:</p>

<pre>  use Convert::Binary::C debug     =&gt; 'dcthHm',
                         debugfile =&gt; './debug.out';
</pre>
<p>If the file cannot be opened, you'll receive a warning and the output will go the &quot;stderr&quot; way again.</p>
<p>Alternatively, you can use the environment variables &quot;CBC_DEBUG_OPT&quot; and &quot;CBC_DEBUG_FILE&quot; to turn on debug output.</p>
<p>If Convert::Binary::C is built without debugging support, passing the &quot;debug&quot; or &quot;debugfile&quot; options will cause a warning to be issued. The corresponding environment variables will simply be ignored.</p> <h2>ENVIRONMENT</h2> <h3>&quot;CBC_ORDER_MEMBERS&quot;</h3>
<p>Setting this variable to a non-zero value will globally turn on hash key ordering for compound members. Have a look at the &quot;OrderMembers&quot; option for details.</p>
<p>Setting the variable to the name of a perl module will additionally use this module instead of the predefined modules for member ordering to tie the hashes to.</p> <h3>&quot;CBC_DEBUG_OPT&quot;</h3>
<p>If Convert::Binary::C is built with debugging support, you can use this variable to specify the debugging options.</p> <h3>&quot;CBC_DEBUG_FILE&quot;</h3>
<p>If Convert::Binary::C is built with debugging support, you can use this variable to redirect the debug output to a file.</p> <h3>&quot;CBC_DISABLE_PARSER&quot;</h3>
<p>This variable is intended purely for development. Setting it to a non-zero value disables the Convert::Binary::C parser, which means that no information is collected from the file or code that is parsed. However, the preprocessor will run, which is useful for benchmarking the preprocessor.</p> <h2>FLEXIBLE ARRAY MEMBERS AND INCOMPLETE TYPES</h2>
<p>Flexible array members are a feature introduced with ISO-C99. It's a common problem that you have a variable length data field at the end of a structure, for example an array of characters at the end of a message struct. ISO-C99 allows you to write this as:</p>

<pre>  struct message {
    long header;
    char data[];
  };
</pre>
<p>The advantage is that you clearly indicate that the size of the appended data is variable, and that the &quot;data&quot; member doesn't contribute to the size of the &quot;message&quot; structure.</p>
<p>When packing or unpacking data, Convert::Binary::C deals with flexible array members as if their length was adjustable. For example, &quot;unpack&quot; will adapt the length of the array depending on the input string:</p>

<pre>  $msg1 = $c-&gt;unpack('message', 'abcdefg');
  $msg2 = $c-&gt;unpack('message', 'abcdefghijkl');
</pre>
<p>The following data is unpacked:</p>

<pre>  $msg1 = {
    'header' =&gt; 1633837924,
    'data' =&gt; [
      101,
      102,
      103
    ]
  };
  $msg2 = {
    'header' =&gt; 1633837924,
    'data' =&gt; [
      101,
      102,
      103,
      104,
      105,
      106,
      107,
      108
    ]
  };
</pre>
<p>Similarly, pack will adjust the length of the output string according to the data you feed in:</p>

<pre>  use Data::Hexdumper;
  
  $msg = {
    header =&gt; 4711,
    data   =&gt; [0x10, 0x20, 0x30, 0x40, 0x77..0x88],
  };
  
  $data = $c-&gt;pack('message', $msg);
  
  print hexdump(data =&gt; $data);
</pre>
<p>This would print:</p>

<pre>    0x0000 : 00 00 12 67 10 20 30 40 77 78 79 7A 7B 7C 7D 7E : ...g..0@wxyz{|}~
    0x0010 : 7F 80 81 82 83 84 85 86 87 88                   : ..........
</pre>
<p>Incomplete types such as</p>

<pre>  typedef unsigned long array[];
</pre>
<p>are handled in exactly the same way. Thus, you can easily</p>

<pre>  $array = $c-&gt;unpack('array', '?'x20);
</pre>
<p>which will unpack the following array:</p>

<pre>  $array = [
    1061109567,
    1061109567,
    1061109567,
    1061109567,
    1061109567
  ];
</pre>
<p>You can also alter the length of an array using the &quot;Dimension&quot; tag.</p> <h2>FLOATING POINT VALUES</h2>
<p>When using Convert::Binary::C to handle floating point values, you have to be aware of some limitations.</p>
<p>You're usually safe if all your platforms are using the IEEE floating point format. During the Convert::Binary::C build process, the &quot;ieeefp&quot; feature will automatically be enabled if the host is using IEEE floating point. You can check for this feature at runtime using the &quot;feature&quot; function:</p>

<pre>  if (Convert::Binary::C::feature('ieeefp')) {
    # do something
  }
</pre>
<p>When IEEE floating point support is enabled, the module can also handle floating point values of a different byteorder.</p>
<p>If your host platform is not using IEEE floating point, the &quot;ieeefp&quot; feature will be disabled. Convert::Binary::C then will be more restrictive, refusing to handle any non-native floating point values.</p>
<p>However, Convert::Binary::C cannot detect the floating point format used by your target platform. It can only try to prevent problems in obvious cases. If you know your target platform has a completely different floating point format, don't use floating point conversion at all.</p>
<p>Whenever Convert::Binary::C detects that it cannot properly do floating point value conversion, it will issue a warning and will not attempt to convert the floating point value.</p> <h2>BITFIELDS</h2>
<p>Bitfield support in Convert::Binary::C is currently in an <b>experimental</b> state. You are encouraged to test it, but you should not blindly rely on its results.</p>
<p>You are also encouraged to supply layouting algorithms for compilers whose bitfield implementation is not handled correctly at the moment. Even better that the plain algorithm is of course a patch that adds a new bitfield layouting engine.</p>
<p>While bitfields may not be handled correctly by the conversion routines yet, they are always parsed correctly. This means that you can reliably use the declarator fields as returned by the &quot;struct&quot; or &quot;typedef&quot; methods. Given the following source</p>

<pre>  struct bitfield {
    int seven:7;
    int :1;
    int four:4, :0;
    int integer;
  };
</pre>
<p>a call to &quot;struct&quot; will return</p>

<pre>  @struct = (
    {
      'identifier' =&gt; 'bitfield',
      'align' =&gt; 1,
      'declarations' =&gt; [
        {
          'type' =&gt; 'int',
          'declarators' =&gt; [
            {
              'declarator' =&gt; 'seven:7'
            }
          ]
        },
        {
          'type' =&gt; 'int',
          'declarators' =&gt; [
            {
              'declarator' =&gt; ':1'
            }
          ]
        },
        {
          'type' =&gt; 'int',
          'declarators' =&gt; [
            {
              'declarator' =&gt; 'four:4'
            },
            {
              'declarator' =&gt; ':0'
            }
          ]
        },
        {
          'type' =&gt; 'int',
          'declarators' =&gt; [
            {
              'size' =&gt; 4,
              'offset' =&gt; 4,
              'declarator' =&gt; 'integer'
            }
          ]
        }
      ],
      'type' =&gt; 'struct',
      'size' =&gt; 8,
      'context' =&gt; 'bitfields.c(1)',
      'pack' =&gt; 0
    }
  );
</pre>
<p>No size/offset keys will currently be returned for bitfield entries.</p> <h2>MULTITHREADING</h2>
<p>Convert::Binary::C was designed to be thread-safe.</p> <h2>INHERITANCE</h2>
<p>If you wish to derive a new class from Convert::Binary::C, this is relatively easy. Despite their XS implementation, Convert::Binary::C objects are actually blessed hash references.</p>
<p>The XS data is stored in a read-only hash value for the key that is the empty string. So it is safe to use any non-empty hash key when deriving your own class. In addition, Convert::Binary::C does quite a lot of checks to detect corruption in the object hash.</p>
<p>If you store private data in the hash, you should override the &quot;clone&quot; method and provide the necessary code to clone your private data. You'll have to call &quot;SUPER::clone&quot;, but this will only clone the Convert::Binary::C part of the object.</p>
<p>For an example of a derived class, you can have a look at Convert::Binary::C::Cached.</p> <h2>PORTABILITY</h2>
<p>Convert::Binary::C should build and run on most of the platforms that Perl runs on:</p>
<ul> <li>Various Linux systems</li> <li>Various BSD systems</li> <li>HP-UX</li> <li>Compaq/HP Tru64 Unix</li> <li>Mac-OS X</li> <li>Cygwin</li> <li>Windows 98/NT/2000/XP</li>
</ul>
<p>Also, many architectures are supported:</p>
<ul> <li>Various Intel Pentium and Itanium systems</li> <li>Various Alpha systems</li> <li>HP PA-RISC</li> <li>Power-PC</li> <li>StrongARM</li>
</ul>
<p>The module should build with any perl binary from 5.004 up to the latest development version.</p> <h2>COMPARISON WITH SIMILAR MODULES</h2>
<p>Most of the time when you're really looking for Convert::Binary::C you'll actually end up finding one of the following modules. Some of them have different goals, so it's probably worth pointing out the differences.</p> <h3>C::Include</h3>
<p>Like Convert::Binary::C, this module aims at doing conversion from and to binary data based on C types. However, its configurability is very limited compared to Convert::Binary::C. Also, it does not parse all C code correctly. It's slower than Convert::Binary::C, doesn't have a preprocessor. On the plus side, it's written in pure Perl.</p> <h3>C::DynaLib::Struct</h3>
<p>This module doesn't allow you to reuse your C source code. One main goal of Convert::Binary::C was to avoid code duplication or, even worse, having to maintain different representations of your data structures. Like C::Include, C::DynaLib::Struct is rather limited in its configurability.</p> <h3>Win32::API::Struct</h3>
<p>This module has a special purpose. It aims at building structs for interfacing Perl code with Windows API code.</p> <h2>CREDITS</h2>
<ul> <li>Alain Barbet &lt;alian@cpan.org&gt; for testing and debugging support.</li> <li>Mitchell N. Charity for giving me pointers into various interesting directions.</li> <li>Alexis Denis for making me improve (externally) and simplify (internally) floating point support. He can also be blamed (indirectly) for the &quot;initializer&quot; method, as I need it in my effort to support bitfields some day.</li> <li>Michael J. Hohmann &lt;mjh@scientist.de&gt; for endless discussions on our way to and back home from work, and for making me think about supporting &quot;pack&quot; and &quot;unpack&quot; for compound members.</li> <li>Thorsten Jens &lt;thojens@gmx.de&gt; for testing the package on various platforms.</li> <li>Mark Overmeer &lt;mark@overmeer.net&gt; for suggesting the module name and giving invaluable feedback.</li> <li>Thomas Pornin &lt;pornin@bolet.org&gt; for his excellent &quot;ucpp&quot; preprocessor library.</li> <li>Marc Rosenthal for his suggestions and support.</li> <li>James Roskind, as his C parser was a great starting point to fix all the problems I had with my original parser based only on the ANSI ruleset.</li> <li>Gisbert W. Selke for spotting some interesting bugs and providing extensive reports.</li> <li>Steffen Zimmermann for a prolific discussion on the cloning algorithm.</li>
</ul> <h2>BUGS</h2>
<p>I'm sure there are still lots of bugs in the code for this module. If you find any bugs, Convert::Binary::C doesn't seem to build on your system or any of its tests fail, please report the issue at &lt;https://github.com/mhx/Convert-Binary-C/issues&gt;.</p> <h2>EXPERIMENTAL FEATURES</h2>
<p>Some features in Convert::Binary::C are marked as experimental. This has most probably one of the following reasons:</p>
<ul> <li>The feature does not behave in exactly the way that I wish it did, possibly due to some limitations in the current design of the module.</li> <li>The feature hasn't been tested enough and may completely fail to produce the expected results.</li>
</ul>
<p>I hope to fix most issues with these experimental features someday, but this may mean that I have to change the way they currently work in a way that's not backwards compatible. So if any of these features is useful to you, you can use it, but you should be aware that the behaviour or the interface may change in future releases of this module.</p> <h2>TODO</h2>
<p>If you're interested in what I currently plan to improve (or fix), have a look at the <i>TODO</i> file.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2024 Marcus Holland-Moritz. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The &quot;ucpp&quot; library is (c) 1998-2002 Thomas Pornin. For license and redistribution details refer to <i>ctlib/ucpp/README</i>.</p>
<p>Portions copyright (c) 1989, 1990 James A. Roskind.</p> <h2>SEE ALSO</h2>
<p>See ccconfig, perl, perldata, perlop, perlvar, Data::Dumper and Scalar::Util.</p>
