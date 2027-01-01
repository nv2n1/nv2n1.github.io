---
title: "JSON::Parse(3)"
name: "json-parse"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-parse/"
description: "JSON::Parse – Parse JSON"
---

<p>JSON::Parse – Parse JSON</p> <h2>SYNOPSIS</h2>
<pre><code>    use JSON::Parse 'parse_json';
    my $json = '["golden", "fleece"]';
    my $perl = parse_json ($json);
    # Same effect as $perl = ['golden', 'fleece'];</code></pre><p>Convert JSON into Perl.</p><h2>VERSION</h2>
<p>This documents version 0.62 of JSON::Parse corresponding to git commit d04630086f6c92fea720cba4568faa0cbbdde5a6 &lt;https://github.com/benkasminbullock/JSON-Parse/commit/d04630086f6c92fea720cba4568faa0cbbdde5a6&gt; released on Sat Jul 16 08:23:13 2022 +0900.</p> <h2>DESCRIPTION</h2>
<p>A module for parsing JSON. (JSON means &quot;JavaScript Object Notation&quot; and it is specified in &quot;RFC 8259&quot;.)</p>
<p>JSON::Parse offers the function &quot;parse_json&quot;, which takes a string containing JSON, and returns an equivalent Perl structure. It also offers validation of JSON via &quot;valid_json&quot;, which returns true or false depending on whether the JSON is correct or not, and &quot;assert_valid_json&quot;, which produces a descriptive fatal error if the JSON is invalid. A function &quot;read_json&quot; reads JSON from a file, and there is a safer version of &quot;parse_json&quot; called &quot;parse_json_safe&quot; which doesn't throw exceptions.</p>
<p>For special cases of parsing, there are also methods &quot;new&quot; and &quot;parse&quot;, which create a JSON parsing object and run it on text. See &quot;METHODS&quot;.</p>
<p>JSON::Parse accepts only UTF-8 as input. See &quot;UTF-8 only&quot; and &quot;Handling of Unicode&quot;.</p> <h2>FUNCTIONS</h2> <h3>assert_valid_json</h3>
<pre>    use JSON::Parse 'assert_valid_json';
    eval {
        assert_valid_json ('[&quot;xyz&quot;:&quot;b&quot;]');
    };
    if ($@) {
        print &quot;Your JSON was invalid: $@\n&quot;;
    }
    # Prints &quot;Unexpected character ':' parsing array&quot;
</pre>
<p>produces output</p>

<pre>    Your JSON was invalid: JSON error at line 1, byte 7/11: Unexpected character ':' parsing array starting from byte 1: expecting whitespace: 'n', '\r', '\t', ' ' or comma: ',' or end of array: ']' at /usr/home/ben/projects/json-parse/examples/assert.pl line 6.
</pre>
<p>(This example is included as <i>assert.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/JSON-Parse-0.62/examples/assert.pl&gt; in the distribution.)</p>
<p>This is the underlying function for &quot;valid_json&quot;. It runs at the same speed, but it throws an error if the JSON is wrong, rather than returning 1 or 0. See &quot;DIAGNOSTICS&quot; for the error format, which is identical to &quot;parse_json&quot;.</p>
<p>This cannot detect key collisions in the JSON since it does not store values. See &quot;Key collisions&quot; for more on this module's handling of non-unique names in the JSON.</p>
<p>The method equivalent to this is &quot;check&quot;.</p>
<p>The behaviour of disallowing empty inputs was changed in version 0.49.</p> <h3>parse_json</h3>
<pre>    use JSON::Parse 'parse_json';
    my $perl = parse_json ('{&quot;x&quot;:1, &quot;y&quot;:2}');
</pre>
<p>This function converts JSON into a Perl structure, either an array reference, a hash reference, or a scalar.</p>
<p>If the first argument does not contain a complete valid JSON text, is the undefined value, an empty string, or a string containing only whitespace &quot;parse_json&quot; throws a fatal error (&quot;dies&quot;).</p>
<p>If the argument contains valid JSON, the return value is either a hash reference, an array reference, or a scalar. If the input JSON text is a serialized object, a hash reference is returned:</p>

<pre>    use JSON::Parse ':all';
    my $perl = parse_json ('{&quot;a&quot;:1, &quot;b&quot;:2}');
    print ref $perl, &quot;\n&quot;;
</pre>
<p>produces output</p>

<pre>    HASH
</pre>
<p>(This example is included as <i>hash.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/JSON-Parse-0.62/examples/hash.pl&gt; in the distribution.)</p>
<p>If the input JSON text is a serialized array, an array reference is returned:</p>

<pre>    use JSON::Parse ':all';
    my $perl = parse_json ('[&quot;a&quot;, &quot;b&quot;, &quot;c&quot;]');
    print ref $perl, &quot;\n&quot;;
</pre>
<p>produces output</p>

<pre>    ARRAY
</pre>
<p>(This example is included as <i>array.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/JSON-Parse-0.62/examples/array.pl&gt; in the distribution.)</p>
<p>Otherwise a Perl scalar is returned.</p>
<p>The behaviour of allowing a scalar was added in version 0.32 of this module. This brings it into line with the new specification for JSON. The behaviour of disallowing empty inputs was changed in version 0.49.</p>
<p>The function &quot;parse_json_safe&quot; offers a version of this function with various safety features enabled. The method &quot;parse&quot; is equivalent to this.</p> <h3>parse_json_safe</h3>
<p>This is almost the same thing as &quot;parse_json&quot;, but has the following differences:</p>
<dl> 
<dt>Does not throw exceptions</dt> 
<dd>If the JSON is invalid, a warning is printed and the undefined value is returned, as if calling &quot;parse_json&quot; like this:  <pre>    eval {
        $out = parse_json ($json);
    };
    if ($@) {
        carp $@;
        $out = undef;
    }
    </pre> </dd> 
<dt>Detects key collisions</dt> 
<dd>This switches on &quot;detect_collisions&quot;, so that if the JSON contains non-unique names, a warning is printed and the undefined value is returned. See &quot;Key collisions&quot; for an explanation of what a key collision is.</dd> 
<dt>Booleans are not read-only</dt> 
<dd>This switches on &quot;copy_literals&quot; so that JSON true, false and null values are copied. These values can be modified, but they will not be converted back into &quot;true&quot; and &quot;false&quot; by JSON::Create.</dd> 
<dt>Errors are reported by carp</dt> 
<dd>Parsing errors are reported by &quot;carp&quot; in Carp, so the error line number refers to the caller's line.</dd>
</dl>
<p>As the name implies, this is meant to be a &quot;safety-first&quot; version of &quot;parse_json&quot;.</p>
<p>🎲 This function was added in version 0.38.</p> <h3>read_json</h3>
<pre>    use JSON::Parse 'read_json';
    my $p = read_json ('filename');
</pre>
<p>This is exactly the same as &quot;parse_json&quot; except that it reads the JSON from the specified file rather than a scalar. The file must be in the UTF-8 encoding, and is opened as a character file using :encoding(utf8) (see PerlIO::encoding and perluniintro). The output is marked as character strings.</p>
<p>The method equivalent is &quot;read&quot;.</p>
<p>This is a convenience function written in Perl. You may prefer to read the file yourself using another module if you need faster performance.</p>
<p>This was renamed from &quot;json_file_to_perl&quot; in version 0.59. The old name will also continue to work indefinitely.</p> <h3>valid_json</h3>
<pre>    use JSON::Parse 'valid_json';
    if (valid_json ($json)) {
        # do something
    }
</pre>
<p>&quot;valid_json&quot; returns <i>1</i> if its argument is valid JSON and <i>0</i> if not. It runs several times faster than &quot;parse_json&quot;. This gain in speed is obtained because it discards the input data after reading it, rather than storing it into Perl variables.</p>
<p>This does not supply the actual errors which caused invalidity. Use &quot;assert_valid_json&quot; to get error messages when the JSON is invalid.</p>
<p>This cannot detect duplicate keys in JSON objects because it does not store values. See &quot;Key collisions&quot; for more on this module's handling of non-unique names in the JSON.</p> <h2>METHODS</h2>
<p>If you need to parse JSON and you are not satisfied with the parsing options offered by &quot;parse_json&quot; and &quot;parse_json_safe&quot;, you can create a JSON parsing object with &quot;new&quot; and set various options on the object, then use it with &quot;parse&quot; or &quot;read&quot;.</p>
<p>There are options to copy JSON literals (&quot;true&quot;, &quot;false&quot;, &quot;null&quot;) with &quot;copy_literals&quot;, switch off fatal errors with &quot;warn_only&quot;, detect duplicate keys in objects with &quot;detect_collisions&quot;, set the maximum depth of nested objects and arrays with &quot;set_max_depth&quot;, produce machine-readable parsing errors with &quot;diagnostics_hash&quot;, and set the JSON literals to user defined values with the methods described under &quot;Methods for manipulating literals&quot;.</p>
<p>These methods only affect the object created with &quot;new&quot;; they do not globally affect the behaviour of &quot;parse_json&quot; or &quot;parse_json_safe&quot;.</p> <h3>check</h3>
<pre>    eval {
        $jp-&gt;check ($json);
    };
</pre>
<p>This does the same thing as &quot;assert_valid_json&quot;, except its behaviour can be modified using the &quot;diagnostics_hash&quot; method.</p>
<p>🎲 This method was added in version 0.48. This is for the benefit of JSON::Repair.</p> <h3>copy_literals</h3>
<pre>    $jp-&gt;copy_literals (1);
</pre>
<p>With a true value, copy JSON literal values (&quot;null&quot;, &quot;true&quot;, and &quot;false&quot;) into new Perl scalar values, and don't put read-only values into the output.</p>
<p>With a false value, use read-only scalars:</p>

<pre>    $jp-&gt;copy_literals (0);
</pre>
<p>The &quot;copy_literals (1)&quot; behaviour is the behaviour of &quot;parse_json_safe&quot;. The &quot;copy_literals (0)&quot; behaviour is the behaviour of &quot;parse_json&quot;.</p>
<p>If the user also sets user-defined literals with &quot;set_true&quot;, &quot;set_false&quot; and &quot;set_null&quot;, that takes precedence over this.</p>
<p>🎲 This method was added in version 0.38.</p> <h3>detect_collisions</h3>
<pre>    $jp-&gt;detect_collisions (1);
</pre>
<p>This switches on a check for hash key collisions (non-unique names in JSON objects). If a collision is found, an error message &quot;Name is not unique&quot; is printed, which also gives the non-unique name and the byte position where the start of the colliding string was found:</p>

<pre>    use JSON::Parse;
    my $jp = JSON::Parse-&gt;new ();
    $jp-&gt;detect_collisions (1);
    eval {
        $jp-&gt;parse ('{&quot;animals&quot;:{&quot;cat&quot;:&quot;moggy&quot;,&quot;cat&quot;:&quot;feline&quot;,&quot;cat&quot;:&quot;neko&quot;}}');
    };
    print &quot;$@\n&quot; if $@;
</pre>
<p>produces output</p>

<pre>    JSON error at line 1, byte 28/55: Name is not unique: &quot;cat&quot; parsing object starting from byte 12 at /usr/home/ben/projects/json-parse/examples/../blib/lib/JSON/Parse.pm line 131.
</pre>
<p>(This example is included as <i>collide.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/JSON-Parse-0.62/examples/collide.pl&gt; in the distribution.)</p>
<p>The &quot;detect_collisions (1)&quot; behaviour is the behaviour of &quot;parse_json_safe&quot;. The &quot;detect_collisions (0)&quot; behaviour is the behaviour of &quot;parse_json&quot;.</p>
<p>🎲 This method was added in version 0.38.</p> <h3>diagnostics_hash</h3>
<pre>    $jp-&gt;diagnostics_hash (1);
</pre>
<p>This changes diagnostics produced by errors from a simple string into a hash reference containing various fields. This is incompatible with &quot;warn_only&quot;.</p>
<p>This replaces the previous experimental global variable $json_diagnostics, which was removed from the module. The hash keys and values are identical to those provided in the object returned by $json_diagnostics, with the addition of a key &quot;error as string&quot; which returns the usual error.</p>
<p>This requires Perl version 5.14 or later.</p>
<p>An example of the use of this method to &quot;repair&quot; broken JSON is in the module &quot;JSON::Repair&quot;.</p>
<p>🎲 This method was added in version 0.46.</p> <h3>get_max_depth</h3>
<pre>   my $max_depth = $jp-&gt;get_max_depth ();
</pre>
<p>This returns the maximum nesting depth of objects or arrays in the input JSON. The default value is 10,000.</p>
<p>🎲 This method was added in version 0.58.</p> <h3>new</h3>
<pre>    my $jp = JSON::Parse-&gt;new ();
</pre>
<p>Create a new JSON::Parse object.</p>
<p>🎲 This method was added in version 0.38.</p> <h3>parse</h3>
<pre>    my $out = $jp-&gt;parse ($json);
</pre>
<p>This does the same thing as &quot;parse_json&quot;, except its behaviour can be modified using object methods.</p>
<p>🎲 This method was added in version 0.38.</p>
<p>This was renamed from &quot;run&quot; in version 0.60.</p> <h3>read</h3>
<pre>    my $json = $jp-&gt;read ($file);
</pre>
<p>Read a file, parse the contained JSON, and return the output. This method is equivalent to the function &quot;read_json&quot;.</p>
<p>🎲 This method was added in version 0.60.</p> <h3>set_max_depth</h3>
<pre>    $jp-&gt;set_max_depth (42);
</pre>
<p>Set the maximum nesting depth of objects or arrays in the input JSON. The default value is 10,000.</p>
<p>🎲 This method was added in version 0.58.</p> <h3>upgrade_utf8</h3>
<pre>    $jp-&gt;upgrade_utf8 (1);
</pre>
<p>Upgrade input from bytes to characters automatically.</p>
<p>This can be switched off again using any false value:</p>

<pre>    $jp-&gt;upgrade_utf8 (0);
</pre>
<p>🎲 This method was added in version 0.61.</p> <h3>warn_only</h3>
<pre>    $jp-&gt;warn_only (1);
</pre>
<p>Warn, don't die, on error. Failed parsing returns the undefined value, &quot;undef&quot;, and prints a warning.</p>
<p>This can be switched off again using any false value:</p>

<pre>    $jp-&gt;warn_only ('');
</pre>
<p>🎲 This method was added in version 0.41.</p> <h3>Methods for manipulating literals</h3>
<p>These methods alter what is written into the Perl structure when the parser sees a literal value, &quot;true&quot;, &quot;false&quot; or &quot;null&quot; in the input JSON.</p>
<p>This number of methods is needed because of the possibility that a user wants to set the output for &quot;false&quot; to be &quot;undef&quot;:</p>

<pre>    $jp-&gt;set_false (undef);
</pre>
<p>Thus, we cannot use a single function &quot;$jp-&gt;false (undef)&quot; to cover both setting and deleting of values.</p>
<p>🎲 This facility was added in version 0.38.</p>
<p><i>set_true</i></p>

<pre>    $jp-&gt;set_true (&quot;Yes, that is so true&quot;);
</pre>
<p>Supply a scalar to be used in place of the JSON &quot;true&quot; literal.</p>
<p>This example puts the string &quot;Yes, that is so true&quot; into the hash or array when we hit a &quot;true&quot; literal, rather than the default read-only scalar:</p>

<pre>    use JSON::Parse;
    my $json = '{&quot;yes&quot;:true,&quot;no&quot;:false}';
    my $jp = JSON::Parse-&gt;new ();
    $jp-&gt;set_true ('Yes, that is so true');
    my $out = $jp-&gt;parse ($json);
    print $out-&gt;{yes}, &quot;\n&quot;;
</pre>
<p>prints</p>

<pre>    Yes, that is so true
</pre>
<p>To override the previous value, call it again with a new value. To delete the value and revert to the default behaviour, use &quot;delete_true&quot;.</p>
<p>If you give this a value which is not &quot;true&quot;, as in Perl will evaluate it as a false in an if statement, it prints a warning &quot;User-defined value for JSON true evaluates as false&quot;. You can switch this warning off with &quot;no_warn_literals&quot;.</p>
<p>🎲 This method was added in version 0.38.</p>
<p><i>delete_true</i></p>

<pre>    $jp-&gt;delete_true ();
</pre>
<p>Delete the user-defined true value. See &quot;set_true&quot;.</p>
<p>This method is &quot;safe&quot; in that it has absolutely no effect if no user-defined value is in place. It does not return a value.</p>
<p>🎲 This method was added in version 0.38.</p>
<p><i>set_false</i></p>

<pre>    $jp-&gt;set_false (JSON::PP::Boolean::false);
</pre>
<p>Supply a scalar to be used in place of the JSON &quot;false&quot; literal.</p>
<p>In the above example, when we hit a &quot;false&quot; literal, we put &quot;JSON::PP::Boolean::false&quot; in the output, similar to JSON::PP and other CPAN modules like Mojo::JSON or JSON::XS.</p>
<p>To override the previous value, call it again with a new value. To delete the value and revert to the default behaviour, use &quot;delete_false&quot;.</p>
<p>If you give this a value which is not &quot;false&quot;, as in Perl will evaluate it as a false in an if statement, it prints a warning &quot;User-defined value for JSON false evaluates as true&quot;. You can switch this warning off with &quot;no_warn_literals&quot;.</p>
<p>🎲 This method was added in version 0.38.</p>
<p><i>delete_false</i></p>

<pre>    $jp-&gt;delete_false ();
</pre>
<p>Delete the user-defined false value. See &quot;set_false&quot;.</p>
<p>This method is &quot;safe&quot; in that it has absolutely no effect if no user-defined value is in place. It does not return a value.</p>
<p>🎲 This method was added in version 0.38.</p>
<p><i>set_null</i></p>

<pre>    $jp-&gt;set_null (0);
</pre>
<p>Supply a scalar to be used in place of the JSON &quot;null&quot; literal.</p>
<p>To override the previous value, call it again with a new value. To delete the value and revert to the default behaviour, use &quot;delete_null&quot;.</p>
<p>🎲 This method was added in version 0.38.</p>
<p><i>delete_null</i></p>

<pre>    $jp-&gt;delete_null ();
</pre>
<p>Delete the user-defined null value. See &quot;set_null&quot;.</p>
<p>This method is &quot;safe&quot; in that it has absolutely no effect if no user-defined value is in place. It does not return a value.</p>
<p>🎲 This method was added in version 0.38.</p>
<p><i>no_warn_literals</i></p>

<pre>    $jp-&gt;no_warn_literals (1);
</pre>
<p>Use a true value to switch off warnings about setting boolean values to contradictory things. For example if you want to set the JSON &quot;false&quot; literal to turn into the string &quot;false&quot;,</p>

<pre>    $jp-&gt;no_warn_literals (1);
    $jp-&gt;set_false (&quot;false&quot;);
</pre>
<p>See also &quot;Contradictory values for &quot;true&quot; and &quot;false&quot;&quot;.</p>
<p>This also switches off the warning &quot;User-defined value overrules copy_literals&quot;.</p>
<p>🎲 This method was added in version 0.38.</p> <h2>OLD INTERFACE</h2>
<p>The following alternative function names are accepted. These are the names used for the functions in old versions of this module. These names are not deprecated and will never be removed from the module.</p>
<p>The names ending in &quot;_to_perl&quot; seem quite silly in retrospect since surely it is obvious that one is programming in Perl.</p> <h3>json_to_perl</h3>
<p>This is exactly the same function as &quot;parse_json&quot;.</p> <h3>json_file_to_perl</h3>
<p>This is exactly the same function as &quot;read_json&quot;. The function was renamed in version 0.59, after the same function in &quot;File::JSON::Slurper&quot;.</p> <h3>run</h3>
<p>This is the old name for &quot;parse&quot;.</p> <h3>validate_json</h3>
<p>This is exactly the same function as &quot;assert_valid_json&quot;.</p> <h2>Mapping from JSON to Perl</h2>
<p>JSON elements are mapped to Perl as follows:</p> <h3>JSON numbers</h3>
<p>JSON numbers become Perl numbers, either integers or double-precision floating point numbers, or possibly strings containing the number if parsing of a number by the usual methods fails somehow.</p>
<p>JSON does not allow leading zeros, like <i>0123</i>, or leading plus signs, like <i>+100</i>, in numbers, so these cause an &quot;Unexpected character&quot; error. JSON also does not allow numbers of the form <i>1.</i>, but it does allow things like <i>0e0</i> or <i>1E999999</i>. As far as possible these are accepted by JSON::Parse.</p> <h3>JSON strings</h3>
<p>JSON strings become Perl strings. The JSON escape characters such as &quot;\t&quot; for the tab character (see section 2.5 of &quot;RFC 8259&quot;) are mapped to the equivalent ASCII character.</p>
<p><i>Handling of Unicode</i></p>
<p>Inputs must be in the UTF-8 format. See &quot;UTF-8 only&quot;.</p>
<p>In addition, JSON::Parse rejects UTF-8 which encodes non-characters such as &quot;U+FFFF&quot; and ill-formed characters such as incomplete halves of surrogate pairs.</p>
<p>Unicode encoding points in the input of the form &quot;\u3000&quot; are converted into the equivalent UTF-8 bytes.</p>
<p>Surrogate pairs in the form &quot;\uD834\uDD1E&quot; are also handled. If the second half of the surrogate pair is missing, an &quot;Unexpected character&quot; or &quot;Unexpected end of input&quot; error is thrown. If the second half of the surrogate pair is present but contains an impossible value, a &quot;Not surrogate pair&quot; error is thrown.</p>
<p>If the input to &quot;parse_json&quot; is marked as Unicode characters, the output strings will be marked as Unicode characters. If the input is not marked as Unicode characters, the output strings will not be marked as Unicode characters. Thus,</p>

<pre>    use JSON::Parse ':all';
    # The scalar $sasori looks like Unicode to Perl
    use utf8;
    my $sasori = '[&quot;蠍&quot;]';
    my $p = parse_json ($sasori);
    print utf8::is_utf8 ($p-&gt;[0]);
    # Prints 1.
</pre>
<p>but</p>

<pre>    use JSON::Parse ':all';
    # The scalar $ebi does not look like Unicode to Perl
    no utf8;
    my $ebi = '[&quot;海老&quot;]';
    my $p = parse_json ($ebi);
    print utf8::is_utf8 ($p-&gt;[0]);
    # Prints nothing.
</pre>
<p>Escapes of the form \uXXXX (see page three of &quot;RFC 8259&quot;) are mapped to ASCII if XXXX is less than 0x80, or to UTF-8 if XXXX is greater than or equal to 0x80.</p>
<p>Strings containing \uXXXX escapes greater than 0x80 are also upgraded to character strings, regardless of whether the input is a character string or a byte string, thus regardless of whether Perl thinks the input string is Unicode, escapes like \u87f9 are converted into the equivalent UTF-8 bytes and the particular string in which they occur is marked as a character string:</p>

<pre>    use JSON::Parse ':all';
    no utf8;
    # 蟹
    my $kani = '[&quot;\u87f9&quot;]';
    my $p = parse_json ($kani);
    print &quot;It's marked as a character string&quot; if utf8::is_utf8 ($p-&gt;[0]);
    # Prints &quot;It's marked as a character string&quot; because it's upgraded
    # regardless of the input string's flags.
</pre>
<p>This is modelled on the behaviour of Perl's &quot;chr&quot;:</p>

<pre>    no utf8;
    my $kani = '87f9';
    print &quot;hex is character string\n&quot; if utf8::is_utf8 ($kani);
    # prints nothing
    $kani = chr (hex ($kani));
    print &quot;chr makes it a character string\n&quot; if utf8::is_utf8 ($kani);
    # prints &quot;chr makes it a character string&quot;
</pre>
<p>However, JSON::Parse also upgrades the remaining part of the string into a character string, even when it's not marked as a character string. For example,</p>

<pre>    use JSON::Parse ':all';
    use Unicode::UTF8 'decode_utf8';
    no utf8;
    my $highbytes = &quot;か&quot;;
    my $not_utf8 = &quot;$highbytes\\u3042&quot;;
    my $test = &quot;{\&quot;a\&quot;:\&quot;$not_utf8\&quot;}&quot;;
    my $out = parse_json ($test);
    # JSON::Parse does something unusual here in promoting the first part
    # of the string into UTF-8.
    print &quot;JSON::Parse gives this: &quot;, $out-&gt;{a}, &quot;\n&quot;;
    # Perl cannot assume that $highbytes is in UTF-8, so it has to just
    # turn the initial characters into garbage.
    my $add_chr = $highbytes . chr (0x3042);
    print &quot;Perl's output is like this: &quot;, $add_chr, &quot;\n&quot;;
    # In fact JSON::Parse's behaviour is equivalent to this:
    my $equiv = decode_utf8 ($highbytes) . chr (0x3042);
    print &quot;JSON::Parse did something like this: &quot;, $equiv, &quot;\n&quot;;
    # With character strings switched on, Perl and JSON::Parse do the same
    # thing.
    use utf8;
    my $is_utf8 = &quot;か&quot;;
    my $test2 = &quot;{\&quot;a\&quot;:\&quot;$is_utf8\\u3042\&quot;}&quot;;
    my $out2 = parse_json ($test2);
    print &quot;JSON::Parse: &quot;, $out2-&gt;{a}, &quot;\n&quot;;
    my $add_chr2 = $is_utf8 . chr (0x3042);
    print &quot;Native Perl: &quot;, $add_chr2, &quot;\n&quot;;
</pre>
<p>produces output</p>

<pre>    JSON::Parse gives this: かあ
    Perl's output is like this: ã��あ
    JSON::Parse did something like this: かあ
    JSON::Parse: かあ
    Native Perl: かあ
</pre>
<p>(This example is included as <i>unicode-details.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/JSON-Parse-0.62/examples/unicode-details.pl&gt; in the distribution.)</p>
<p>Although in general the above would be an unsafe practice, JSON::Parse can do things this way because JSON is a text-only, Unicode-only format. To ensure that invalid inputs are never upgraded, JSON::Parse checks each input byte to make sure that it forms UTF-8. See also &quot;UTF-8 only&quot;. Doing things this way, rather than the way that Perl does it, was one of the original motivations for writing this module.</p> <h3>JSON arrays</h3>
<p>JSON arrays become Perl array references. The elements of the Perl array are in the same order as they appear in the JSON.</p>
<p>Thus</p>

<pre>    my $p = parse_json ('[&quot;monday&quot;, &quot;tuesday&quot;, &quot;wednesday&quot;]');
</pre>
<p>has the same result as a Perl declaration of the form</p>

<pre>    my $p = [ 'monday', 'tuesday', 'wednesday' ];
</pre> <h3>JSON objects</h3>
<p>JSON objects become Perl hashes. The members of the JSON object become key and value pairs in the Perl hash. The string part of each object member becomes the key of the Perl hash. The value part of each member is mapped to the value of the Perl hash.</p>
<p>Thus</p>

<pre>    my $j = &lt;&lt;EOF;
    {&quot;monday&quot;:[&quot;blue&quot;, &quot;black&quot;],
     &quot;tuesday&quot;:[&quot;grey&quot;, &quot;heart attack&quot;],
     &quot;friday&quot;:&quot;Gotta get down on Friday&quot;}
    EOF
    my $p = parse_json ($j);
</pre>
<p>has the same result as a Perl declaration of the form</p>

<pre>    my $p = {
        monday =&gt; ['blue', 'black'],
        tuesday =&gt; ['grey', 'heart attack'],
        friday =&gt; 'Gotta get down on Friday',
    };
</pre>
<p><i>Key collisions</i></p>
<p>A key collision is something like the following.</p>

<pre>    use JSON::Parse qw/parse_json parse_json_safe/;
    my $j = '{&quot;a&quot;:1, &quot;a&quot;:2}';
    my $p = parse_json ($j);
    print &quot;Ambiguous key 'a' is &quot;, $p-&gt;{a}, &quot;\n&quot;;
    my $q = parse_json_safe ($j);
</pre>
<p>produces output</p>

<pre>    JSON::Parse::parse_json_safe: Name is not unique: &quot;a&quot; parsing object starting from byte 1 at /usr/home/ben/projects/json-parse/examples/key-collision.pl line 8.
    Ambiguous key 'a' is 2
</pre>
<p>(This example is included as <i>key-collision.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/JSON-Parse-0.62/examples/key-collision.pl&gt; in the distribution.)</p>
<p>Here the key &quot;a&quot; could be either 1 or 2. As seen in the example, &quot;parse_json&quot; overwrites the first value with the second value. &quot;parse_json_safe&quot; halts and prints a warning. If you use &quot;new&quot; you can switch key collision on and off with the &quot;detect_collisions&quot; method.</p>
<p>The rationale for &quot;parse_json&quot; not to give warnings is that Perl doesn't give information about collisions when storing into hash values, and checking for collisions for every key will degrade performance for the sake of an unlikely occurrence. The JSON specification says &quot;The names within an object SHOULD be unique.&quot; (see &quot;RFC 8259&quot;, page 5), although it's not a requirement.</p>
<p>For performance, &quot;valid_json&quot; and &quot;assert_valid_json&quot; do not store hash keys, thus they cannot detect this variety of problem.</p> <h3>Literals</h3>
<p><i>false</i></p>
<p>&quot;parse_json&quot; maps the JSON false literal to a readonly scalar which evaluates to the empty string, or to zero in a numeric context. (This behaviour changed from version 0.36 to 0.37. In versions up to 0.36, the false literal was mapped to a readonly scalar which evaluated to 0 only.) &quot;parse_json_safe&quot; maps the JSON literal to a similar scalar without the readonly constraints. If you use a parser created with &quot;new&quot;, you can choose either of these behaviours with &quot;copy_literals&quot;, or you can tell JSON::Parse to put your own value in place of falses using the &quot;set_false&quot; method.</p>
<p><i>null</i></p>
<p>&quot;parse_json&quot; maps the JSON null literal to a readonly scalar $JSON::Parse::null which evaluates to &quot;undef&quot;. &quot;parse_json_safe&quot; maps the JSON literal to the undefined value. If you use a parser created with &quot;new&quot;, you can choose either of these behaviours with &quot;copy_literals&quot;, or you can tell JSON::Parse to put your own value in place of nulls using the &quot;set_null&quot; method.</p>
<p><i>true</i></p>
<p>&quot;parse_json&quot; maps the JSON true literal to a readonly scalar which evaluates to 1. &quot;parse_json_safe&quot; maps the JSON literal to the value 1. If you use a parser created with &quot;new&quot;, you can choose either of these behaviours with &quot;copy_literals&quot;, or you can tell JSON::Parse to put your own value in place of trues using the &quot;set_true&quot; method.</p>
<p><i>Round trips and compatibility</i></p>
<p>The Perl versions of literals produced by &quot;parse_json&quot; will be converted back to JSON literals if you use &quot;create_json&quot; in JSON::Create. However, JSON::Parse's literals are incompatible with the other CPAN JSON modules. For compatibility with other CPAN modules, create a JSON::Parse object with &quot;new&quot;, and set JSON::Parse's literals with &quot;set_true&quot;, &quot;set_false&quot;, and &quot;set_null&quot;.</p>
<p><i>A round trip with JSON::Tiny</i></p>
<p>This example demonstrates round-trip compatibility using JSON::Tiny, version 0.58:</p>

<pre>    use utf8;
    use JSON::Tiny '0.58', qw(decode_json encode_json);
    use JSON::Parse;
    use JSON::Create;
    my $cream = '{&quot;clapton&quot;:true,&quot;hendrix&quot;:false}';
    my $jp = JSON::Parse-&gt;new ();
    my $jc = JSON::Create-&gt;new (sort =&gt; 1);
    
    print &quot;First do a round-trip of our modules:\n\n&quot;;
    print $jc-&gt;create ($jp-&gt;parse ($cream)), &quot;\n\n&quot;;
    
    print &quot;Now do a round-trip of JSON::Tiny:\n\n&quot;;
    print encode_json (decode_json ($cream)), &quot;\n\n&quot;;
    
    print &quot;🥴 First, incompatible mode:\n\n&quot;;
    print 'tiny(parse): ', encode_json ($jp-&gt;parse ($cream)), &quot;\n&quot;;
    print 'create(tiny): ', $jc-&gt;create (decode_json ($cream)), &quot;\n\n&quot;;
    
    # Set our parser to produce these things as literals:
    $jp-&gt;set_true (JSON::Tiny::true);
    $jp-&gt;set_false (JSON::Tiny::false);
    
    print &quot;🔄 Compatibility with JSON::Parse:\n\n&quot;;
    print 'tiny(parse):', encode_json ($jp-&gt;parse ($cream)), &quot;\n\n&quot;;
    $jc-&gt;bool ('JSON::Tiny::_Bool');
    
    print &quot;🔄 Compatibility with JSON::Create:\n\n&quot;;
    print 'create(tiny):', $jc-&gt;create (decode_json ($cream)), &quot;\n\n&quot;;
    
    print &quot;🔄 JSON::Parse and JSON::Create are still compatible too:\n\n&quot;;
    print $jc-&gt;create ($jp-&gt;parse ($cream)), &quot;\n&quot;;
</pre>
<p>produces output</p>

<pre>    First do a round-trip of our modules:
    
    {&quot;clapton&quot;:true,&quot;hendrix&quot;:false}
    
    Now do a round-trip of JSON::Tiny:
    
    {&quot;clapton&quot;:true,&quot;hendrix&quot;:false}
    
    🥴 First, incompatible mode:
    
    tiny(parse): {&quot;clapton&quot;:1,&quot;hendrix&quot;:&quot;&quot;}
    create(tiny): {&quot;clapton&quot;:1,&quot;hendrix&quot;:0}
    
    🔄 Compatibility with JSON::Parse:
    
    tiny(parse):{&quot;clapton&quot;:true,&quot;hendrix&quot;:false}
    
    🔄 Compatibility with JSON::Create:
    
    create(tiny):{&quot;clapton&quot;:true,&quot;hendrix&quot;:false}
    
    🔄 JSON::Parse and JSON::Create are still compatible too:
    
    {&quot;clapton&quot;:true,&quot;hendrix&quot;:false}
</pre>
<p>(This example is included as <i>json-tiny-round-trip-demo.pl</i> &lt;https://fastapi.metacpan.org/source/BKB/JSON-Parse-0.62/examples/json-tiny-round-trip-demo.pl&gt; in the distribution.)</p>
<p>Most of the other CPAN modules use similar methods to JSON::Tiny, so the above example can easily be adapted. See also &quot;Interoperability&quot; in JSON::Create for various examples.</p>
<p><i>Modifying the values</i></p>
<p>&quot;parse_json&quot; maps all the literals to read-only values. Because of this, attempting to modifying the boolean values in the hash reference returned by &quot;parse_json&quot; will cause &quot;Modification of a read-only value attempted&quot; errors:</p>

<pre>    my $in = '{&quot;hocus&quot;:true,&quot;pocus&quot;:false,&quot;focus&quot;:null}';
    my $p = json_parse ($in);
    $p-&gt;{hocus} = 99;
    # &quot;Modification of a read-only value attempted&quot; error occurs
</pre>
<p>Since the hash values are read-only scalars, &quot;$p-&gt;{hocus} = 99&quot; is like this:</p>

<pre>    undef = 99;
</pre>
<p>If you need to modify the returned hash reference, then delete the value first:</p>

<pre>    my $in = '{&quot;hocus&quot;:true,&quot;pocus&quot;:false,&quot;focus&quot;:null}';
    my $p = json_parse ($in);
    delete $p-&gt;{pocus};
    $p-&gt;{pocus} = 99;
    # OK
</pre>
<p>Similarly with array references, delete the value before altering:</p>

<pre>    my $in = '[true,false,null]';
    my $q = json_parse ($in);
    delete $q-&gt;[1];
    $q-&gt;[1] = 'magic';
</pre>
<p>Note that the return values from parsing bare literals are not read-only scalars, so</p>

<pre>    my $true = JSON::Parse::json_parse ('true');
    $true = 99;
</pre>
<p>produces no error. This is because Perl copies the scalar.</p> <h2>RESTRICTIONS</h2>
<p>This module imposes the following restrictions on its input.</p>
<dl> 
<dt>JSON only</dt> 
<dd>JSON::Parse is a strict parser. It only accepts input which exactly meets the criteria of &quot;RFC 8259&quot;. That means, for example, JSON::Parse does not accept single quotes (') instead of double quotes (&quot;), or numbers with leading zeros, like 0123. JSON::Parse does not accept control characters (0x00 - 0x1F) in strings, missing commas between array or hash elements like &quot;[&quot;a&quot; &quot;b&quot;]&quot;, or trailing commas like &quot;[&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,]&quot;. It also does not accept trailing non-whitespace, like the second &quot;]&quot; in &quot;[&quot;a&quot;]]&quot;. <p>You may find &quot;JSON::Repair&quot; by the same authors as JSON::Parse useful if you need to process JSON-like text with tolerance for errors.</p> </dd> 
<dt>No incremental parsing</dt> 
<dd>JSON::Parse does not parse incrementally. It only parses fully-formed JSON strings which include all opening and closing brackets. This is an inherent part of the design of the module. Incremental parsing in the style of XML::Parser would require some kind of callback structure to deal with the elements of the partially digested structures, but JSON::Parse was never designed to do this; it merely converts what it sees into a Perl structure. Claims to offer incremental JSON parsing in other modules' documentation should be diligently verified.</dd> 
<dt>UTF-8 only</dt> 
<dd>JSON::Parse only parses the UTF-8 format. If input is in a different Unicode encoding than UTF-8, convert the input before handing it to this module. For example, for the UTF-16 format,  <pre>    use Encode 'decode';
    my $input_utf8 = decode ('UTF-16', $input);
    my $perl = parse_json ($input_utf8);
    </pre> <p>or, for a file, use &quot;:encoding&quot; (see PerlIO::encoding and perluniintro):</p>  <pre>    open my $input, &quot;&lt;:encoding(UTF-16)&quot;, 'some-json-file';
    </pre> <p>JSON::Parse does not try to determine the nature of the octet stream using BOM markers. A BOM marker in the input consists of bytes 0xFE and 0xFF, both of which are invalid as UTF-8, and thus will cause a fatal error.</p> <p>This restriction to UTF-8 applies regardless of whether Perl thinks that the input string is a character string or a byte string. Non-UTF-8 input will cause an &quot;Unexpected character&quot; error.</p> <p>The latest specification for JSON, &quot;RFC 8259&quot;, specifies it to be a UTF-8 only format.</p> <p>JSON::Parse does not accept Unicode non-characters (U+FFFF, UFDDO, etc.), UTF-8 representing surrogate pair code points, or bytes outside the range of Unicode code points as UTF-8 bytes.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>&quot;valid_json&quot; does not produce error messages. &quot;parse_json&quot; and &quot;assert_valid_json&quot; die on encountering invalid input. &quot;parse_json_safe&quot; uses &quot;carp&quot; in Carp to pass error messages as warnings.</p>
<p>Error messages have the line number, and the byte number where appropriate, of the input which caused the problem. The line number is formed simply by counting the number of &quot;\n&quot; (linefeed, ASCII 0x0A) characters in the whitespace part of the JSON.</p>
<p>In &quot;parse_json&quot; and &quot;assert_valid_json&quot;, parsing errors are fatal, so to continue after an error occurs, put the parsing into an &quot;eval&quot; block:</p>

<pre>    my $p;                       
    eval {                       
        $p = parse_json ($j);  
    };                           
    if ($@) {                    
        # handle error           
    }
</pre>
<p>The following error messages are produced:</p>
<dl> 
<dt>Unexpected character</dt> 
<dd>An unexpected character (byte) was encountered in the input. For example, when looking at the beginning of a string supposedly containing JSON, if the module encounters a plus sign, it will give an error like this:  <pre>    assert_valid_json ('+');
    </pre> <p>gives output</p>  <pre>    JSON error at line 1, byte 1/1: Unexpected character '+' parsing initial state: expecting whitespace: 'n', '\r', '\t', ' ' or start of string: '&quot;' or digit: '0-9' or minus: '-' or start of an array or object: '{', '[' or start of literal: 't', 'f', 'n'
    </pre> <p>The message always includes a list of what characters are allowed.</p> <p>If there is some recognizable structure being parsed, the error message will include its starting point in the form &quot;starting from byte n&quot;:</p>  <pre>    assert_valid_json ('{&quot;this&quot;:&quot;\a&quot;}');
    </pre> <p>gives output</p>  <pre>    JSON error at line 1, byte 11/13: Unexpected character 'a' parsing string starting from byte 9: expecting escape: '', '/', '&quot;', 'b', 'f', 'n', 'r', 't', 'u'
    </pre> <p>A feature of JSON is that parsing it requires only one byte to be examined at a time. Thus almost all parsing problems can be handled using the &quot;Unexpected character&quot; error type, including spelling errors in literals:</p>  <pre>    assert_valid_json ('[true,folse]');
    </pre> <p>gives output</p>  <pre>    JSON error at line 1, byte 8/12: Unexpected character 'o' parsing literal starting from byte 7: expecting 'a'
    </pre> <p>and the missing second half of a surrogate pair:</p>  <pre>    assert_valid_json ('[&quot;\udc00? &lt;-- should be a second half here&quot;]');
    </pre> <p>gives output</p>  <pre>    JSON error at line 1, byte 9/44: Unexpected character '?' parsing unicode escape starting from byte 3: expecting '\'
    </pre> <p>All kinds of errors can occur parsing numbers, for example a missing fraction,</p>  <pre>    assert_valid_json ('[1.e9]');
    </pre> <p>gives output</p>  <pre>    JSON error at line 1, byte 4/6: Unexpected character 'e' parsing number starting from byte 2: expecting digit: '0-9'
    </pre> <p>and a leading zero,</p>  <pre>    assert_valid_json ('[0123]');
    </pre> <p>gives output</p>  <pre>    JSON error at line 1, byte 3/6: Unexpected character '1' parsing number starting from byte 2: expecting whitespace: 'n', '\r', '\t', ' ' or comma: ',' or end of array: ']' or dot: '.' or exponential sign: 'e', 'E'
    </pre> <p>The error message is this complicated because all of the following are valid here: whitespace: &quot;[0 ]&quot;; comma: &quot;[0,1]&quot;, end of array: &quot;[0]&quot;, dot: &quot;[0.1]&quot;, or exponential: &quot;[0e0]&quot;.</p> <p>These are all handled by this error. Thus the error messages are a little confusing as diagnostics.</p> <p>Versions of this module prior to 0.29 gave more informative messages like &quot;leading zero in number&quot;. (The messages weren't documented.) The reason to change over to the single message was because it makes the parsing code simpler, and because the testing code described in &quot;TESTING&quot; makes use of the internals of this error to check that the error message produced actually do correspond to the invalid and valid bytes allowed by the parser, at the exact byte given.</p> <p>This is a bytewise error, thus for example if a miscoded UTF-8 appears in the input, an error message saying what bytes would be valid at that point will be printed.</p>  <pre>    no utf8;
    use JSON::Parse 'assert_valid_json';
    
    # Error in first byte:
    
    my $bad_utf8_1 = chr (hex (&quot;81&quot;));
    eval { assert_valid_json (&quot;[\&quot;$bad_utf8_1\&quot;]&quot;); };
    print &quot;$@\n&quot;;
    
    # Error in third byte:
    
    my $bad_utf8_2 = chr (hex ('e2')) . chr (hex ('9C')) . 'b';
    eval { assert_valid_json (&quot;[\&quot;$bad_utf8_2\&quot;]&quot;); };
    print &quot;$@\n&quot;;
    </pre> <p>prints</p>  <pre>    JSON error at line 1, byte 3/5: Unexpected character 0x81 parsing string starting from byte 2: expecting printable ASCII or first byte of UTF-8: '\x20-\x7f', '\xC2-\xF4' at examples/bad-utf8.pl line 10.
    
    JSON error at line 1, byte 5/7: Unexpected character 'b' parsing string starting from byte 2: expecting bytes in range 80-bf: '\x80-\xbf' at examples/bad-utf8.pl line 16.
    </pre> </dd> 
<dt>Unexpected end of input</dt> 
<dd>The end of the string was encountered before the end of whatever was being parsed was. For example, if a quote is missing from the end of the string, it will give an error like this:  <pre>    assert_valid_json ('{&quot;first&quot;:&quot;Suzuki&quot;,&quot;second&quot;:&quot;Murakami&quot;,&quot;third&quot;:&quot;Asada}');
    </pre> <p>gives output</p>  <pre>    JSON error at line 1: Unexpected end of input parsing string starting from byte 47
    </pre> </dd> 
<dt>Not surrogate pair</dt> 
<dd>While parsing a string, a surrogate pair was encountered. While trying to turn this into UTF-8, the second half of the surrogate pair turned out to be an invalid value.  <pre>    assert_valid_json ('[&quot;\uDC00\uABCD&quot;]');
    </pre> <p>gives output</p>  <pre>    JSON error at line 1: Not surrogate pair parsing unicode escape starting from byte 11
    </pre> </dd> 
<dt>Empty input</dt> 
<dd>This error occurs for an input which is an empty (no length or whitespace only) or an undefined value.  <pre>    assert_valid_json ('');
    </pre> <p>gives output</p>  <pre>    JSON error: Empty input parsing initial state
    </pre> <p>Prior to version 0.49, this error was produced by &quot;assert_valid_json&quot; only, but it is now also produced by &quot;parse_json&quot;.</p> </dd> 
<dt>Name is not unique</dt> 
<dd>This error occurs when parsing JSON when the user has chosen &quot;detect_collisions&quot;. For example an input like  <pre>    my $p = JSON::Parse-&gt;new ();
    $p-&gt;detect_collisions (1);
    $p-&gt;run ('{&quot;hocus&quot;:1,&quot;pocus&quot;:2,&quot;hocus&quot;:3}');
    </pre> <p>gives output</p>  <pre>    JSON error at line 1, byte 23/31: Name is not unique: &quot;hocus&quot; parsing object starting from byte 1 at blib/lib/JSON/Parse.pm line 131.
    </pre> <p>where the JSON object has two keys with the same name, &quot;hocus&quot;. The terminology &quot;name is not unique&quot; is from the JSON specification.</p> </dd> 
<dt>Contradictory values for &quot;true&quot; and &quot;false&quot;</dt> 

</dl> <dl> 
<dt>User-defined value for JSON false evaluates as true</dt> 
<dd>This happens if you set JSON false to map to a true value:  <pre>    $jp-&gt;set_false (1);
    </pre> <p>To switch off this warning, use &quot;no_warn_literals&quot;.</p> <p>🎲 This warning was added in version 0.38.</p> </dd> 
<dt>User-defined value for JSON true evaluates as false</dt> 
<dd>This happens if you set JSON true to map to a false value:  <pre>    $jp-&gt;set_true (undef);
    </pre> <p>To switch off this warning, use &quot;no_warn_literals&quot;.</p> <p>🎲 This warning was added in version 0.38.</p> </dd> 
<dt>User-defined value overrules copy_literals</dt> 
<dd>This warning is given if you set up literals with &quot;copy_literals&quot; then you also set up your own true, false, or null values with &quot;set_true&quot;, &quot;set_false&quot;, or &quot;set_null&quot;. <p>🎲 This warning was added in version 0.38.</p> </dd>
</dl>  <h2>PERFORMANCE</h2>
<p>On the author's computer, the module's speed of parsing is approximately the same as JSON::XS, with small variations depending on the type of input. For validation, &quot;valid_json&quot; is faster than any other module known to the author, and up to ten times faster than JSON::XS.</p>
<p>Some special types of input, such as floating point numbers containing an exponential part, like &quot;1e09&quot;, seem to be about two or three times faster to parse with this module than with JSON::XS. In JSON::Parse, parsing of exponentials is done by the system's &quot;strtod&quot; function, but JSON::XS contains its own parser for exponentials, so these results may be system-dependent.</p>
<p>At the moment the main place JSON::XS wins over JSON::Parse is in strings containing escape characters, where JSON::XS is about 10% faster on the module author's computer and compiler. As of version 0.33, despite some progress in improving JSON::Parse, I haven't been able to fully work out the reason behind the better speed.</p>
<p>There is some benchmarking code in the github repository under the directory &quot;benchmarks&quot; for those wishing to test these claims. The script <i>benchmarks/bench</i> &lt;https://github.com/benkasminbullock/JSON-Parse/d04630086f6c92fea720cba4568faa0cbbdde5a6/benchmarks/bench&gt; is an adaptation of the similar script in the JSON::XS distribution. The script <i>benchmarks/pub-bench.pl</i> &lt;https://github.com/benkasminbullock/JSON-Parse/d04630086f6c92fea720cba4568faa0cbbdde5a6/benchmarks/pub-bench.pl&gt; runs the benchmarks and prints them out as POD.</p>
<p>The following benchmark tests used version 0.58_01 of JSON::Parse, version 4.03 of &quot;JSON::XS&quot;, and version 4.25 of &quot;Cpanel::JSON::XS&quot; on Perl version v5.32.0 compiled with Clang version FreeBSD clang version 10.0.1 on FreeBSD 12.2. The files in the &quot;benchmarks&quot; directory of JSON::Parse. <i>short.json</i> and <i>long.json</i> are the benchmarks used by &quot;JSON::XS&quot;.</p>
<dl> 
<dt>short.json</dt> 
<dd> <pre>    Repetitions: 10 x 100 = 1000
    --------------+------------+------------+
    module        |      1/min |        min |
    --------------|------------|------------|
    Cpanel        | 313007.761 |  0.0000319 |
    JP::valid     | 838860.800 |  0.0000119 |
    JSON::Parse   | 310689.185 |  0.0000322 |
    JSON::XS      | 303935.072 |  0.0000329 |
    --------------+------------+------------+
    </pre> </dd> 
<dt>long.json</dt> 
<dd> <pre>    Repetitions: 10 x 100 = 1000
    --------------+------------+------------+
    module        |      1/min |        min |
    --------------|------------|------------|
    Cpanel        |   5611.860 |  0.0017819 |
    JP::valid     |  13586.991 |  0.0007360 |
    JSON::Parse   |   4924.048 |  0.0020308 |
    JSON::XS      |   6406.452 |  0.0015609 |
    --------------+------------+------------+
    </pre> </dd> 
<dt>words-array.json</dt> 
<dd> <pre>    Repetitions: 10 x 100 = 1000
    --------------+------------+------------+
    module        |      1/min |        min |
    --------------|------------|------------|
    Cpanel        |  34749.826 |  0.0002878 |
    JP::valid     | 270600.258 |  0.0000370 |
    JSON::Parse   |  34017.064 |  0.0002940 |
    JSON::XS      |  35726.610 |  0.0002799 |
    --------------+------------+------------+
    </pre> </dd> 
<dt>exp.json</dt> 
<dd> <pre>    Repetitions: 10 x 100 = 1000
    --------------+------------+------------+
    module        |      1/min |        min |
    --------------|------------|------------|
    Cpanel        |  46759.242 |  0.0002139 |
    JP::valid     | 117817.528 |  0.0000849 |
    JSON::Parse   |  46759.242 |  0.0002139 |
    JSON::XS      |  19195.899 |  0.0005209 |
    --------------+------------+------------+
    </pre> </dd> 
<dt>literals.json</dt> 
<dd> <pre>    Repetitions: 10 x 100 = 1000
    --------------+------------+------------+
    module        |      1/min |        min |
    --------------|------------|------------|
    Cpanel        |  33026.016 |  0.0003028 |
    JP::valid     | 384798.532 |  0.0000260 |
    JSON::Parse   |  40840.351 |  0.0002449 |
    JSON::XS      |  33689.189 |  0.0002968 |
    --------------+------------+------------+
    </pre> </dd> 
<dt>cpantesters.json</dt> 
<dd> <pre>    Repetitions: 10 x 100 = 1000
    --------------+------------+------------+
    module        |      1/min |        min |
    --------------|------------|------------|
    Cpanel        |    212.377 |  0.0470860 |
    JP::valid     |   1309.043 |  0.0076392 |
    JSON::Parse   |    207.491 |  0.0481949 |
    JSON::XS      |    226.439 |  0.0441620 |
    --------------+------------+------------+
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>RFC 8259</dt> 
<dd>JSON is specified in RFC 8259 &quot;The JavaScript Object Notation (JSON) Data Interchange Format&quot; &lt;http://www.ietf.org/rfc/rfc8259.txt&gt;.</dd> 
<dt>json.org</dt> 
<dd>&lt;https://json.org&gt; is the website for JSON, authored by Douglas Crockford.</dd>
</dl> <h3>Other CPAN modules for parsing and producing JSON</h3>
<p>The ⭐ represents the number of votes this module has received on metacpan, on a logarithmic scale. Modules which we recommend are marked with 👍. Deprecated modules and modules which are definitely buggy (bug reports/pull requests ignored) and abandoned (no releases for several years) are marked with 👎 and/or 🐛. Modules we can't work out are marked with 😕.</p>
<dl> 
<dt>Modules by the same author</dt> 

</dl> <dl> 
<dt>JSON::Create</dt> 
<dd>👍 JSON::Create is a companion module to JSON::Parse by the same author.</dd> 
<dt>JSON::Repair</dt> 
<dd>JSON::Repair is an example module which demonstrates using JSON::Parse to apply some kinds of heuristics to repair &quot;relaxed JSON&quot; or otherwise broken JSON into compliant JSON.</dd> 
<dt>JSON::Server</dt> 
<dd>JSON::Server is a module which offers a JSON-only, UTF-8 only server using &quot;JSON::Parse&quot; and &quot;JSON::Create&quot;.</dd> 
<dt>JSON::Tokenize</dt> 
<dd>JSON::Tokenize is part of the JSON::Parse distribution, a tokenizer which reduces a JSON string to tokens. This makes the JSON::Parse tokenizer available to people who want to write their own JSON parsers.</dd> 
<dt>JSON::Whitespace</dt> 
<dd>JSON::Whitespace is for manipulating the &quot;insignificant whitespace&quot; part of JSON.</dd>
</dl> 
<dl> 
<dt>Reading and writing JSON</dt> 

</dl> <dl> 
<dt>Cpanel::JSON::XS</dt> 
<dd>[⭐⭐ Author: RURBAN &lt;https://metacpan.org/author/RURBAN&gt;; Date: &quot;2021-04-12&quot;; Version: 4.26] <p>This is a fork of JSON::XS. Please see the module for details about the reasons for the fork.</p> </dd> 
<dt>File::JSON::Slurper</dt> 
<dd>[⭐ Author: NEILB &lt;https://metacpan.org/author/NEILB&gt;; Date: &quot;2020-11-18&quot;; Version: 1.00] <p>Slurp a JSON file into a data structure, and the reverse. It relies on &quot;JSON::MaybeXS&quot;.</p> </dd> 
<dt>Glib::JSON</dt> 
<dd>[⭐ Author: EBASSI &lt;https://metacpan.org/author/EBASSI&gt;; Date: &quot;2015-04-19&quot;; Version: 0.002] <p>Uses the JSON library from Glib, a library of C functions for the Linux GNOME desktop project, so it is independent of the other CPAN modules. Judging from the fairly sparse documentation, it seems to be a module where you build the JSON on the fly rather than converting a Perl structure wholesale into JSON.</p> </dd> 
<dt>JSON</dt> 
<dd>[⭐⭐ Author: ISHIGAKI &lt;https://metacpan.org/author/ISHIGAKI&gt;; Date: &quot;2021-01-24&quot;; Version: 4.03] <p>This calls on either JSON::PP or JSON::XS.</p> </dd> 
<dt>JSON::DWIW</dt> 
<dd>[Author: DOWENS &lt;https://metacpan.org/author/DOWENS&gt;; Date: &quot;2010-09-29&quot;; Version: 0.47] <p>👎🐛 This module &quot;Does What I Want&quot;, where &quot;I&quot; refers to the module's author. Development seems to have ceased in 2010, there is a long list of unfixed bugs, and some of the module's features seem to predate Unicode support in Perl. It is written in XS, and it claims to accept a wide variety of non-JSON formats such as comments, single-quoted strings, trailing commas, etc.</p> </dd> 
<dt>JSON::Parser::Regexp</dt> 
<dd>[Author: RAJ &lt;https://metacpan.org/author/RAJ&gt;; Date: &quot;2021-03-16&quot;; Version: 0.04] <p>Uses Regexp::Grammars to parse JSON.</p> </dd> 
<dt>JSON::PP</dt> 
<dd>[⭐⭐ Author: ISHIGAKI &lt;https://metacpan.org/author/ISHIGAKI&gt;; Date: &quot;2021-01-23&quot;; Version: 4.06] <p>This is part of the Perl core, installed when you install Perl. &quot;PP&quot; stands for &quot;Pure Perl&quot;, which means it is in Perl-only without the XS (C-based) parsing. This is slower but may be necessary if you cannot install modules requiring a C compiler.</p> </dd> 
<dt>JSON::Slurper</dt> 
<dd>[⭐ Author: SRCHULO &lt;https://metacpan.org/author/SRCHULO&gt;; Date: &quot;2019-10-30&quot;; Version: 0.12] <p>Convenient file slurping and spurting of data using JSON. Uses &quot;JSON::PP&quot; or &quot;Cpanel::JSON::XS&quot; if available. The basic idea seems to be that it uses context to return arrays or hashes as required, and read and write files without extra stages of opening and closing the file.</p> </dd> 
<dt>JSON::Syck</dt> 
<dd>[⭐⭐ Author: TODDR &lt;https://metacpan.org/author/TODDR&gt;; Date: &quot;2020-10-26&quot;; Version: 1.34] <p>👎🐛 Takes advantage of a similarity between YAML (yet another markup language) and JSON to provide a JSON parser/producer using YAML::Syck.</p> <p>We have never tried this module, but it seems to be semi-deprecated (the ABSTRACT says &quot;consider using JSON::XS instead!&quot;) and there are a lot of bug reports &lt;https://github.com/toddr/YAML-Syck/issues&gt; about things like failing to process equals signs. However, the maintainer is fixing some of the bugs and making new releases, so we're not really sure.</p> </dd> 
<dt>JSON::Tiny</dt> 
<dd>[⭐⭐ Author: DAVIDO &lt;https://metacpan.org/author/DAVIDO&gt;; Date: &quot;2017-11-12&quot;; Version: 0.58] <p>This is a fork of &quot;Mojo::JSON&quot;.</p> </dd> 
<dt>JSON::XS</dt> 
<dd>[⭐⭐⭐ Author: MLEHMANN &lt;https://metacpan.org/author/MLEHMANN&gt;; Date: &quot;2020-10-27&quot;; Version: 4.03] <p>This is an all-purpose JSON module in XS, which means it requires a C compiler to install.</p> </dd> 
<dt>JSON::YAJL</dt> 
<dd>[⭐ Author: LBROCARD &lt;https://metacpan.org/author/LBROCARD&gt;; Date: &quot;2011-08-05&quot;; Version: 0.10] <p>👎🐛 Wraps a C library called yajl. The module has been abandoned since ten years ago. Bug reports include serious errors, and pull requests have been ignored.</p> </dd> 
<dt>Mojo::JSON</dt> 
<dd>[⭐⭐⭐ Author: SRI &lt;https://metacpan.org/author/SRI&gt;; Date: &quot;2021-04-13&quot;; Version: 9.17] <p>Part of the Mojolicious standalone web framework, &quot;pure Perl&quot; JSON reader/writer. As of version 8.70 of Mojolicious, this actually depends on &quot;JSON::PP&quot; but will load &quot;Cpanel::JSON::XS&quot; if it is available.</p> </dd>
</dl> 
<dl> 
<dt>Combination modules</dt> 
<dd>These modules rely on more than one back-end module to process JSON for you.</dd>
</dl> <dl> 
<dt>JSON::Any</dt> 
<dd>[⭐ Author: ETHER &lt;https://metacpan.org/author/ETHER&gt;; Date: &quot;2015-06-10&quot;; Version: 1.39] <p>👎 This now-deprecated module combines &quot;JSON::DWIW&quot;, &quot;JSON::XS&quot; versions one and two, and &quot;JSON::Syck&quot;.</p> </dd> 
<dt>JSON::MaybeXS</dt> 
<dd>[⭐⭐ Author: ETHER &lt;https://metacpan.org/author/ETHER&gt;; Date: &quot;2020-11-13&quot;; Version: 1.004003] <p>A module which combines &quot;Cpanel::JSON::XS&quot;, &quot;JSON::XS&quot;, and &quot;JSON::PP&quot;. The original &quot;JSON&quot; combines &quot;JSON::XS&quot; and &quot;JSON::PP&quot;, but this prioritizes &quot;Cpanel::JSON::XS&quot; over &quot;JSON::XS&quot;.</p> </dd> 
<dt>JSON::XS::VersionOneAndTwo</dt> 
<dd>[Author: LBROCARD &lt;https://metacpan.org/author/LBROCARD&gt;; Date: &quot;2008-02-13&quot;; Version: 0.31] <p>👎 A &quot;combination module&quot; which supports two different interfaces of &quot;JSON::XS&quot;. However, JSON::XS is now onto version 4.</p> </dd> 
<dt>Mojo::JSON::MaybeXS</dt> 
<dd>[⭐ Author: DBOOK &lt;https://metacpan.org/author/DBOOK&gt;; Date: &quot;2019-08-07&quot;; Version: 1.002] <p>👎 This pulls in &quot;JSON::MaybeXS&quot; instead of &quot;Mojo::JSON&quot; for Mojolicious users. It seems to have been rendered obsolete by modern versions of Mojolicious due to changes to make that depend on &quot;Cpanel::JSON::XS&quot; if available.</p> </dd>
</dl> 
<dl> 
<dt>Test-related modules</dt> 

</dl> <dl> 
<dt>Test2::Tools::JSON</dt> 
<dd>[Author: AKIYM &lt;https://metacpan.org/author/AKIYM&gt;; Date: &quot;2019-08-07&quot;; Version: 0.05]</dd> 
<dt>Test::Deep::JSON</dt> 
<dd>[⭐ Author: MOTEMEN &lt;https://metacpan.org/author/MOTEMEN&gt;; Date: &quot;2018-04-24&quot;; Version: 0.05] <p>Compare JSON with Test::Deep. As of version 0.05, it relies on &quot;JSON::MaybeXS&quot;.</p> </dd> 
<dt>Test::JSON</dt> 
<dd>[⭐ Author: OVID &lt;https://metacpan.org/author/OVID&gt;; Date: &quot;2009-08-09&quot;; Version: 0.11] <p>👎 This offers a way to compare two different JSON strings to see if they refer to the same object. The most recent version, 0.11, was released in 2009, and it relies on the deprecated &quot;JSON::Any&quot;, which makes it essentially abandoned.</p> </dd> 
<dt>Test::JSON::Entails</dt> 
<dd>[Author: VOJ &lt;https://metacpan.org/author/VOJ&gt;; Date: &quot;2012-09-14&quot;; Version: 0.2] <p>👎 Test whether one JSON or Perl structure entails/subsumes another. The most recent version is from 2012, and it relies on &quot;JSON::Any&quot;, so it is probably abandoned. Also, oddly but not uniquely for CPAN modules with the name JSON in the title, it seems to not actually have that much to do with JSON, which is a data serialisation format, but actually be testing Perl hashes and arrays.</p> </dd> 
<dt>Test::JSON::More</dt> 
<dd>[Author: BAYASHI &lt;https://metacpan.org/author/BAYASHI&gt;; Date: &quot;2016-04-28&quot;; Version: 0.02] <p>JSON Test Utility. As of version 0.02, it relies on &quot;JSON&quot; but it is able to use &quot;JSON::XS&quot; instead, and so probably &quot;Cpanel::JSON::XS&quot; would be OK too. According to the documentation, it can test JSON for validity and compare JSON strings with keys in a different order, and presumably with different whitespace.</p> </dd>
</dl> 
<dl> 
<dt>Type-related modules</dt> 
<dd>These untangle numbers, strings, and booleans into JSON types.</dd>
</dl> <dl> 
<dt>JSON::TypeInference</dt> 
<dd>[Author: AEREAL &lt;https://metacpan.org/author/AEREAL&gt;; Date: &quot;2015-10-26&quot;; Version: &quot;v1.0.2&quot;] <p>😕 Virtually undocumented, it's not clear what this does.</p> </dd> 
<dt>JSON::Types</dt> 
<dd>[⭐ Author: TYPESTER &lt;https://metacpan.org/author/TYPESTER&gt;; Date: &quot;2012-10-17&quot;; Version: 0.05] <p>Change the type of a Perl variable so that it comes out as a number, a string, or a boolean in the output JSON.</p> </dd> 
<dt>JSON::Types::Flexible</dt> 
<dd>[Author: PINE &lt;https://metacpan.org/author/PINE&gt;; Date: &quot;2017-04-01&quot;; Version: 0.03] <p>The module is barely documented, but from looking at the test file &lt;https://metacpan.org/source/PINE/JSON-Types-Flexible-0.03/t%2Fjson%2Ftypes%2Fflexible%2Fclass.t&gt;, this seems to enable you to change the output type of a number or a string so that you can, for example, make the number 1 come out as either a number, 1, a string &quot;1&quot;, or a boolean, &quot;true&quot;, in the output JSON.</p> </dd> 
<dt>JSON::Typist</dt> 
<dd>[⭐ Author: RJBS &lt;https://metacpan.org/author/RJBS&gt;; Date: &quot;2021-05-03&quot;; Version: 0.007] <p>&quot;Replace mushy strings and numbers with rigidly typed replacements&quot;</p> <p>Since Perl muddles strings and numbers, this enables you to work out whether your input JSON was &quot;123&quot; (a string) or 123 (a number).</p> </dd>
</dl> 
<dl> 
<dt>Special-purpose modules</dt> 

</dl> <dl> 
<dt>App::JSON::to</dt> 
<dd>[⭐ Author: DOLMEN &lt;https://metacpan.org/author/DOLMEN&gt;; Date: &quot;2015-03-04&quot;; Version: 1.000] <p>Convert JSON data to other formats. It reads your JSON file or input and converts it into either YAML or Perl native format using Data::Dumper.</p> </dd> 
<dt>boolean</dt> 
<dd>[⭐⭐ Author: INGY &lt;https://metacpan.org/author/INGY&gt;; Date: &quot;2016-07-08&quot;; Version: 0.46] <p>👍 This module offers &quot;true&quot; and &quot;false&quot; literals in Perl, so you just have</p>  <pre>    use boolean;
    my $something = true;
    </pre> <p>This is very useful for dealing with JSON.</p> </dd> 
<dt>Config::JSON</dt> 
<dd>[Author: RIZEN &lt;https://metacpan.org/author/RIZEN&gt;; Date: &quot;2014-12-25&quot;; Version: 1.5202] <p>Configuration files in JSON, with hash comments also allowed.</p> </dd> 
<dt>Devel::JSON</dt> 
<dd>[⭐ Author: DOLMEN &lt;https://metacpan.org/author/DOLMEN&gt;; Date: &quot;2017-09-03&quot;; Version: 1.001] <p>For one-liners.</p> </dd>
</dl> 
<p>If you use this module from the command-line, the last value of your one-liner (-e) code will be serialized as JSON data.</p> 
<dl> 
<dt>Inline::JSON</dt> 
<dd>[Author: KILNA &lt;https://metacpan.org/author/KILNA&gt;; Date: &quot;2012-07-27&quot;; Version: &quot;v1.0.4&quot;] <p>&quot;Embed JSON data structures directly into your Perl code&quot;. Relies on &quot;JSON&quot;.</p> </dd> 
<dt>JSON::Builder</dt> 
<dd>[Author: KNI &lt;https://metacpan.org/author/KNI&gt;; Date: &quot;2015-04-16&quot;; Version: 0.04] <p>Create JSON under memory limitations.</p> </dd> 
<dt>JSON::Color</dt> 
<dd>[⭐ Author: PERLANCAR &lt;https://metacpan.org/author/PERLANCAR&gt;; Date: &quot;2021-05-07&quot;; Version: 0.131] <p>🌈 This module generates JSON colorized with ANSI escape sequences.</p> </dd> 
<dt>JSON_File</dt> 
<dd>[⭐ Author: GETTY &lt;https://metacpan.org/author/GETTY&gt;; Date: &quot;2014-09-11&quot;; Version: 0.004]</dd> 
<dt>JSON::MultiValueOrdered</dt> 
<dd>[Author: TOBYINK &lt;https://metacpan.org/author/TOBYINK&gt;; Date: &quot;2020-01-27&quot;; Version: 0.006] <p>&quot;JSON::MultiValueOrdered&quot; is a special-purpose module for parsing JSON objects which have key collisions (something like &quot;{&quot;a&quot;:1,&quot;a&quot;:2}&quot;) within objects.</p> <p>(JSON::Parse's handling of key collisions is discussed in &quot;Key collisions&quot; in this document.)</p> </dd> 
<dt>JSON::String</dt> 
<dd>[Author: BRUMMETT &lt;https://metacpan.org/author/BRUMMETT&gt;; Date: &quot;2015-02-04&quot;; Version: &quot;v0.2.0&quot;] <p>Automatically change a JSON string when a data structure changes using tied scalars.</p> </dd>
</dl> 
<dl> 
<dt>Patch, path, pointer, schema, and transform modules</dt> 

</dl> <dl> 
<dt>JSON::Assert</dt> 
<dd>[Author: SGREEN &lt;https://metacpan.org/author/SGREEN&gt;; Date: &quot;2017-07-07&quot;; Version: 0.08] <p>&quot;Asserts JSONPaths into a JSON data structure for correct values/matches&quot;</p> </dd> 
<dt>JSON::Conditional</dt> 
<dd>[Author: LNATION &lt;https://metacpan.org/author/LNATION&gt;; Date: &quot;2021-03-29&quot;; Version: 1.00]</dd> 
<dt>JSON::GRDDL</dt> 
<dd>[Author: TOBYINK &lt;https://metacpan.org/author/TOBYINK&gt;; Date: &quot;2014-09-11&quot;; Version: 0.002]</dd> 
<dt>JSON::Hyper</dt> 
<dd>[⭐ Author: TOBYINK &lt;https://metacpan.org/author/TOBYINK&gt;; Date: &quot;2012-10-12&quot;; Version: 0.011]</dd> 
<dt>JSON::JQ</dt> 
<dd>[Author: DONGXU &lt;https://metacpan.org/author/DONGXU&gt;; Date: &quot;2021-05-16&quot;; Version: 0.06] <p>Perl access to the &quot;jq&quot; tool via Alien::LibJQ.</p> </dd> 
<dt>JSON::MergePatch</dt> 
<dd>[⭐ Author: SOJIRO &lt;https://metacpan.org/author/SOJIRO&gt;; Date: &quot;2016-02-24&quot;; Version: 0.04]</dd> 
<dt>JSON::Patch</dt> 
<dd>[Author: MIXAS &lt;https://metacpan.org/author/MIXAS&gt;; Date: &quot;2018-10-25&quot;; Version: 0.04] <p>😕 We don't know what this does, or how it relates to JSON. The example in the synopsis section of the document doesn't show any JSON, it shows an example of altering nested hashes in Perl.</p> </dd> 
<dt>JSON::Path</dt> 
<dd>[⭐ Author: POPEFELIX &lt;https://metacpan.org/author/POPEFELIX&gt;; Date: &quot;2021-01-28&quot;; Version: 0.431] <p>Search nested hashref/arrayref structures using JSONPath.</p> </dd> 
<dt>JSON::Pointer</dt> 
<dd>[⭐ Author: ZIGOROU &lt;https://metacpan.org/author/ZIGOROU&gt;; Date: &quot;2015-08-13&quot;; Version: 0.07] <p>Extract parts of a JSON string.</p> </dd> 
<dt>JSON::Schema::ToJSON</dt> 
<dd>[⭐ Author: LEEJO &lt;https://metacpan.org/author/LEEJO&gt;; Date: &quot;2021-04-06&quot;; Version: 0.19] <p>&quot;Generate example JSON structures from JSON Schema definitions&quot;</p> </dd> 
<dt>JSON::T</dt> 
<dd>[⭐ Author: TOBYINK &lt;https://metacpan.org/author/TOBYINK&gt;; Date: &quot;2014-09-28&quot;; Version: 0.104] <p>Transform JSON using JsonT</p> </dd> 
<dt>JSON::Transform</dt> 
<dd>[⭐ Author: ETJ &lt;https://metacpan.org/author/ETJ&gt;; Date: &quot;2020-01-01&quot;; Version: 0.03]</dd> 
<dt>JSON::Validator</dt> 
<dd>[⭐⭐ Author: JHTHORSEN &lt;https://metacpan.org/author/JHTHORSEN&gt;; Date: &quot;2021-04-28&quot;; Version: 4.17] <p>&quot;Validate data against a JSON schema&quot; - you can decide what the JSON is supposed to contain.</p> </dd> 
<dt>Template::Plugin::JSON</dt> 
<dd>[Author: ETHER &lt;https://metacpan.org/author/ETHER&gt;; Date: &quot;2019-03-07&quot;; Version: 0.08] <p>&quot;Adds a .json vmethod for all TT values.&quot; - for use with Template.</p> </dd>
</dl> 
<dl> 
<dt>JSON extensions</dt> 
<dd>These modules extend JSON with comments and other things.</dd>
</dl> <dl> 
<dt>JSON::Diffable</dt> 
<dd>[⭐ Author: PHAYLON &lt;https://metacpan.org/author/PHAYLON&gt;; Date: &quot;2014-12-10&quot;; Version: 0.000002] <p>&quot;A relaxed and easy diffable JSON variant&quot;</p> </dd> 
<dt>JSON::Relaxed</dt> 
<dd>[Author: MIKO &lt;https://metacpan.org/author/MIKO&gt;; Date: &quot;2016-04-30&quot;; Version: 0.05] <p>&quot;An extension of JSON that allows for better human-readability&quot;.</p> </dd> 
<dt>JSON::WithComments</dt> 
<dd>[Author: RJRAY &lt;https://metacpan.org/author/RJRAY&gt;; Date: &quot;2017-09-02&quot;; Version: 0.003]</dd> 
<dt>JSONY</dt> 
<dd>[⭐ Author: INGY &lt;https://metacpan.org/author/INGY&gt;; Date: &quot;2020-04-27&quot;; Version: &quot;v0.1.21&quot;] <p>&quot;Relaxed JSON with a little bit of YAML&quot;</p> </dd>
</dl> 
<dl> 
<dt>Web interactions via JSON</dt> 

</dl> <dl> 
<dt>Crypt::JWT</dt> 
<dd>[⭐⭐ Author: MIK &lt;https://metacpan.org/author/MIK&gt;; Date: &quot;2021-05-01&quot;; Version: 0.033] <p>Module covers JSON Web Tokens, JSON Web Signature, and JSON Web Encryption.</p> </dd> 
<dt>JSON::API</dt> 
<dd>[⭐ Author: GFRANKS &lt;https://metacpan.org/author/GFRANKS&gt;; Date: &quot;2019-07-01&quot;; Version: &quot;v1.1.1&quot;] <p>Combines LWP::UserAgent and JSON to make a unified module to communicate with a web server via JSON.</p> </dd> 
<dt>LWP::JSON::Tiny</dt> 
<dd>[⭐ Author: SKINGTON &lt;https://metacpan.org/author/SKINGTON&gt;; Date: &quot;2018-05-11&quot;; Version: 0.014]</dd> 
<dt>WWW::JSON</dt> 
<dd>[⭐ Author: ANTIPASTA &lt;https://metacpan.org/author/ANTIPASTA&gt;; Date: &quot;2015-05-27&quot;; Version: 1.02] <p>&quot;Make working with JSON Web API's as painless as possible&quot;</p> </dd>
</dl> 
<dl> 
<dt>Extension modules</dt> 
<dd>These modules extend the existing modules with some extra bits.</dd>
</dl> <dl> 
<dt>JSON::XS::Sugar</dt> 
<dd>[Author: MAXMIND &lt;https://metacpan.org/author/MAXMIND&gt;; Date: &quot;2015-04-01&quot;; Version: 1.01] <p>Provides booleans and number/string forcing for &quot;JSON::XS&quot;.</p> </dd> 
<dt>Silki::JSON</dt> 
<dd>[⭐ Author: DROLSKY &lt;https://metacpan.org/author/DROLSKY&gt;; Date: &quot;2011-09-19&quot;; Version: 0.29] <p>Switches on formatting and strict utf8 in a &quot;JSON::XS&quot; object.</p> </dd>
</dl> 
<dl> 
<dt>Demonstration modules</dt> 
<dd>These modules provide a JSON parser as a demonstration of another technology.</dd>
</dl> <dl> 
<dt>JSON::Decode::Marpa</dt> 
<dd>[Author: PERLANCAR &lt;https://metacpan.org/author/PERLANCAR&gt;; Date: &quot;2014-08-27&quot;; Version: 0.02]</dd> 
<dt>JSON::Decode::Regexp</dt> 
<dd>[Author: PERLANCAR &lt;https://metacpan.org/author/PERLANCAR&gt;; Date: &quot;2018-03-25&quot;; Version: 0.101] <p>🐛🦟🦋🐞 JSON parser as a single Perl Regex, originally by Randal Schwartz. This may be ingenious, but it's not remotely a useful JSON parser. For example, looking at the string part, it provides no Unicode validation, no support for Unicode escapes &lt;https://metacpan.org/release/JSON-Decode-Regexp/source/lib/JSON/Decode/Regexp.pm#L141&gt; and it allows invalid escapes such as &quot;\xFF&quot; &lt;https://metacpan.org/release/JSON-Decode-Regexp/source/lib/JSON/Decode/Regexp.pm#L137&gt;.</p> </dd> 
<dt>MarpaX::Demo::JSONParser</dt> 
<dd>[Author: RSAVAGE &lt;https://metacpan.org/author/RSAVAGE&gt;; Date: &quot;2019-06-18&quot;; Version: 1.08]</dd> 
<dt>Pegex::JSON</dt> 
<dd>[Author: INGY &lt;https://metacpan.org/author/INGY&gt;; Date: &quot;2020-01-22&quot;; Version: 0.31] <p>🐛 Based on Pegex. See our bug report &lt;https://github.com/pegex-parser/pegex-json-pm/issues/3&gt;.</p> </dd>
</dl> 
<dl> 
<dt>Other modules</dt> 
<dd>Modules which are parts of bigger distributions have not been included here except by accident.</dd>
</dl> <dl> 
<dt>App::JSON::Tools</dt> 
<dd>[Author: KABLAMO &lt;https://metacpan.org/author/KABLAMO&gt;; Date: &quot;2016-08-05&quot;; Version: 0.01] <p>Undocumented command-line tools for JSON.</p> </dd> 
<dt>App::JSONPretty</dt> 
<dd>[⭐ Author: MSTROUT &lt;https://metacpan.org/author/MSTROUT&gt;; Date: &quot;2011-02-02&quot;; Version: 1] <p>👎🐛 JSON prettification script. For whatever reason the script encapsulates the entirety of an old version of the &quot;JSON&quot; module dating from before &quot;JSON::PP&quot; was included in the Perl core.</p> <p>If you need this kind of script, there is something called json_xs which comes with &quot;JSON::XS&quot;, or equivalently cpanel_json_xs in the forked module &quot;Cpanel::JSON::XS&quot;.</p> </dd> 
<dt>ARGV::JSON</dt> 
<dd>[⭐ Author: MOTEMEN &lt;https://metacpan.org/author/MOTEMEN&gt;; Date: &quot;2013-12-18&quot;; Version: 0.01]</dd> 
<dt>Jasonify</dt> 
<dd>[Author: BOBK &lt;https://metacpan.org/author/BOBK&gt;; Date: &quot;2020-03-04&quot;; Version: &quot;v0.20.064&quot;]</dd> 
<dt>JS::JSON</dt> 
<dd>[Author: INGY &lt;https://metacpan.org/author/INGY&gt;; Date: &quot;2008-08-30&quot;; Version: 0.02] <p>👎 This is JavaScript code which was uploaded to CPAN. The original JavaScript is now obsolete since the thing it codes is included in all modern web browsers.</p> </dd> 
<dt>JSON::Eval</dt> 
<dd>[Author: TOBYINK &lt;https://metacpan.org/author/TOBYINK&gt;; Date: &quot;2019-10-27&quot;; Version: 0.002] <p>Eval Perl code found in JSON. This module enables one to encode and decode Perl scalar references and code references to JSON.</p> </dd> 
<dt>JSON::ize</dt> 
<dd>[⭐ Author: MAJENSEN &lt;https://metacpan.org/author/MAJENSEN&gt;; Date: &quot;2019-07-13&quot;; Version: 0.202]</dd> 
<dt>JSON::JSend</dt> 
<dd>[Author: HOEKIT &lt;https://metacpan.org/author/HOEKIT&gt;; Date: &quot;2016-04-23&quot;; Version: 0.02]</dd> 
<dt>JSON::Lines</dt> 
<dd>[⭐ Author: LNATION &lt;https://metacpan.org/author/LNATION&gt;; Date: &quot;2021-03-29&quot;; Version: 1.00] <p>&quot;JSON Lines is a convenient format for storing structured data that may be processed one record at a time.&quot;</p> </dd> 
<dt>JSON::Meth</dt> 
<dd>[⭐ Author: ZOFFIX &lt;https://metacpan.org/author/ZOFFIX&gt;; Date: &quot;2015-11-28&quot;; Version: 1.001007] <p>😕 Claims to be &quot;no nonsense JSON encoding/decoding as method calls on data&quot;. From the documentation:</p> </dd>
</dl> 
<p>Don't make me think and give me what I want! This module automatically figures out whether you want to encode a Perl data structure to JSON or decode a JSON string to a Perl data structure.</p> 
<dl> 
<dt>JSON::ON</dt> 
<dd>[Author: EWILHELM &lt;https://metacpan.org/author/EWILHELM&gt;; Date: &quot;2013-06-26&quot;; Version: &quot;v0.0.3&quot;] <p>JavaScript object notation object notator.</p> </dd> 
<dt>JSON::SL</dt> 
<dd>[⭐ Author: MNUNBERG &lt;https://metacpan.org/author/MNUNBERG&gt;; Date: &quot;2017-11-10&quot;; Version: &quot;v1.0.7&quot;]</dd> 
<dt>JSON::Streaming::Reader</dt> 
<dd>[⭐ Author: MART &lt;https://metacpan.org/author/MART&gt;; Date: &quot;2012-11-24&quot;; Version: 0.06]</dd> 
<dt>JSON::Streaming::Writer</dt> 
<dd>[Author: MART &lt;https://metacpan.org/author/MART&gt;; Date: &quot;2012-11-24&quot;; Version: 0.03]</dd> 
<dt>JSON::Util</dt> 
<dd>[Author: JKUTEJ &lt;https://metacpan.org/author/JKUTEJ&gt;; Date: &quot;2015-09-03&quot;; Version: 0.06] <p>Relies on JSON::MaybeXS and the author's other module IO::Any, so that you can put either a file name or a JSON string as the argument and it tries to work out which one you have given it. That is ingenious, but it seems that if you are a programmer who cannot distinguish whether your input string is a file name or JSON, you have a very serious problem.</p> </dd> 
<dt>JSON::XS::ByteString</dt> 
<dd>[⭐ Author: CINDY &lt;https://metacpan.org/author/CINDY&gt;; Date: &quot;2020-04-18&quot;; Version: 1.004] <p>😕 The README &lt;https://metacpan.org/source/CINDY/JSON-XS-ByteString-1.004/README&gt; claims it is a &quot;thin wrapper around JSON::XS&quot;, but it contains a complete implementation of JSON &lt;https://metacpan.org/source/CINDY/JSON-XS-ByteString-1.004/ByteString.xs&gt;, which seems to have partly been copy-pasted from the JSON::XS source code, but internally it doesn't make any reference to JSON::XS. The licence and copyright statement don't mention JSON::XS's original author at all so we're not sure if this is a fork, a wrapper, or a reimplementation.</p> <p>We haven't tried downloading this or installing it, but according to the documentation, this module encodes numbers with quotes around them, so &quot;{this =&gt; 2}&quot; turns into &quot;{&quot;this&quot;:&quot;2&quot;}&quot;.</p> </dd> 
<dt>JSON_minify</dt> 
<dd>[Author: RCOSCALI &lt;https://metacpan.org/author/RCOSCALI&gt;; Date: &quot;2021-01-24&quot;; Version: 1.1]</dd> 
<dt>Text::JSON::Nibble</dt> 
<dd>[Author: DAEMON &lt;https://metacpan.org/author/DAEMON&gt;; Date: &quot;2017-05-02&quot;; Version: 1.01] <p>Nibble complete JSON objects from buffers.</p> <p>This seems to be for extracting JSON from the midst of noise.</p> </dd>
</dl>  <h2>SCRIPT</h2>
<p>A script &quot;validjson&quot; is supplied with the module. This runs &quot;assert_valid_json&quot; on its inputs, so run it like this.</p>

<pre>     validjson *.json
</pre>
<p>The default behaviour is to just do nothing if the input is valid. For invalid input it prints what the problem is:</p>

<pre>    validjson ids.go 
    ids.go: JSON error at line 1, byte 1/7588: Unexpected character '/' parsing initial state: expecting whitespace: '\n', '\r', '\t', ' ' or start of string: '&quot;' or digit: '0-9' or minus: '-' or start of an array or object: '{', '[' or start of literal: 't', 'f', 'n'.
</pre>
<p>If you need confirmation, use its --verbose option:</p>

<pre>    validjson -v *.json
    atoms.json is valid JSON.
    ids.json is valid JSON.
    kanjidic.json is valid JSON.
    linedecomps.json is valid JSON.
    radkfile-radicals.json is valid JSON.
</pre> <h2>DEPENDENCIES</h2>
<dl> 
<dt>Carp</dt> 

</dl> <h2>EXPORTS</h2>
<p>The module exports nothing by default. Functions &quot;parse_json&quot;, &quot;parse_json_safe&quot;, &quot;read_json&quot;, &quot;valid_json&quot; and &quot;assert_valid_json&quot;, as well as the old function names &quot;validate_json&quot;, &quot;json_file_to_perl&quot;, and &quot;json_to_perl&quot;, can be exported on request.</p>
<p>All of the functions can be exported using the tag ':all':</p>

<pre>    use JSON::Parse ':all';
</pre> <h2>TESTING</h2> <h3>Internal testing code</h3>
<p>The module incorporates extensive testing related to the production of error messages and validation of input. Some of the testing code is supplied with the module in the <i>/t/</i> subdirectory of the distribution.</p>
<p>More extensive testing code is in the git repository. This is not supplied in the CPAN distribution. A script, <i>randomjson.pl</i> &lt;https://github.com/benkasminbullock/JSON-Parse/d04630086f6c92fea720cba4568faa0cbbdde5a6/randomjson.pl&gt;, generates a set number of bytes of random JSON and checks that the module's bytewise validation of input is correct. It does this by taking a valid fragment, then adding each possible byte from 0 to 255 to see whether the module correctly identifies it as valid or invalid at that point, then randomly picking one of the valid bytes and adding it to the fragment and continuing the process until a complete valid JSON input is formed. The module has undergone about a billion repetitions of this test.</p>
<p>This setup relies on a C file, <i>json-random-test.c</i> &lt;https://github.com/benkasminbullock/JSON-Parse/d04630086f6c92fea720cba4568faa0cbbdde5a6/json-random-test.c&gt;, which isn't in the CPAN distribution, and it also requires <i>Json3.xs</i> &lt;https://github.com/benkasminbullock/JSON-Parse/d04630086f6c92fea720cba4568faa0cbbdde5a6/Json3.xs&gt; to be edited to make the macro &quot;TESTRANDOM&quot; true (uncomment line 7 of the file). The testing code uses C setjmp/longjmp, so it's not guaranteed to work on all operating systems and is commented out for CPAN releases.</p>
<p>A pure C version called <i>random-test.c</i> &lt;https://github.com/benkasminbullock/JSON-Parse/d04630086f6c92fea720cba4568faa0cbbdde5a6/random-test.c&gt; also exists. This applies exactly the same tests, and requires no Perl at all.</p>
<p>If you're interested in testing your own JSON parser, the outputs generated by <i>randomjson.pl</i> &lt;https://github.com/benkasminbullock/JSON-Parse/d04630086f6c92fea720cba4568faa0cbbdde5a6/randomjson.pl&gt; are quite a good place to start. The default is to produce UTF-8 output, which looks pretty horrible since it tends to produce long strings of UTF-8 garbage. (This is because it chooses randomly from 256 bytes and the end-of-string marker &quot;&quot;&quot; has only a 1/256 chance of being chosen, so the strings tend to get long and messy). You can mess with the internals of JSON::Parse by setting MAXBYTE in <i>json-common.c</i> to 0x80, recompiling (you can ignore the compiler warnings), and running <i>randomjson.pl</i> again to get just ASCII random JSON things. This breaks the UTF-8 functionality of JSON::Parse, so please don't install that version.</p> <h3>JSON Parsing Test Suite</h3>
<p>JSON::Parse version 0.58 passes most of the JSON Parsing Test Suite, with the exception that JSON::Parse rejects various erroneous UTF-8 inputs, for example JSON::Parse will throw an error for non-character code points like Unicode U+FFFF and U+10FFFF. This parser only accepts valid UTF-8 as input. See &quot;UTF-8 only&quot;.</p>
<p>In our opinion it would be a disservice to users of this module to allow bytes containing useless fragments such as incomplete parts of surrogate pairs, or invalid characters, just because the JSON specification doesn't actually explicitly demand rejecting these kinds of garbage inputs. Please see the function &quot;daft_test&quot; in the file <i>xt/JPXT.pm</i> for exactly which of these elements of the test suite we do not comply with. We note that this comment from Douglas Crockford, the inventor of JSON, JSON parser &lt;https://github.com/douglascrockford/JSON-c/blob/master/utf8_decode.c#L38-L43&gt;, dated 2005, agrees with our opinion on this point.</p>
<p>JSON::Parse version 0.58 also introduced &quot;get_max_depth&quot; and &quot;set_max_depth&quot; to prevent the stack overflow errors caused by some very deeply nested inputs such as those of the JSON Parsing Test Suite.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Toby Inkster (TOBYINK) suggested some of the new function names which replaced the &quot;OLD INTERFACE&quot; names. Nicolas Immelman and Shlomi Fish (SHLOMIF) reported memory leaks which were fixed in 0.32 and 0.40. Github user kolmogorov42 reported a bug which led to 0.42. Github user SteveGlassman found an error in string copying for long strings, fixed in 0.57. Lars Dɪᴇᴄᴋᴏᴡ (DAXIM) pointed out problems with the JSON Parsing Test Suite which led to the addition of stack protection and &quot;set_max_depth&quot; and &quot;get_max_depth&quot; in 0.58.</p> <h2>AUTHOR</h2>
<p>Ben Bullock, &lt;bkb@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENCE</h2>
<p>This package and associated files are copyright (C) 2013-2022 Ben Bullock.</p>
<p>You can use, copy, modify and redistribute this package and associated files under the Perl Artistic Licence or the GNU General Public Licence.</p>
