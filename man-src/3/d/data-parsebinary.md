---
title: "Data::ParseBinary(3)"
name: "data-parsebinary"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-parsebinary/"
description: "Data::ParseBinary – Yet Another parser for binary structures"
---

<p>Data::ParseBinary – Yet Another parser for binary structures</p> <h2>SYNOPSIS</h2>
<pre><code>    $s =
    Struct("Construct",
        Struct("Header",
            Magic("MZ"),
            Byte("Version"),
            UBInt32("Expire Date"),
            Enum(UBInt32("Data Type"),
                Array =&gt; 0,
                String =&gt; 1,
                Various =&gt; 2,
            ),
            Byte("Have Extended Header"),
            If ( sub { $_-&gt;ctx-&gt;{"Have Extended Header"} },
                CString("Author")
            ),
        ),
        Switch("data", sub { $_-&gt;ctx-&gt;{Header}-&gt;{"Data Type"} },
            {
                Array =&gt; Array(4, SBInt32("Signed Int 32")),
                String =&gt; PascalString("Name"),
                Various =&gt;
                    Struct("Various data",
                        NoneOf(Byte("value"), [4, 9]),
                        Padding(1), # byte
                        BitStruct("Mini Values",
                            Flag("done"),
                            Nibble("Short"),
                            Padding(1), #bit
                            SBInt16("something"),
                        ),
                    ),
            }
        ),
    );
    my $data = $s-&gt;parse("MZabcde\0\0\0\1\1semuel\0\x05fghij");
    # $data contains:
    #    {
    #        'Header' =&gt;
    #        {
    #            'Version' =&gt; 97,
    #            'Expire Date' =&gt; 1650680933
    #            'Data Type' =&gt; 'String',
    #            'Have Extended Header' =&gt; 1,
    #            'Author' =&gt; 'semuel',
    #        }
    #        'data' =&gt; 'fghij',
    #    }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a Perl Port for PyConstructs http://construct.wikispaces.com/</p>
<p>This module enables writing declarations for simple and complex binary structures, parsing binary to hash/array data structure, and building binary data from hash/array data structure.</p> <h2>Reference Code</h2> <h3>Struct</h3>
<pre>    $s = Struct(&quot;foo&quot;,
        UBInt8(&quot;a&quot;),
        UBInt16(&quot;b&quot;),
        Struct(&quot;bar&quot;,
            UBInt8(&quot;a&quot;),
            UBInt16(&quot;b&quot;),
        )
    );
    $data = $s-&gt;parse(&quot;ABBabb&quot;);
    # $data is { a =&gt; 65, b =&gt; 16962, bar =&gt; { a =&gt; 97, b =&gt; 25186 } }
</pre>
<p>This is the main building block of the module - the struct. Whenever there is the need to bind a few varibles together, use Struct. Many constructs receive only one sub-construct as parameter, (for example, all the conditional constructs) so use Struct.</p> <h3>Primitives</h3>
<p><i>Byte-Primitives</i></p>
<p>But this Struct is just an empy shell. we need to fill it with data types. So here is a list of primitive elements:</p>

<pre>    Byte, UBInt8, ULInt8 (All three are aliases to the same things)
    SBInt8, SLInt8
    UBInt16
    ULInt16
    SBInt16
    SLInt16
    UBInt32
    ULInt32
    SBInt32
    SLInt32
    BFloat32
    LFloat32
    UBInt64
    ULInt64
    SBInt64
    SLInt64
    BFloat64
    LFloat64
</pre>
<p>S - Signed, U - Unsigned, L - Little endian, B - Big Endian Samples:</p>

<pre>    UBInt16(&quot;foo&quot;)-&gt;parse(&quot;\x01\x02&quot;) == 258
    ULInt16(&quot;foo&quot;)-&gt;parse(&quot;\x01\x02&quot;) == 513
    UBInt16(&quot;foo&quot;)-&gt;build(31337) eq 'zi'
    SBInt16(&quot;foo&quot;)-&gt;build(-31337) eq &quot;\x85\x97&quot;
    SLInt16(&quot;foo&quot;)-&gt;build(-31337) eq &quot;\x97\x85&quot;
</pre>
<p>And of course, see Struct above to how bundle a few primitives together.</p>
<p>Be aware that the Float data type is not portable between platforms. So it is advisable not to use it when there is an alternative.</p>
<p><i>Bit-Primitives</i></p>

<pre>    Flag, Bit (1 bit)
    Nibble (4 bits)
    Octet (8 bits, equal to &quot;Byte&quot;)
    BitField (variable length)
</pre>
<p>These primitive are bit-wide. however, unless using BitStruct, they take a whole byte from the input stream. Take for example this struct:</p>

<pre>    $s = Struct(&quot;bits&quot;,
        Flag(&quot;a&quot;),
        Nibble(&quot;b&quot;),
    );
    $data = $s-&gt;parse(&quot;\x25\x27&quot;);
    # data is { a =&gt; 1, b =&gt; 7 }
</pre>
<p>&quot;\x25\x27&quot; is 0010010100100111 in binary. The Flag is first, and it takes one byte from the stream (00100101) use the last bit (1) and discard the rest. After it comes the Mibble, that takes a byte too, (00100111) use the last four bits (0111) and discard the rest.</p>
<p>If you need these bits to be packed tight together, see BitStruct.</p>
<p>Examples for the rest of the bit constructs:</p>

<pre>    $s = Struct(&quot;bits&quot;,
        Octet(&quot;a&quot;),
        BitField(&quot;b&quot;, 5),
    );
    $data = $s-&gt;parse(&quot;\x25\x27&quot;);
    # data is { a =&gt; 37, b =&gt; 7 }
</pre> <h3>Meta-Constructs</h3>
<p>Life isn't always simple. If you only have a rigid structure with constance types, then you can use other modules, that are far simplier. hack, use pack/unpack.</p>
<p>So if you have more complicate requirements, welcome to the meta-constructs. Basically, you pass a code ref to the meta-construct, which will be used while parsing and building.</p>
<p>For every data that the code ref needs, the $_ variable is loaded with all the data that you need. $_-&gt;ctx is equal to $_-&gt;<b>ctx</b>(0), that returns hash-ref containing all the data that the current struct parsed. Is you want to go another level up, just request $_-&gt;<b>ctx</b>(1).</p>
<p>Also avialble are $_-&gt;obj, when need to inspect the current object, (see RepeatUntil) and $_-&gt;stream, which gives the current stream. (mostly used as $_-&gt;stream-&gt;tell to get the current location)</p>
<p>As a rule, everywhere a code-ref is used, a simple number can be used too. If it doesn't - it's a bug. please report it.</p> <h3>Meta-Primitives</h3>
<p><i>Field (Bytes)</i></p>
<p>The first on is the field. a Field is a chunk of bytes, with variable length:</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Byte(&quot;length&quot;),
        Field(&quot;data&quot;, sub { $_-&gt;ctx-&gt;{length} }),
    );
</pre>
<p>(it can be also in constent length, by replacing the code section with, for example, 4) So we have struct, that the first byte is the length of the field, and after that the field itself. An example:</p>

<pre>    $data = $s-&gt;parse(&quot;\x03ABC&quot;);
    # $data is {length =&gt; 3, data =&gt; &quot;ABC&quot;} 
    $data = $s-&gt;parse(&quot;\x04ABCD&quot;);
    # $data is {length =&gt; 4, data =&gt; &quot;ABCD&quot;}
</pre>
<p>And so on.</p>
<p>Field is also called Bytes.</p>
<p><i>Value</i></p>
<p>A calculated value - not in the stream. It is calculated on both parse and build.</p>

<pre>    $s = Struct(&quot;foo&quot;,
        UBInt8(&quot;width&quot;),
        UBInt8(&quot;height&quot;),
        Value(&quot;total_pixels&quot;, sub { $_-&gt;ctx-&gt;{width} * $_-&gt;ctx-&gt;{height}}),
    );
</pre>
<p><i>Alias</i></p>
<p>Copies &quot;a&quot; to &quot;b&quot;.</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Byte(&quot;a&quot;),
        Alias(&quot;b&quot;, &quot;a&quot;),
    );
    $data = $s-&gt;parse(&quot;\x25&quot;);
    # $data is { a =&gt; 37, b =&gt; 37 }
</pre> <h3>Conditionals</h3>
<p><i>If / IfThenElse</i></p>
<p>Basic branching:</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Flag(&quot;has_options&quot;),
        If(sub { $_-&gt;ctx-&gt;{has_options} },
            Bytes(&quot;options&quot;, 5)
        )
    );
</pre>
<p>The If statment takes it's name from the contained construct, and return undef of the condition is not met.</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Flag(&quot;long_options&quot;),
        IfThenElse(&quot;options&quot;, sub { $_-&gt;ctx-&gt;{long_options} },
            Bytes(&quot;Long Options&quot;, 5),
            Bytes(&quot;Short Options&quot;, 3),
        ),
    );
</pre>
<p>The IfThenElse discard the name of the contained consturct, and use its own.</p>
<p><i>Switch</i></p>
<p>Multi branching. Can operate on numbers or strings. In the first example used with Enum to convert a value to string.</p>
<p>The Switch discard the name of the contained consturcts, and use its own. return undef if $DefaultPass is used.</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Enum(Byte(&quot;type&quot;),
            INT1 =&gt; 1,
            INT2 =&gt; 2,
            INT4 =&gt; 3,
            STRING =&gt; 4,
        ),
        Switch(&quot;data&quot;, sub { $_-&gt;ctx-&gt;{type} },
            {
                INT1 =&gt; UBInt8(&quot;spam&quot;),
                INT2 =&gt; UBInt16(&quot;spam&quot;),
                INT4 =&gt; UBInt32(&quot;spam&quot;),
                STRING =&gt; String(&quot;spam&quot;, 6),
            }
        )
    );
    $data = $s-&gt;parse(&quot;\x01\x12&quot;);
    # $data is {type =&gt; &quot;INT1&quot;, data =&gt; 18}
    $data = $s-&gt;parse(&quot;\x02\x12\x34&quot;);
    # $data is {type =&gt; &quot;INT2&quot;, data =&gt; 4660}
    $data = $s-&gt;parse(&quot;\x04abcdef&quot;);
    # $data is {type =&gt; &quot;STRING&quot;, data =&gt; 'abcdef'}
</pre>
<p>And so on. Switch also have a default option:</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Byte(&quot;type&quot;),
        Switch(&quot;data&quot;, sub { $_-&gt;ctx-&gt;{type} },
            {
                1 =&gt; UBInt8(&quot;spam&quot;),
                2 =&gt; UBInt16(&quot;spam&quot;),
            },
            default =&gt; UBInt8(&quot;spam&quot;)
        )
    );
</pre>
<p>And can use $DefaultPass that make it to no-op.</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Byte(&quot;type&quot;),
        Switch(&quot;data&quot;, sub { $_-&gt;ctx-&gt;{type} },
            {
                1 =&gt; UBInt8(&quot;spam&quot;),
                2 =&gt; UBInt16(&quot;spam&quot;),
            },
            default =&gt; $DefaultPass,
        )
    );
    $data = $s-&gt;parse(&quot;\x01\x27&quot;);
    # $data is { type =&gt; 1, data =&gt; 37 }
</pre>
<p>$DefaultPass is valid also as one of the options:</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Byte(&quot;type&quot;),
        Switch(&quot;data&quot;, sub { $_-&gt;ctx-&gt;{type} },
            {
                1 =&gt; $DefaultPass,
                2 =&gt; UBInt16(&quot;spam&quot;),
            },
            default =&gt; UBInt8(&quot;spam&quot;),
        )
    );
    $data = $s-&gt;parse(&quot;\x01\x27&quot;);
    # $data is { type =&gt; 1, data =&gt; undef }
</pre> <h3>Loops</h3>
<p><i>Array</i></p>
<p>Array, as any meta construct, and have constant length or variable lenght.</p>

<pre>    # This is an Array of four bytes
    $s = Array(4, UBInt8(&quot;foo&quot;));
    $data = $s-&gt;parse(&quot;\x01\x02\x03\x04&quot;);
    # $data is [1, 2, 3, 4]
    # Array with variable length
    $s = Struct(&quot;foo&quot;,
        Byte(&quot;length&quot;),
        Array(sub { $_-&gt;ctx-&gt;{length}}, UBInt16(&quot;data&quot;)),
    );
    $data = $s-&gt;parse(&quot;\x03\x00\x01\x00\x02\x00\x03&quot;);
    # $data is {length =&gt; 3, data =&gt; [1, 2, 3]}
</pre>
<p><i>RepeatUntil</i></p>
<p>RepeatUntil gets for every round to inspect data on $_-&gt;obj:</p>

<pre>    $s = RepeatUntil(sub {$_-&gt;obj eq &quot;\x00&quot;}, Field(&quot;data&quot;, 1));
    $data = $s-&gt;parse(&quot;abcdef\x00this is another string&quot;);
    # $data is [qw{a b c d e f}, &quot;\0&quot;]
</pre> <h3>Adapters</h3>
<p>Adapters are constructs that transform the data that they work on. It wraps some underlining structure, and present the data in a new, easier to use, way. There are some built-in adapters for general use, but it is easy to write one of your own.</p>
<p>This is actually the easiest way to extend the framework. For creating an adapter, the class should inherent from the Data::ParseBinary::Adapter class. For example, we will take the IP address. An IP address can be viewed as four bytes, or one unsigned long integer, but humans like to see it as dotted numbers. (&quot;1.2.3.4&quot;) Here is how I would have done it. First, I'll write an adapter class:</p>

<pre>    package IpAddressAdapter;
    our @ISA = qw{Data::ParseBinary::Adapter};
    sub _encode {
        my ($self, $tvalue) = @_;
        return [split '\.', $tvalue];
    }
    sub _decode {
        my ($self, $value) = @_;
        return join '.', @$value;
    }
</pre>
<p>This adapter transforms dotted IP address (&quot;1.2.3.4&quot;) to four numbers. Each number size is &quot;byte&quot;, so we will use an array of four bytes. For actually creating one we should write:</p>

<pre>    my $ipAdapter = IpAddressAdapter-&gt;create(Array(4, Byte(&quot;foo&quot;)));
</pre>
<p>(An adapter inherits its name from the underlying data construct)</p>
<p>Or we can create a little function:</p>

<pre>    sub IpAddressAdapterFunc {
        my $name = shift;
        IpAddressAdapter-&gt;create(Array(4, Byte($name)));
    }
</pre>
<p>And then:</p>

<pre>    IpAddressAdapterFunc(&quot;foo&quot;)-&gt;parse(&quot;\x01\x02\x03\x04&quot;);
    # will return &quot;1.2.3.4&quot;
</pre>
<p>On additional note, it is possible to declare an &quot;init&quot; sub inside IpAddressAdapter, that will receive any extra parameter that &quot;create&quot; recieved.</p>
<p><i>Enum</i></p>
<p>One of the built-in Adapters is Enum:</p>

<pre>    $s = Enum(Byte(&quot;protocol&quot;),
        TCP =&gt; 6,
        UDP =&gt; 17,
    );
    $s-&gt;parse(&quot;\x06&quot;) # return 'TCP'
    $s-&gt;parse(&quot;\x11&quot;) # return 'UDP'
    $s-&gt;build(&quot;TCP&quot;) # returns &quot;\x06&quot;
</pre>
<p>It is also possible to have a default:</p>

<pre>    $s = Enum(Byte(&quot;protocol&quot;),
        TCP =&gt; 6,
        UDP =&gt; 17,
        _default_ =&gt; blah =&gt; 99,
    );
    $s-&gt;parse(&quot;\x12&quot;) # returns 'blah'
</pre>
<p>Please note that the default tag must not be one of the supplied pairs. And finally:</p>

<pre>    $s = Enum(Byte(&quot;protocol&quot;),
        TCP =&gt; 6,
        UDP =&gt; 17,
        _default_ =&gt; $DefaultPass,
    );
    $s-&gt;parse(&quot;\x12&quot;) # returns 18
</pre>
<p>$DefaultPass tells Enum that if it isn't familiar with the value, pass it alone.</p>
<p><i>FlagsEnum</i></p>
<p>If the field represent a set of flags, then the library provide a construct just for that:</p>

<pre>    $s = FlagsEnum(ULInt16(&quot;characteristics&quot;),
        RELOCS_STRIPPED =&gt; 0x0001,
        EXECUTABLE_IMAGE =&gt; 0x0002,
        LINE_NUMS_STRIPPED =&gt; 0x0004,
        REMOVABLE_RUN_FROM_SWAP =&gt; 0x0400,
        BIG_ENDIAN_MACHINE =&gt; 0x8000,
    );
    $data = $s-&gt;parse(&quot;\2\4&quot;);
    # $data is { EXECUTABLE_IMAGE =&gt; 1, REMOVABLE_RUN_FROM_SWAP =&gt; 1 };
</pre>
<p>Of course, this is equvalent to creating a BitStruct, and specifing Flag-s in the correct positions, and so on. but this is an easier way.</p> <h3>Validators</h3>
<p>Validator... validate. they validate that the value on the stream is an expected one, and they validate that the value that need to be written to the stream is a correct one. otherwise, throws an exception.</p>
<p><i>OneOf / NoneOf</i></p>

<pre>    OneOf(UBInt8(&quot;foo&quot;), [4,5,6,7])-&gt;parse(&quot;\x05&quot;) # return 5
    OneOf(UBInt8(&quot;foo&quot;), [4,5,6,7])-&gt;parse(&quot;\x08&quot;) # dies.
    NoneOf(UBInt8(&quot;foo&quot;), [4,5,6,7])-&gt;parse(&quot;\x08&quot;) # returns 8
    NoneOf(UBInt8(&quot;foo&quot;), [4,5,6,7])-&gt;parse(&quot;\x05&quot;) # dies
</pre>
<p><i>Const</i></p>

<pre>    $s = Const(Bytes(&quot;magic&quot;, 6), &quot;FOOBAR&quot;);
</pre>
<p>On parsing: verify that the correct value is being read, and return it.</p>
<p>On building: if value is supplied, verify that it is the correct one. if the value is not supplied, insert the correct one.</p>
<p><i>Magic</i></p>

<pre>    Magic(&quot;\x89PNG\r\n\x1a\n&quot;)
</pre>
<p>A constant string that is written / read and verified to / from the stream. For example, every PNG file starts with eight pre-defined bytes. this construct handle them, transparant to the calling program. (you don't need to supply a value, nor you will see the parsed value)</p> <h3>BitStruct</h3>
<p>As said in the section about Bit-Primitives, these primitives are not packed tightly, and each will take complete bytes from the stream. If you need to pack them tightly, use BitStruct:</p>

<pre>    $s = BitStruct(&quot;foo&quot;,
        BitField(&quot;a&quot;, 3), # three bit int
        Flag(&quot;b&quot;),  # one bit
        Nibble(&quot;c&quot;),  # four bit int
        BitField(&quot;d&quot;, 5), # five bit int
    );
    $data = $s-&gt;parse(&quot;\xe1\xf2&quot;);
    # $data is { a =&gt; 7, b =&gt; 0, c =&gt; 1, d =&gt; 30 }
</pre>
<p>As can be seen, we start with 1110000111110010. The it is being splitted as a=111, b=0, c=0001, d=11110 and the rest (010) is discard.</p>
<p>BitStruct can be inside other BitStruct. Inside BitStruct, Struct and BitStruct are equivalents.</p>

<pre>    $s = BitStruct(&quot;foo&quot;,
        BitField(&quot;a&quot;, 3),
        Flag(&quot;b&quot;),
        Nibble(&quot;c&quot;),
        Struct(&quot;bar&quot;,
            Nibble(&quot;d&quot;),
            Bit(&quot;e&quot;),
            Octet(&quot;f&quot;),
        )
    );
    $data = $s-&gt;parse(&quot;\xe1\xf2\x34&quot;);
    # $data is { a =&gt; 7, b =&gt; 0, c =&gt; 1, bar =&gt; { d =&gt; 15, e =&gt; 0, f =&gt; 70 } }
</pre>
<p>It is possible to mix a byte-primitives inside a BitStruct:</p>

<pre>    $s = BitStruct(&quot;foo&quot;,
        BitField(&quot;a&quot;, 3),
        UBInt16(&quot;int data&quot;),
        Nibble(&quot;b&quot;),
    );
    $data = $s-&gt;parse(&quot;\xe1\xf2\x34&quot;);
    # $data is { a =&gt; 7, &quot;int data&quot; =&gt; 3985, b =&gt; 10 }
</pre>
<p>Just be aware that this UBInt16 starts from the middle of the first byte, and ends in the middle of the third.</p>
<p>BitStruct is based on a BitStream (see Stream) that is not seekable. So it can't contain any construct that require seekability.</p>
<p><i>Bitwise</i></p>
<p>Use Bitwise when you are not under a BitStream, and you have single construct that need to be packed by bits, and you don't want to create another hash for just this construct. Here is an example from BMP:</p>

<pre>    Bitwise(Array(sub { $_-&gt;ctx(2)-&gt;{width} }, Nibble(&quot;index&quot;)));
</pre>
<p>We have an array of Nibble, that need to be packed together.</p> <h3>ReversedBitStruct and ReversedBitField</h3>
<p>BitStruct assumes that each byte is arranged, bit-wise, from the most significante bit (MSB) to the least significante bit. (LSB) However, it is not always true.</p>
<p>Lets say that you bytes are:</p>

<pre>          MSB             LSB
    Byte 1: A B C D E F G H
    Byte 2: I J K M L N O P
</pre>
<p>And suppose that you have a bit-struct with three fields. AF1 is three bits, AF2 is one bit, and AF3 is eight bits. so if:</p>

<pre>    AF1=ABC, AF2=D, AF3=EFGHIJKM
    use: BitStruct with BitField
    AF1=CBA, AF2=D, AF3=MKJIHGFE
    use: BitStruct with ReversedBitField
    AF1=HGF, AF2=E, AF3=DCBAPONL
    use: ReversedBitStruct with BitField
    AF1=FGH, AF2=E, AF3=LNOPABCD
    use: ReversedBitStruct with ReversedBitField
</pre> <h3>Padding</h3>
<p>Padding remove bytes from the stream</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Padding(2),
        Flag(&quot;myflag&quot;),
        Padding(5),
    );
    $data = $s-&gt;parse(&quot;\x00\x00\x01\x00\x00\x00\x00\x00&quot;);
    # $data is { myflag =&gt; 1 }
</pre>
<p>However, if woring on Bit Stream, then Padding takes bits and not bytes</p>

<pre>    $s = BitStruct(&quot;foo&quot;,
        Padding(2),
        Flag(&quot;myflag&quot;),
        Padding(5),
    );
    $data = $s-&gt;parse(&quot;\x20&quot;);
    # $data is { myflag =&gt; 1 }
</pre>
<p>Padding is a meta-construct, can take code ref instead of a number</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Byte(&quot;count&quot;),
        Padding( sub { $_-&gt;ctx-&gt;{count} } ),
        Flag(&quot;myflag&quot;),
    );
    $data = $s-&gt;parse(&quot;\x02\0\0\1&quot;);
    # $data is { count =&gt; 2, muflag =&gt; 1 }
</pre> <h3>Peeking and Jumping</h3>
<p>Not all parsing is linear. sometimes you need to peek ahead to see if a certain value exists ahead, or maybe you know where the data is, it's just that it is some arbitary number of bytes ahead. or before.</p>
<p><i>Pointer and Anchor</i></p>
<p>Pointers are another animal of meta-struct. For example:</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Pointer(sub { 4 }, Byte(&quot;data1&quot;)),   # &lt;-- data1 is at (absolute) position 4
        Pointer(sub { 7 }, Byte(&quot;data2&quot;)),   # &lt;-- data2 is at (absolute) position 7
    );
    $data = $s-&gt;parse(&quot;\x00\x00\x00\x00\x01\x00\x00\x02&quot;);
    # $data is {data1=&gt; 1 data2=&gt;2 }
</pre>
<p>Literaly is says: jump to position 4, read byte, return to the beginning, jump to position 7, read byte, return to the beginning.</p>
<p>Anchor can help a Pointer to find it's target:</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Byte(&quot;padding_length&quot;),
        Padding(sub { $_-&gt;ctx-&gt;{padding_length} } ),
        Byte(&quot;relative_offset&quot;),
        Anchor(&quot;absolute_position&quot;),
        Pointer(sub { $_-&gt;ctx-&gt;{absolute_position} + $_-&gt;ctx-&gt;{relative_offset} }, Byte(&quot;data&quot;)),
    );
    $data = $s-&gt;parse(&quot;\x05\x00\x00\x00\x00\x00\x03\x00\x00\x00\xff&quot;);
    # $data is { absolute_position=&gt; 7, relative_offset =&gt; 3, data =&gt; 255, padding_length =&gt; 5 }
</pre>
<p>Anchor saves the current location in the stream, enable the Pointer to jump to location relative to it.</p>
<p>Also, $_-&gt;stream-&gt;tell will point you to the current location, giving the ability for relative location without using Anchor. The above construct is quevalent to:</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Byte(&quot;padding_length&quot;),
        Padding(sub { $_-&gt;ctx-&gt;{padding_length} } ),
        Byte(&quot;relative_offset&quot;),
        Pointer(sub { $_-&gt;stream-&gt;tell + $_-&gt;ctx-&gt;{relative_offset} }, Byte(&quot;data&quot;)),
    );
</pre>
<p><i>Peek</i></p>

<pre>    $s = Struct(&quot;foo&quot;,
        Byte(&quot;a&quot;),
        Peek(Byte(&quot;b&quot;)),
        Byte(&quot;c&quot;),
    );
</pre>
<p>Peek is like Pointer with two differences: one that it is no-op on build. second the location is calculated relative to the current location, while with Pointer it's absolute position.</p>
<p>If no distance is supplied, zero is assumed. it is posible to supply constant distance, (i.e. 5) or code ref. Examples:</p>

<pre>    Peek(UBInt16(&quot;b&quot;), 5) # Peek 5 bytes ahead
    Peek(UBInt16(&quot;b&quot;), sub { $_-&gt;ctx-&gt;{this_far} }) # calculated number of bytes ahead
</pre> <h3>Strings</h3>
<p><i>Char</i></p>
<p>The Char construct represent a single character. This can mean one byte, or if it have encoding attached, a multi-byte character.</p>

<pre>    $s = Char(&quot;c&quot;, &quot;utf8&quot;);
    $s-&gt;build(&quot;\x{1abcd}&quot;);
    # returns &quot;\xf0\x9a\xaf\x8d&quot;
</pre>
<p>The allowded encodings are:</p>

<pre>    UTF-32LE
    UTF-32BE
    UTF-16LE
    UTF-16BE
    UTF-8
    utf8
    or any single-byte encoding supported by the Encode module
    for example: iso-8859-8
</pre>
<p>If you don't know if your unicode string is BE or LE, then it's probably BE.</p>
<p><i>String (constant length / meta)</i></p>
<p>A string with constant length:</p>

<pre>    String(&quot;foo&quot;, 5)-&gt;parse(&quot;hello&quot;)
    # returns &quot;hello&quot;
</pre>
<p>A string with variable length, and encoding:</p>

<pre>    String(&quot;description&quot;, sub { $_-&gt;ctx-&gt;{description_size} }, encoding =&gt; 'UTF-16LE' )
</pre>
<p>The string length is specified in *characters*, not bytes.</p>
<p><i>PaddedString</i></p>
<p>A Padded string with constant length:</p>

<pre>    $s = PaddedString(&quot;foo&quot;, 10, padchar =&gt; &quot;X&quot;, paddir =&gt; &quot;right&quot;);
    $s-&gt;parse(&quot;helloXXXXX&quot;) # return &quot;hello&quot;
    $s-&gt;build(&quot;hello&quot;) # return 'helloXXXXX'
</pre>
<p>I think that it speaks for itself. only that paddir can be one of qw{right left center}, and there can be also trimdir that can be &quot;right&quot; or &quot;left&quot;.</p>
<p>When encoding is supplied, for example:</p>

<pre>    $s = PaddedString(&quot;foo&quot;, 10, encoding =&gt; &quot;utf8&quot;);
</pre>
<p>The String length is still specified in *bytes*, not characters. If anyone ever encouter a padded constant length string with multi byte encoding that it's length is specified in characters, please send me an email.</p>
<p><i>PascalString</i></p>
<p>PascalString - String with a length marker in the beginning:</p>

<pre>    $s = PascalString(&quot;foo&quot;);
    $s-&gt;build(&quot;hello world&quot;) # returns &quot;\x0bhello world&quot;
</pre>
<p>The marker can be of any kind:</p>

<pre>    $s = PascalString(&quot;foo&quot;, \&amp;UBInt16);
    $s-&gt;build(&quot;hello&quot;) # returns &quot;\x00\x05hello&quot;
</pre>
<p>(the marker can be pointer to any function that get a name and return construct. And on parse that construct should return a value. like the built-in primitives for example)</p>
<p>With encoding:</p>

<pre>    $s = PascalString(&quot;foo&quot;, undef, &quot;utf8&quot;);
</pre>
<p>The string length is specified in *characters*, not bytes.</p>
<p><i>CString</i></p>
<p>And finally, CString:</p>

<pre>    $s = CString(&quot;foo&quot;);
    $s-&gt;parse(&quot;hello\x00&quot;) # returns 'hello'
</pre>
<p>Can have many optional terminators:</p>

<pre>    $s = CString(&quot;foo&quot;, terminators =&gt; &quot;XYZ&quot;);
    $s-&gt;parse(&quot;helloY&quot;) # returns 'hello'
</pre>
<p>With encoding:</p>

<pre>    $s = CString(&quot;foo&quot;, encoding =&gt; &quot;utf8&quot;);
</pre> <h3>Union / RoughUnion</h3>
<pre>    $s = Union(&quot;foo&quot;,
        UBInt32(&quot;a&quot;),
        UBInt16(&quot;b&quot;)
    );
    $data = $s-&gt;parse(&quot;\xaa\xbb\xcc\xdd&quot;);
    # $data is { a =&gt; 2864434397, b =&gt; 43707 }
</pre>
<p>A Union. currently work only with constant-size constructs, (like primitives, Struct and such) but not on bit-stream.</p>

<pre>    $s = Struct(&quot;records&quot;,
        ULInt32(&quot;record_size&quot;),
        RoughUnion(&quot;params&quot;,
            Field(&quot;raw&quot;, sub { $_-&gt;ctx(1)-&gt;{record_size} - 8 }),
            Array(sub { int(($_-&gt;ctx(1)-&gt;{record_size} - 8) / 4) }, ULInt32(&quot;params&quot;)),
        ),
    );
</pre>
<p>RoughUnion is a type of Union, that doesn't check the size of it's sub-constructs. it is used when we don't know before-hand the size of the sub-constructs, and the size of the union as a whole. In the above example, we assume that if the union target is the array of integers, then it probably record_size % 4 = 0.</p>
<p>If it's not, and we build this construct from the array, then we will be a few bytes short.</p> <h3>Aligned</h3>
<pre>    $s = Struct(&quot;bmp&quot;,
        ULInt32(&quot;width&quot;),
        ULInt32(&quot;height&quot;),
        Array(
            sub { $_-&gt;ctx-&gt;{height} },
            Aligned(
                Array(
                    sub { $_-&gt;ctx(2)-&gt;{width} },
                    Byte(&quot;index&quot;)
                ),
            4),
        ),
    );
</pre>
<p>Aligned make sure that the contained construct's size if dividable by $modulo. the syntex is:</p>

<pre>    Aligned($subcon, $modulo);
</pre>
<p>In the above example, we have an excert from the BMP parser. each pixel is a byte. There is an array of lines (height) that each line is an array of pixels. each line is aligned to a four bytes boundary.</p>
<p>The modulo can be any number. 2, 4, 8, 7, 23.</p> <h3>Terminator</h3>
<pre>    Terminator()-&gt;parse(&quot;&quot;)
</pre>
<p>verify that we reached the end of the stream. Not very useful, unless you are processing a file and need to verify that you have reached the end</p> <h3>LasyBound</h3>
<p>This construct is estinental for recoursive constructs.</p>

<pre>    $s = Struct(&quot;foo&quot;,
        Flag(&quot;has_next&quot;),
        If(sub { $_-&gt;ctx-&gt;{has_next} }, LazyBound(&quot;next&quot;, sub { $s })),
    );
    $data = $s-&gt;parse(&quot;\x01\x01\x01\x00&quot;);
    # $data is:
    #    {
    #        has_next =&gt; 1,
    #        next =&gt; {
    #            has_next =&gt; 1,
    #            next =&gt; {
    #                has_next =&gt; 1,
    #                next =&gt; {
    #                    has_next =&gt; 0,
    #                    next =&gt; undef
    #                }
    #            }
    #        }
    #    }
</pre> <h3>Sequence</h3>
<p>Similar to Struct, just return an arrat reference instead of hash ref</p>

<pre>    $s = Sequence(&quot;foo&quot;,
        UBInt8(&quot;a&quot;),
        UBInt16(&quot;b&quot;),
        Sequence(&quot;bar&quot;,
            UBInt8(&quot;a&quot;),
            UBInt16(&quot;b&quot;),
        )
    );
    $data = $s-&gt;parse(&quot;ABBabb&quot;);
    # $data is [ 65, 16962, [ 97, 25186 ] ]
</pre>
<p>Be aware that not every construct works well under Sequence. For example, Value will have problems on building. Using Struct is prefered.</p> <h2>Depricated Constructs</h2>
<p>A few construct are being depricated - for the reason that while parsing a binary stream, you should know before-hand what are you going to get. If needed, it is possible to use Peek or Pointer to look ahead.</p>
<p>These will be exported only by request, or by using the :all tag</p>

<pre>        use Data::ParseBinary qw{:all};
        use Data::ParseBinary qw{UNInt64 OptionalGreedyRange};
</pre> <h3>Primitives</h3>
<p>The following primitives are depricated, because I don't think it's good practice to declare a structure with native-order byte order. What if someone will run your program in a machine with the oposite byte order?</p>
<p>N stand for Platform natural</p>

<pre>    UNInt8
    SNInt8
    UNInt16
    SNInt16
    UNInt32
    SNInt32
    UNInt64
    SNInt64
    NFloat32
    NFloat64
</pre>
<p>These will be exported only by request, or by using the :NATURALS tag</p>

<pre>        use Data::ParseBinary qw{:NATURALS};
</pre> <h3>Ranges</h3>
<p>Please use Array, with constant or dynamic number of elements</p>

<pre>    # This is an array for 3 to 7 bytes
    $s = Range(3, 7, UBInt8(&quot;foo&quot;));
    $data = $s-&gt;parse(&quot;\x01\x02\x03&quot;);
    $data = $s-&gt;parse(&quot;\x01\x02\x03\x04\x05\x06\x07\x08\x09&quot;);
    # in the last example, will take only 7 bytes from the stream
    
    # A range with at least one byte, unlimited
    $s = GreedyRange(UBInt8(&quot;foo&quot;));
    
    # A range with zero to unlimited bytes
    $s = OptionalGreedyRange(UBInt8(&quot;foo&quot;));
</pre> <h3>Optional</h3>
<p>Optional construct may or may not be in the stream. Of course, it need a seekable stream. The optional section usually have a Const in them, that indicates is this section exists.</p>

<pre>    my $wmf_file = Struct(&quot;wmf_file&quot;,
        Optional(
            Struct(&quot;placeable_header&quot;,
                Const(ULInt32(&quot;key&quot;), 0x9AC6CDD7),
                ULInt16(&quot;handle&quot;),
            ),
        ),
        ULInt16(&quot;version&quot;),
        ULInt32(&quot;size&quot;), # file size is in words
    );
</pre>
<p>A better way is to Peek ahead, and decide if this part exists:</p>

<pre>    my $wmf_file = Struct(&quot;wmf_file&quot;,
        Peek(ULInt32(&quot;header_key&quot;)),
        If(sub { $_-&gt;ctx-&gt;{header_key} == 0x9AC6CDD7 },
            Struct(&quot;placeable_header&quot;,
                Const(ULInt32(&quot;key&quot;), 0x9AC6CDD7),
                ULInt16(&quot;handle&quot;),
            ),
        ),
        ULInt16(&quot;version&quot;),
        ULInt32(&quot;size&quot;), # file size is in words
    );
</pre> <h2>Streams</h2>
<p>Until now, everything worked in single-action. build built one construct, and parse parsed one construct from one string. But suppose the string have more then one construct in it? Suppose we want to write two constructs into one string? (and if these constructs are in bit-mode, we can't create and just join them)</p>
<p>So, anyway, we have streams. A stream is an object that let a construct read and parse bytes from, or build and write bytes to.</p>
<p>Please note, that some constructs can only work on seekable streams.</p> <h3>String</h3>
<p>is seekable, not bit-stream</p>
<p>This is the most basic stream.</p>

<pre>    $data = $s-&gt;parse(&quot;aabb&quot;);
    # is equivalent to:
    $stream = CreateStreamReader(&quot;aabb&quot;);
    $data = $s-&gt;parse($stream);
    # also equivalent to:
    $stream = CreateStreamReader(String =&gt; &quot;aabb&quot;);
    $data = $s-&gt;parse($stream);
</pre>
<p>Being that String is the default stream type, it is not needed to specify it. So, if there is a string contains two or more structs, that the following code is possible:</p>

<pre>    $stream = CreateStreamReader(String =&gt; $my_string);
    $data1 = $s1-&gt;parse($stream);
    $data2 = $s2-&gt;parse($stream);
</pre>
<p>The other way is equally possible:</p>

<pre>    $stream = CreateStreamWriter(String =&gt; undef);
    $s1-&gt;build($data1);
    $s2-&gt;build($data2);
    $my_string = $stream-&gt;Flush();
</pre>
<p>The Flush command in Writer Stream says: finish doing whatever you do, and return your internal object. For string writer it is simply return the string that it built. Wrapping streams (like Bit, StringBuffer) finish whatever they are doing, flush the data to the internal stream, and call Flush on that internal stream.</p>
<p>The special case here is Wrap, that does not call Flush on the internal stream. usefull for some configurations. a Flush operation happens in the end of every build operation automatically, and when a stream being destroyed.</p>
<p>In creation, the following lines are equvalent:</p>

<pre>    $stream = CreateStreamWriter(undef);
    $stream = CreateStreamWriter('');
    $stream = CreateStreamWriter(String =&gt; undef);
    $stream = CreateStreamWriter(String =&gt; '');
</pre>
<p>Of course, it is possible to create String Stream with inital string to append to:</p>

<pre>    $stream = CreateStreamWriter(String =&gt; &quot;aabb&quot;);
</pre>
<p>And any sequencal build operation will append to the &quot;aabb&quot; string.</p> <h3>StringRef</h3>
<p>is seekable, not bit-stream</p>
<p>Mainly for cases when the string is to big to play around with. Writer:</p>

<pre>    my $string = '';
    $stream = CreateStreamWriter(StringRef =&gt; \$string);
    ... do build operations ...
    # and now the data in $string.
    # or refer to: ${ $stream-&gt;Flush() }
</pre>
<p>Because Flush returns what's inside the stream - in this case a reference to a string. For Reader:</p>

<pre>    my $string = 'MBs of data...';
    $stream = CreateStreamReader(StringRef =&gt; \$string);
    ... parse operations ...
</pre> <h3>Bit</h3>
<p>not seekable, is bit-stream</p>
<p>While every stream support bit-fields, when requesting 2 bits in non-bit-streams you get these two bits, but a whole byte is consumed from the stream. In bit stream, only two bits are consumed.</p>
<p>When you use BitStruct construct, it actually wraps the current stream with a bit stream. If the stream is already bit-stream, it continues as usual.</p>
<p>What does it all have to do with you? great question. Support you have a string containing a few bit structs, and each struct is aligned to a byte border. Then you can use the example under the BitStruct section.</p>
<p>However, if the bit structs are not aligned, but compressed one against the other, then you should use:</p>

<pre>    $s = BitStruct(&quot;foo&quot;,
        Padding(1),
        Flag(&quot;myflag&quot;),
        Padding(3),
    );
    $inner = &quot;\x42\0&quot;;
    $stream1 = CreateStreamReader(Bit =&gt; String =&gt; $inner);
    $data1 = $s-&gt;parse($stream1);
    # data1 is { myflag =&gt; 1 }
    $data2 = $s-&gt;parse($stream1);
    # data2 is { myflag =&gt; 1 }
    $data3 = $s-&gt;parse($stream1);
    # data3 is { myflag =&gt; 0 }
</pre>
<p>Note that the Padding constructs detects that it work on bit stream, and pad in bits instead of bytes.</p>
<p>On Flush the bit stream write the reminding bits (up to a byte border) as 0, write the last byte to the contained stream, and call Flush on the said contained stream. so, if we use the $s from the previous code section:</p>

<pre>    $stream1 = CreateStreamWriter(Bit =&gt; String =&gt; undef);
    $s-&gt;build({ myflag =&gt; 1 }, $stream1);
    $s-&gt;build({ myflag =&gt; 1 }, $stream1);
    $s-&gt;build({ myflag =&gt; 0 }, $stream1);
    my $result = $stream1-&gt;Flush();
    # $result eq &quot;\x40\x40\0&quot;
</pre>
<p>In this case each build operation did Flush on the bit stream, closing the last (and only) byte. so we get three bytes, each contain one record. But if we want that our constructs will be compressed each against the other, then we need to protect the bit stream from the Flush command:</p>

<pre>    $stream1 = CreateStreamWriter(Wrap =&gt; Bit =&gt; String =&gt; undef);
    $s-&gt;build($data1, $stream1);
    $s-&gt;build($data1, $stream1);
    $s-&gt;build($data2, $stream1);
    my $result = $stream1-&gt;Flush()-&gt;Flush();
    # $result eq &quot;\x42\0&quot;;
</pre>
<p>Ohh. Two Flushs. one for the Wrap, one for the Bit and the String. However, as you can see, the structs are packed together. The Wrap stream protects the Bit stream from the Flush command in the end of every build.</p> <h3>StringBuffer</h3>
<p>is seekable, not bit-stream</p>
<p>Suppose that you have some non-seekable stream. like socket. and suppose that your struct do use construct that need seekable stream. What can you do?</p>
<p>Enter StringBuffer. It reads from the warped stream exactly the number of bytes that the struct needs, giving the struct the option to seek inside the read section. and if the struct seeks ahead - it will just read enough bytes to seek to this place.</p>
<p>In writer stream, the StringBuffer will pospone writing the data to the actual stream, until the Flush command.</p>
<p>This warper stream is usefull only when the struct seek inside it's borders, and not sporadically reads data from 30 bytes ahead / back.</p>

<pre>    # suppose we have unseekable reader stream names $s_stream
    # (for example, TCP connection)
    $stream1 = CreateStreamReader(StringBuffer =&gt; $s_stream);
    # $s is some struct that uses seek. (using Peek, for example)
    $data = $s-&gt;parse($stream1);
    # the data were read, you can either drop $stream1 or continue use
    # it for future parses.
    
    # now suppose we have a unseekable writer strea name $w_stream
    $stream1 = CreateStreamWriter(StringBuffer =&gt; $w_stream);
    # $s is some struct that uses seek. (using Peek, for example)
    $s-&gt;build($data1, $stream1);
    # data is written into $stream1, flushed to $w_stream, and sent.
</pre>
<p>Note that in StringBuffer, the Flush operation writes the data to the underlining stream, and then Flushes that stream.</p> <h3>Wrap</h3>
<p>A simple wraping stream, whose only function is to protect the contained stream from Flush commands. Usable only for writer streams, and can be used to:</p>
<p>1. Protect a Bit stream, so it will compress multiple structs without byte alignment (see the Bit stream documentation for example)</p>
<p>2. Protect a StringBuffer, so it will aggregate some structs before you will Flush them all as one to the socket/file/whatever.</p> <h3>File</h3>
<p>is seekable, not bit-stream</p>
<p>Reads from / Writes to a file. it is your responsebility to open the file and binmode it.</p>

<pre>    open my $fh, &quot;&lt;&quot;, &quot;bin_data.xdf&quot; or die &quot;oh sh...&quot;;
    binmode $fh;
    $stream1 = CreateStreamReader(File =&gt; $fh);
</pre> <h2>Format Library</h2>
<p>The Data::ParseBinary arrive with ever-expanding set of pre-defined parsers for popular formats. Each of these parsers is in it's own module. And if you have a file-format, then this is how it's done:</p>

<pre>    use Data::ParseBinary::Graphics::BMP qw{$bmp_parser};
    open my $fh2, &quot;&lt;&quot;, $filename or die &quot;can not open $filename&quot;;
    binmode $fh2;
    $data = $bmp_parser-&gt;parse(CreateStreamReader(File =&gt; $fh2));
</pre>
<p>And $data will contain the parsed file. In the same way, it is possible to build a BMP file.</p>
<p>Please look for the documentation inside each module, as it highlights various issues with the various libraries.</p> <h2>Debugging</h2> <h3>Output on failure</h3>
<p>The first line of defence is the output on error. Where did it happend? in which construct? In which byte of the input?</p>
<p>On error, you get the following &quot;die&quot; messege:</p>

<pre>    Got Exception not enought bytes in stream
    
    Streams location:
    1: Stream BitReader in byte #Bit 5
    2: Stream StringReader in byte #2
    Constructs Stack:
    1: BitField f
    2: Struct bar
    3: BitStruct foo
</pre>
<p>It tells me that I was inside &quot;f&quot; under &quot;bar&quot; under &quot;foo&quot;, that it's the second byte in stream, and because I was inside a BitStuct I get another line for the stream, pointing me to the exact bit.</p> <h3>$print_debug_info</h3>
<p>What we miss in the &quot;die&quot; messege above, is knowing how did I got there. If it's inside Array, how many times it happen, and what decissions taken along the way. But fear not. just set $print_debug_info:</p>

<pre>    $Data::ParseBinary::print_debug_info = 1;
</pre>
<p>This will trigger a print every time the parsing process enter or exit a construct. So if a parsing dies, you can follow where it did.</p> <h2>TODO</h2>
<p>The following elements were not implemented:</p>

<pre>    OnDemand
    Reconfig and a macro Rename
    AlignedStruct
    Probe
    Embed
    Tunnel (TunnelAdapter is already implemented)
</pre>
<p>Add documentation to: ExtractingAdapter</p>
<p>Move the insertion of the parsed value to the context from the Struct/Sequence constructs to each indevidual construct?</p>
<p>Streams: SocketStream</p>
<p>FileStreamWriter::Flush : improve.</p>
<p>Ability to give the CreateStreamReader/CreateStreamWriter function an ability to reconginze socket / filehandle / pointer to string.</p>
<p>Union need to be extended to bit-structs?</p>
<p>use some nice exception system</p>
<p>Fix the Graphics-EMF library : Find out if the EMF file should work or not. it fails on the statment: Const(ULInt32(&quot;signature&quot;), 0x464D4520) And complain that it gets &quot;0&quot;.</p>
<p>Make BitField a meta construct?</p> <h2>Thread Safety</h2>
<p>This is a pure perl module. there should be not problems.</p> <h2>BUGS</h2>
<p>Currently L/BFloat64 does not work if you don't have 64 bit numbers support compiled in your Perl</p> <h2>SEE ALSO</h2>
<p>Original PyConstructs homepage: http://construct.wikispaces.com/</p> <h2>AUTHOR</h2>
<p>Fomberg Shmuel, &lt;owner@semuel.co.il&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008 by Shmuel Fomberg.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
