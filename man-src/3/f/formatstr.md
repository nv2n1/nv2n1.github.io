---

title: "formatstr(3)"
name: "formatstr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-formatstr/"
description: "formatstr – String Formatter object"
---

<p>formatstr – String Formatter object</p> <h2>DESCRIPTION</h2>
<p>Object used to format base objects into strings. It extends the functionality of the string Formatter object to include new modifiers for different objects. Some of these new modifiers include conversion of strings into a sequence of hex characters, conversion of strings to their corresponding CRC32 or CRC16 representation.</p> <h2>CLASSES</h2> <h3>class FormatStr(string.Formatter)</h3>
<pre>String Formatter object
FormatStr() -&gt; New string formatter object
Usage:
    from formatstr import FormatStr
    x = FormatStr()
    out = x.format(fmt_spec, *args, **kwargs)
    out = x.vformat(fmt_spec, args, kwargs)
    Arguments should be surrounded by curly braces {}, anything that is
    not contained in curly braces is considered literal text which is
    copied unchanged to the output.
    Positional arguments to be used in the format spec are specified
    by their index: {0}, {1}, etc.
    Named arguments to be used in the format spec are specified by
    their name: {name1}, {name2}, etc.
    Modifiers are specified after the positional index or name preceded
    by a &quot;:&quot;, &quot;{0:#x}&quot; -- display first positional argument in hex
Examples:
    # Format string using positional arguments
    out = x.format(&quot;{0} -&gt; {1}&quot;, a, b)
    # Format string using named arguments
    out = x.format(&quot;{key}: {value}&quot;, key=&quot;id&quot;, value=32)
    # Format string using both positional and named arguments
    out = x.format(&quot;{key}: {value}, {0}, {1}&quot;, a, b, key=&quot;id&quot;, value=32)
    # Use vformat() method instead when positional arguments are given
    # as a list and named arguments are given as a dictionary
    # The following examples show the same as above
    pos_args = [a, b]
    named_args = {&quot;key&quot;:&quot;id&quot;, &quot;value&quot;:32}
    out = x.vformat(&quot;{0} -&gt; {1}&quot;, pos_args)
    out = x.vformat(&quot;{key}: {value}&quot;, named_args)
    out = x.vformat(&quot;{key}: {value}, {0}, {1}&quot;, pos_args, named_args)
    # Display string in hex
    out = x.format(&quot;{0:x}&quot;, &quot;hello&quot;)  # out = &quot;68656c6c6f&quot;
    # Display string in hex with leading 0x
    out = x.format(&quot;{0:#x}&quot;, &quot;hello&quot;) # out = &quot;0x68656c6c6f&quot;
    # Display string in crc32
    out = x.format(&quot;{0:crc32}&quot;, &quot;hello&quot;) # out = &quot;0x3610a686&quot;
    # Display string in crc16
    out = x.format(&quot;{0:crc16}&quot;, &quot;hello&quot;) # out = &quot;0x9c62&quot;
    # Display length of item
    out = x.format(&quot;{0:len}&quot;, &quot;hello&quot;) # out = 5
    # Substring using &quot;@&quot; format modifier
    # Format {0:@sindex[,eindex]} is like value[sindex:eindex]
    #   {0:@3} is like value[3:]
    #   {0:@3,5} is like value[3:5]
    #   {0:.5} is like value[:5]
    out = x.format(&quot;{0:@3}&quot;, &quot;hello&quot;) # out = &quot;lo&quot;
    out = x.format(&quot;{0:.2}&quot;, &quot;hello&quot;) # out = &quot;he&quot;
    # Conditionally display the first format if argument is not None,
    # else the second format is displayed
    # Format: {0:?format1:format2}
    out = x.format(&quot;{0:?tuple({0}, {1})}&quot;, 1, 2)    # out = &quot;tuple(1, 2)&quot;
    out = x.format(&quot;{0:?tuple({0}, {1})}&quot;, None, 2) # out = &quot;&quot;
    # Using 'else' format (including the escaping of else character):
    out = x.format(r&quot;{0:?sid{0}:NONE}&quot;, 5)    # out = &quot;sid:5&quot;
    out = x.format(r&quot;{0:?sid{0}:NONE}&quot;, None) # out = &quot;NONE&quot;
    # Nested formatting for strings, where processing is done in
    # reversed order -- process the last format first
    # Format: {0:fmtN:...:fmt2:fmt1}
    #   Display substring of 4 bytes as hex (substring then hex)
    out = x.format(&quot;{0:#x:.4}&quot;, &quot;hello&quot;) # out = &quot;0x68656c6c&quot;
    #   Display first 4 bytes of string in hex (hex then substring)
    out = x.format(&quot;{0:.4:#x}&quot;, &quot;hello&quot;) # out = &quot;0x68&quot;
    # Integer extension to display umax name instead of the value
    # Format: {0:max32|umax32|max64|umax64}
    # Output: if value matches the largest number in format given,
    #         the max name is displayed, else the value is displayed
    out = x.format(&quot;{0:max32}&quot;, 0x7fffffff) # out = &quot;max32&quot;
    out = x.format(&quot;{0:max32}&quot;, 35)         # out = &quot;35&quot;
    # Number extension to display the value as an ordinal number
    # Format: {0:ord[:s]}
    # Output: display value as an ordinal number,
    #         use the &quot;:s&quot; option to display the short name
    out = x.format(&quot;{0:ord}&quot;, 3)    # out = &quot;third&quot;
    out = x.format(&quot;{0:ord:s}&quot;, 3)  # out = &quot;3rd&quot;
    # Number extension to display the value with units
    # Format: {0:units[.precision]}
    # Output: display value as a string with units, by default
    #         precision=2 and all trailing zeros are removed.
    #         To force the precision use a negative number.
    out = x.format(&quot;{0:units}&quot;, 1024)    # out = &quot;1KB&quot;
    out = x.format(&quot;{0:units.4}&quot;, 2000)  # out = &quot;1.9531KB&quot;
    out = x.format(&quot;{0:units.-2}&quot;, 1024) # out = &quot;1.00KB&quot;
    # Date extension for int, long or float
    # Format: {0:date[:datefmt]}
    #         The spec given by datefmt is converted using strftime()
    #         The conversion spec &quot;%q&quot; is used to display microseconds
    # Output: display value as a date
    stime = 1416846041.521868
    out = x.format(&quot;{0:date}&quot;, stime) # out = &quot;Mon Nov 24 09:20:41 2014&quot;
    out = x.format(&quot;{0:date:%Y-%m-%d}&quot;, stime) # out = &quot;2014-11-24&quot;
    # List format specification
    # Format: {0[[:listfmt]:itemfmt]}
    #   If one format spec, it is applied to each item in the list
    #   If two format specs, the first is the item separator and
    #   the second is the spec applied to each item in the list
    alist = [1, 2, 3, 0xffffffff]
    out = x.format(&quot;{0:umax32}&quot;, alist)    # out = &quot;[1, 2, 3, umax32]&quot;
    out = x.format(&quot;{0:--:umax32}&quot;, alist) # out = &quot;1--2--3--umax32&quot;
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>format_field(self, value, format_spec)</b>
Override original method to include modifier extensions</pre>
<pre><b>get_value(self, key, args, kwargs)</b>
Override original method to return &quot;&quot; when the positional argument
or named argument does not exist:
  x.format(&quot;0:{0}, 1:{1}, arg1:{arg1}, arg2:{arg2}&quot;, a, arg1=11)
  the {1} will return &quot;&quot; since there is only one positional argument
  the {arg2} will return &quot;&quot; since arg2 is not a named argument</pre> <h2>FUNCTIONS</h2>
<pre><b>crc16(value)</b>
Convert string to its crc16 representation</pre>
<pre><b>crc32(value)</b>
Convert string to its crc32 representation</pre>
<pre><b>hexstr(value)</b>
Convert string to its hex representation</pre>
<pre><b>int_units(value)</b>
Convert string value with units to an integer
</pre> <dl> 
<dt><b>value:</b></dt> 
<dd> <pre>String to convert</pre> </dd>
</dl> <pre>Examples:
    out = int_units(&quot;1MB&quot;) # out = 1048576</pre> <pre><b>ordinal_number(value, short=0)</b>
Return the ordinal number for the given integer</pre>
<pre><b>plural(word, count=2)</b>
Return the plural of the word according to the given count</pre>
<pre><b>str_time(value)</b>
Convert the number of seconds to a string with a format of &quot;[h:]mm:ss&quot;
</pre> <dl> 
<dt><b>value:</b></dt> 
<dd> <pre>Time value to convert (in seconds)</pre> </dd>
</dl> <pre>Examples:
    out = str_time(123.0) # out = &quot;02:03&quot;
    out = str_time(12345) # out = &quot;3:25:45&quot;</pre> <pre><b>str_units(value, precision=2)</b>
Convert number to a string value with units
</pre> <dl> 
<dt><b>value:</b></dt> 
<dd> <pre>Number to convert</pre> </dd> 
<dt><b>precision:</b></dt> 
<dd> <pre>Return string value with the following floating point
precision. By default no trailing zeros are returned
but if the precision is given as a negative number
the precision is enforced [default: 2]</pre> </dd>
</dl> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
