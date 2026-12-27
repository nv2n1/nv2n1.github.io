---
title: "dict(3)"
name: "dict"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dict/"
description: "dict – Manipulate dictionaries"
---

<p>dict – Manipulate dictionaries</p> <h2>SYNOPSIS</h2>
<p>dict option arg ?arg ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Performs one of several operations on dictionary values or variables containing dictionary values (see the <b>DICTIONARY VALUES</b> section below for a description), depending on <i>option</i>. The legal <i>option</i>s (which may be abbreviated) are:</p>
<dl> 
<dt><b>dict append </b><i>dictionaryVariable key </i>?<i>string ...</i>?</dt> 
<dd>This appends the given string (or strings) to the value that the given key maps to in the dictionary value contained in the given variable, writing the resulting dictionary value back to that variable. Non-existent keys are treated as if they map to an empty string. The updated dictionary value is returned.</dd> 
<dt><b>dict create </b>?<i>key value ...</i>?</dt> 
<dd>Return a new dictionary that contains each of the key/value mappings listed as arguments (keys and values alternating, with each key being followed by its associated value.)</dd> 
<dt><b>dict exists </b><i>dictionaryValue key </i>?<i>key ...</i>?</dt> 
<dd>This returns a boolean value indicating whether the given key (or path of keys through a set of nested dictionaries) exists in the given dictionary value. This returns a true value exactly when <b>dict</b> <b>get</b> on that path will succeed.</dd> 
<dt><b>dict filter </b><i>dictionaryValue filterType arg </i>?<i>arg ...</i>?</dt> 
<dd>This takes a dictionary value and returns a new dictionary that contains just those key/value pairs that match the specified filter type (which may be abbreviated.) Supported filter types are:</dd>
</dl> <dl> 
<dt><b>dict filter </b><i>dictionaryValue </i><b>key</b> ?<i>globPattern ...</i>?</dt> 
<dd>The key rule only matches those key/value pairs whose keys match any of the given patterns (in the style of <b>string match</b>.)</dd> 
<dt><b>dict filter </b><i>dictionaryValue </i><b>script {</b><i>keyVariable valueVariable</i><b>} </b><i>script</i></dt> 
<dd>The script rule tests for matching by assigning the key to the <i>keyVariable</i> and the value to the <i>valueVariable</i>, and then evaluating the given script which should result in a boolean value (with the key/value pair only being included in the result of the <b>dict</b> <b>filter</b> when a true value is returned.) Note that the first argument after the rule selection word is a two-element list. If the <i>script</i> returns with a condition of <b>TCL_BREAK</b>, no further key/value pairs are considered for inclusion in the resulting dictionary, and a condition of <b>TCL_CONTINUE</b> is equivalent to a false result. The key/value pairs are tested in the order in which the keys were inserted into the dictionary.</dd> 
<dt><b>dict filter </b><i>dictionaryValue </i><b>value </b>?<i>globPattern ...</i>?</dt> 
<dd>The value rule only matches those key/value pairs whose values match any of the given patterns (in the style of <b>string match</b>.)</dd>
</dl> <dl> 
<dt><b>dict for {</b><i>keyVariable valueVariable</i><b>} </b><i>dictionaryValue body</i></dt> 
<dd>This command takes three arguments, the first a two-element list of variable names (for the key and value respectively of each mapping in the dictionary), the second the dictionary value to iterate across, and the third a script to be evaluated for each mapping with the key and value variables set appropriately (in the manner of <b>foreach</b>.) The result of the command is an empty string. If any evaluation of the body generates a <b>TCL_BREAK</b> result, no further pairs from the dictionary will be iterated over and the <b>dict for</b> command will terminate successfully immediately. If any evaluation of the body generates a <b>TCL_CONTINUE</b> result, this shall be treated exactly like a normal <b>TCL_OK</b> result. The order of iteration is the order in which the keys were inserted into the dictionary.</dd> 
<dt><b>dict get </b><i>dictionaryValue </i>?<i>key ...</i>?</dt> 
<dd>Given a dictionary value (first argument) and a key (second argument), this will retrieve the value for that key. Where several keys are supplied, the behaviour of the command shall be as if the result of <b>dict get $dictVal $key</b> was passed as the first argument to <b>dict get</b> with the remaining arguments as second (and possibly subsequent) arguments. This facilitates lookups in nested dictionaries. For example, the following two commands are equivalent:</dd>
</dl>  <pre>dict get $dict foo bar spong
dict get [dict get [dict get $dict foo] bar] spong</pre> <p>If no keys are provided, <b>dict get</b> will return a list containing pairs of elements in a manner similar to <b>array get</b>. That is, the first element of each pair would be the key and the second element would be the value for that key.</p>
<p>It is an error to attempt to retrieve a value for a key that is not present in the dictionary.</p> <dl> 
<dt><b>dict incr </b><i>dictionaryVariable key </i>?<i>increment</i>?</dt> 
<dd>This adds the given increment value (an integer that defaults to 1 if not specified) to the value that the given key maps to in the dictionary value contained in the given variable, writing the resulting dictionary value back to that variable. Non-existent keys are treated as if they map to 0. It is an error to increment a value for an existing key if that value is not an integer. The updated dictionary value is returned.</dd> 
<dt><b>dict info </b><i>dictionaryValue</i></dt> 
<dd>This returns information (intended for display to people) about the given dictionary though the format of this data is dependent on the implementation of the dictionary. For dictionaries that are implemented by hash tables, it is expected that this will return the string produced by <b>Tcl_HashStats</b>, similar to <b>array statistics</b>.</dd> 
<dt><b>dict keys </b><i>dictionaryValue </i>?<i>globPattern</i>?</dt> 
<dd>Return a list of all keys in the given dictionary value. If a pattern is supplied, only those keys that match it (according to the rules of <b>string match</b>) will be returned. The returned keys will be in the order that they were inserted into the dictionary.</dd> 
<dt><b>dict lappend </b><i>dictionaryVariable key </i>?<i>value ...</i>?</dt> 
<dd>This appends the given items to the list value that the given key maps to in the dictionary value contained in the given variable, writing the resulting dictionary value back to that variable. Non-existent keys are treated as if they map to an empty list, and it is legal for there to be no items to append to the list. It is an error for the value that the key maps to to not be representable as a list. The updated dictionary value is returned.</dd> 
<dt><b>dict map </b>{<i>keyVariable valueVariable</i>} <i>dictionaryValue body</i></dt> 
<dd>This command applies a transformation to each element of a dictionary, returning a new dictionary. It takes three arguments: the first is a two-element list of variable names (for the key and value respectively of each mapping in the dictionary), the second the dictionary value to iterate across, and the third a script to be evaluated for each mapping with the key and value variables set appropriately (in the manner of <b>lmap</b>). In an iteration where the evaluated script completes normally (<b>TCL_OK</b>, as opposed to an <b>error</b>, etc.) the result of the script is put into an accumulator dictionary using the key that is the current contents of the <i>keyVariable</i> variable at that point. The result of the <b>dict map</b> command is the accumulator dictionary after all keys have been iterated over.</dd>
</dl> <p>If the evaluation of the body for any particular step generates a <b>break</b>, no further pairs from the dictionary will be iterated over and the <b>dict</b> <b>map</b> command will terminate successfully immediately. If the evaluation of the body for a particular step generates a <b>continue</b> result, the current iteration is aborted and the accumulator dictionary is not modified. The order of iteration is the natural order of the dictionary (typically the order in which the keys were added to the dictionary; the order is the same as that used in <b>dict for</b>).</p> <dl> 
<dt><b>dict merge </b>?<i>dictionaryValue ...</i>?</dt> 
<dd>Return a dictionary that contains the contents of each of the <i>dictionaryValue</i> arguments. Where two (or more) dictionaries contain a mapping for the same key, the resulting dictionary maps that key to the value according to the last dictionary on the command line containing a mapping for that key.</dd> 
<dt><b>dict remove </b><i>dictionaryValue </i>?<i>key ...</i>?</dt> 
<dd>Return a new dictionary that is a copy of an old one passed in as first argument except without mappings for each of the keys listed. It is legal for there to be no keys to remove, and it also legal for any of the keys to be removed to not be present in the input dictionary in the first place.</dd> 
<dt><b>dict replace </b><i>dictionaryValue </i>?<i>key value ...</i>?</dt> 
<dd>Return a new dictionary that is a copy of an old one passed in as first argument except with some values different or some extra key/value pairs added. It is legal for this command to be called with no key/value pairs, but illegal for this command to be called with a key but no value.</dd> 
<dt><b>dict set </b><i>dictionaryVariable key </i>?<i>key ...</i>? <i>value</i></dt> 
<dd>This operation takes the name of a variable containing a dictionary value and places an updated dictionary value in that variable containing a mapping from the given key to the given value. When multiple keys are present, this operation creates or updates a chain of nested dictionaries. The updated dictionary value is returned.</dd> 
<dt><b>dict size </b><i>dictionaryValue</i></dt> 
<dd>Return the number of key/value mappings in the given dictionary value.</dd> 
<dt><b>dict unset </b><i>dictionaryVariable key </i>?<i>key ...</i>?</dt> 
<dd>This operation (the companion to <b>dict set</b>) takes the name of a variable containing a dictionary value and places an updated dictionary value in that variable that does not contain a mapping for the given key. Where multiple keys are present, this describes a path through nested dictionaries to the mapping to remove. At least one key must be specified, but the last key on the key-path need not exist. All other components on the path must exist. The updated dictionary value is returned.</dd> 
<dt><b>dict update </b><i>dictionaryVariable key varName </i>?<i>key varName ...</i>? <i>body</i></dt> 
<dd>Execute the Tcl script in <i>body</i> with the value for each <i>key</i> (as found by reading the dictionary value in <i>dictionaryVariable</i>) mapped to the variable <i>varName</i>. There may be multiple <i>key</i>/<i>varName</i> pairs. If a <i>key</i> does not have a mapping, that corresponds to an unset <i>varName</i>. When <i>body</i> terminates, any changes made to the <i>varName</i>s is reflected back to the dictionary within <i>dictionaryVariable</i> (unless <i>dictionaryVariable</i> itself becomes unreadable, when all updates are silently discarded), even if the result of <i>body</i> is an error or some other kind of exceptional exit. The result of <b>dict</b> <b>update</b> is (unless some kind of error occurs) the result of the evaluation of <i>body</i>.</dd>
</dl> <p>Each <i>varName</i> is mapped in the scope enclosing the <b>dict update</b>; it is recommended that this command only be used in a local scope (<b>proc</b>edure, lambda term for <b>apply</b>, or method). Because of this, the variables set by <b>dict update</b> will continue to exist after the command finishes (unless explicitly <b>unset</b>). Note that the mapping of values to variables does not use traces; changes to the <i>dictionaryVariable</i>'s contents only happen when <i>body</i> terminates.</p> <dl> 
<dt><b>dict values </b><i>dictionaryValue </i>?<i>globPattern</i>?</dt> 
<dd>Return a list of all values in the given dictionary value. If a pattern is supplied, only those values that match it (according to the rules of <b>string match</b>) will be returned. The returned values will be in the order of that the keys associated with those values were inserted into the dictionary.</dd> 
<dt><b>dict with </b><i>dictionaryVariable </i>?<i>key ...</i>? <i>body</i></dt> 
<dd>Execute the Tcl script in <i>body</i> with the value for each key in <i>dictionaryVariable</i> mapped (in a manner similarly to <b>dict</b> <b>update</b>) to a variable with the same name. Where one or more <i>key</i>s are available, these indicate a chain of nested dictionaries, with the innermost dictionary being the one opened out for the execution of <i>body</i>. As with <b>dict update</b>, making <i>dictionaryVariable</i> unreadable will make the updates to the dictionary be discarded, and this also happens if the contents of <i>dictionaryVariable</i> are adjusted so that the chain of dictionaries no longer exists. The result of <b>dict with</b> is (unless some kind of error occurs) the result of the evaluation of <i>body</i>.</dd>
</dl> <p>The variables are mapped in the scope enclosing the <b>dict with</b>; it is recommended that this command only be used in a local scope (<b>proc</b>edure, lambda term for <b>apply</b>, or method). Because of this, the variables set by <b>dict with</b> will continue to exist after the command finishes (unless explicitly <b>unset</b>). Note that the mapping of values to variables does not use traces; changes to the <i>dictionaryVariable</i>'s contents only happen when <i>body</i> terminates.</p>
<p>If the <i>dictionaryVariable</i> contains a value that is not a dictionary at the point when the <i>body</i> terminates (which can easily happen if the name is the same as any of the keys in dictionary) then an error occurs at that point. This command is thus not recommended for use when the keys in the dictionary are expected to clash with the <i>dictionaryVariable</i> name itself. Where the contained key does map to a dictionary, the net effect is to combine that inner dictionary into the outer dictionary; see the <b>EXAMPLES</b> below for an illustration of this.</p> <h2>DICTIONARY VALUES</h2>
<p>Dictionaries are values that contain an efficient, order-preserving mapping from arbitrary keys to arbitrary values. Each key in the dictionary maps to a single value. They have a textual format that is exactly that of any list with an even number of elements, with each mapping in the dictionary being represented as two items in the list. When a command takes a dictionary and produces a new dictionary based on it (either returning it or writing it back into the variable that the starting dictionary was read from) the new dictionary will have the same order of keys, modulo any deleted keys and with new keys added on to the end. When a string is interpreted as a dictionary and it would otherwise have duplicate keys, only the last value for a particular key is used; the others are ignored, meaning that, “apple banana” and “apple carrot apple banana” are equivalent dictionaries (with different string representations).</p>
<p>Operations that derive a new dictionary from an old one (e.g., updates like <b>dict set</b> and <b>dict unset</b>) preserve the order of keys in the dictionary. The exceptions to this are for any new keys they add, which are appended to the sequence, and any keys that are removed, which are excised from the order.</p> <h2>EXAMPLES</h2>
<p>Basic dictionary usage:</p>
 <pre># Make a dictionary to map extensions to descriptions
set filetypes [<b>dict create</b> .txt &quot;Text File&quot; .tcl &quot;Tcl File&quot;]
# Add/update the dictionary
<b>dict set</b> filetypes .tcl &quot;Tcl Script&quot;
<b>dict set</b> filetypes .tm  &quot;Tcl Module&quot;
<b>dict set</b> filetypes .gif &quot;GIF Image&quot;
<b>dict set</b> filetypes .png &quot;PNG Image&quot;
# Simple read from the dictionary
set ext &quot;.tcl&quot;
set desc [<b>dict get</b> $filetypes $ext]
puts &quot;$ext is for a $desc&quot;
# Somewhat more complex, with existence test
foreach filename [glob *] {
    set ext [file extension $filename]
    if {[<b>dict exists</b> $filetypes $ext]} {
        puts &quot;$filename is a [<b>dict get</b> $filetypes $ext]&quot;
    }
}</pre> <p>Constructing and using nested dictionaries:</p>
 <pre># Data for one employee
<b>dict set</b> employeeInfo 12345-A forenames &quot;Joe&quot;
<b>dict set</b> employeeInfo 12345-A surname   &quot;Schmoe&quot;
<b>dict set</b> employeeInfo 12345-A street &quot;147 Short Street&quot;
<b>dict set</b> employeeInfo 12345-A city   &quot;Springfield&quot;
<b>dict set</b> employeeInfo 12345-A phone  &quot;555-1234&quot;
# Data for another employee
<b>dict set</b> employeeInfo 98372-J forenames &quot;Anne&quot;
<b>dict set</b> employeeInfo 98372-J surname   &quot;Other&quot;
<b>dict set</b> employeeInfo 98372-J street &quot;32995 Oakdale Way&quot;
<b>dict set</b> employeeInfo 98372-J city   &quot;Springfield&quot;
<b>dict set</b> employeeInfo 98372-J phone  &quot;555-8765&quot;
# The above data probably ought to come from a database...
# Print out some employee info
set i 0
puts &quot;There are [<b>dict size</b> $employeeInfo] employees&quot;
<b>dict for</b> {id info} $employeeInfo {
    puts &quot;Employee #[incr i]: $id&quot;
    <b>dict with</b> info {
        puts &quot;   Name: $forenames $surname&quot;
        puts &quot;   Address: $street, $city&quot;
        puts &quot;   Telephone: $phone&quot;
    }
}
# Another way to iterate and pick out names...
foreach id [<b>dict keys</b> $employeeInfo] {
    puts &quot;Hello, [<b>dict get</b> $employeeInfo $id forenames]!&quot;
}</pre> <p>A localizable version of <b>string toupper</b>:</p>
 <pre># Set up the basic C locale
set capital [<b>dict create</b> C [<b>dict create</b>]]
foreach c [split {abcdefghijklmnopqrstuvwxyz} &quot;&quot;] {
    <b>dict set</b> capital C $c [string toupper $c]
}
# English locales can luckily share the &quot;C&quot; locale
<b>dict set</b> capital en [<b>dict get</b> $capital C]
<b>dict set</b> capital en_US [<b>dict get</b> $capital C]
<b>dict set</b> capital en_GB [<b>dict get</b> $capital C]
# ... and so on for other supported languages ...
# Now get the mapping for the current locale and use it.
set upperCaseMap [<b>dict get</b> $capital $env(LANG)]
set upperCase [string map $upperCaseMap $string]</pre> <p>Showing the detail of <b>dict with</b>:</p>
 <pre>proc sumDictionary {varName} {
    upvar 1 $varName vbl
    foreach key [<b>dict keys</b> $vbl] {
        # Manufacture an entry in the subdictionary
        <b>dict set</b> vbl $key total 0
        # Add the values and remove the old
        <b>dict with</b> vbl $key {
            set total [expr {$x + $y + $z}]
            unset x y z
        }
    }
    puts &quot;last total was $total, for key $key&quot;
}
set myDict {
    a {x 1 y 2 z 3}
    b {x 6 y 5 z 4}
}
sumDictionary myDict
#    prints: <i>last total was 15, for key b</i>
puts &quot;dictionary is now \&quot;$myDict\&quot;&quot;
#    prints: <i>dictionary is now &quot;a {total 6} b {total 15}&quot;</i></pre> <p>When <b>dict with</b> is used with a key that clashes with the name of the dictionary variable:</p>
 <pre>set foo {foo {a b} bar 2 baz 3}
<b>dict with</b> foo {}
puts $foo
#    prints: <i>a b foo {a b} bar 2 baz 3</i></pre> <h2>SEE ALSO</h2>
<p>append(3tcl), array(3tcl), foreach(3tcl), incr(3tcl), list(3tcl), lappend(3tcl), lmap(3tcl), set(3tcl)</p> <h2>KEYWORDS</h2>
<p>dictionary, create, update, lookup, iterate, filter, map</p>
