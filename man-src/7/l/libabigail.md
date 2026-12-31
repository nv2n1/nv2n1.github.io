---
title: "libabigail(7)"
name: "libabigail"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libabigail/"
description: "libabigail – Library to analyze and compare ELF ABIs"
---

<p>libabigail – Library to analyze and compare ELF ABIs</p> <h2>OVERVIEW OF THE ABIGAIL FRAMEWORK</h2>
<p><b>ABIGAIL</b> stands for the Application Binary Interface Generic Analysis and Instrumentation Library.</p>
<p>It’s a framework which aims at helping developers and software distributors to spot some ABI-related issues like interface incompatibility in ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; shared libraries by performing a static analysis of the ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; binaries at hand.</p>
<p>The type of interface incompatibilities that <b>Abigail</b> focuses on is related to changes on the exported ELF functions and variables symbols, as well as layout and size changes of data types of the functions and variables exported by shared libraries.</p>
<p>In other words, if the return type of a function exported by a shared library changes in an incompatible way from one version of a given shared library to another, we want <b>Abigail</b> to help people catch that.</p>
<p>In more concrete terms, the Abigail framwork provides a shared library named <b>libabigail</b> which exposes an API to parse a shared library in ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; format (accompanied with its associated debug information in DWARF &lt;http://www.dwarfstd.org&gt; format) build an internal representation of all the functions and variables it exports, along with their types. <b>Libabigail</b> also builds an internal representation of the ELF symbols &lt;https://blogs.oracle.com/ali/entry/inside_elf_symbol_tables&gt; of these functions and variables. That information about these exported functions and variables is roughly what we consider as being the ABI of the shared library, at least, in the scope of <b>Libabigail</b>.</p>
<p>Aside of this internal representation, <b>libabigail</b> provides facilities to perform deep comparisons of two ABIs. That is, it can compare the types of two sets of functions or variables and represents the result in a way that allows it to emit textual reports about the differences.</p>
<p>This allows us to write tools like abidiff that can compare the ABI of two shared libraries and represent the result in a meaningful enough way to help us spot ABI incompatibilities. There are several other tools that are built using the <b>Abigail</b> framwork.</p> <h2>CONCEPTS</h2> <h3>ABI artifacts</h3>
<p>An ABI artifact is a relevant part of the ABI of a shared library or program. Examples of ABI artifacts are exported types, variables, functions, or ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols exported by a shared library.</p>
<p>The set of ABI artifacts for a binary is called an ABI Corpus.</p>
<p>Scalar types have a name, a size and other scalar properties.</p>
<p>An aggregate type is generally constituted of sub-types.</p>
<p>For instance, class or union types are a kind of aggregate type. They have a name, a size and members. Each member can be either</p> <ul> <li>a data member with a type representing a sub-type of the aggregate type, an offset and a name</li> <li>or a function with a type representing another sub-type of the aggregate type and a name. Some (virtual) member functions might have an offset as well.</li>
</ul>
<p>Another example of aggregate type is a function type, which is the union of the return type and parameter types of the function.</p>
<p>Functions and variables are declarations that have a name and a type. They are both associated with an ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbol.</p> <h3>ABI changes</h3>
<p>Libabigail represents and analyzes changes of types, functions, variables and ELF symbols.</p>
<p>Those different kinds of ABI artifact changes are categorized depending on the impact they have on ABI compatibility.</p>
<p>ABI artifact changes are reported by tools like abidiff and abipkgdiff in textual diff reports organized around the different kinds of changes listed below.</p>
<p>Please note that users can instruct the tools to avoid emitting reports about certain changes. This is done via suppression specifications.</p> <h3>Harmless changes</h3>
<p>A change in the diff report is considered harmless if it <i>does not</i> cause any ABI compatibility issue. That is, it does not prevent an application dynamically linked against a given version of a library to keep working with the changed subsequent versions of the same library.</p>
<p>By default, abidiff and abipkgdiff filters harmless changes from the diff report.</p> <h3>Harmful changes</h3>
<p>An ABI change is considered harmful if it <i>might</i> cause ABI compatibility issues. That is, it might prevent an application dynamically linked against a given version of a library to keep working with the changed subsequent versions of the same library.</p>
<p>Said otherwise, a harmful change is a change that is not harmless.</p>
<p>A harmful change absolutely needs to be reviewed by a human being to know if it actually causes an ABI compatibility issue.</p>
<p>By default, abidiff shows harmful changes for functions and global variables.</p>
<p>If the tool emits at least one harmful change then the bit ABIDIFF_ABI_CHANGE of the bit-field returned in the exit code is set to 1.</p> <h3>Incompatible changes</h3>
<p>An incompatible change is a harmful change that causes ABI incompatibilities issues. In the colloquial language of programmers, such a change is said to <i>break ABI</i>.</p>
<p>If the abidiff or abipkgdiff tool emits at least one incompatible change then the bits ABIDIFF_ABI_INCOMPATIBLE_CHANGE and ABIDIFF_ABI_CHANGE of the bit-field returned in the exit code are set to 1.</p>
<p>Changes recognized as ABI incompatible are the following:</p> <ul> <li>SONAME change of shared library</li> <li>change of the architecture of a binary</li> <li>remove of exported function or global variable ELF symbols (not necessarily described by debug information)</li> <li>removal of exported functions or global variables that are described by debug information.</li> <li>any incompatible change to the layout of the type which is used as a type of a global variable or a return or parameter type of a function. That incompatible layout type change might be:</li>
</ul> <ul> <li>a modification to the size of the type</li> <li>or the removal of a data member</li> <li>or a modification of a data member offset</li> <li>or an incompatible change to a sub-type of the type</li>
</ul>
<p>Please note that if a type is used neither as a type of a global variable nor as a return or parameter type of a function, then abidiff (or abipkgdiff) will not consider an incompatible change of this type as an incompatible ABI change. That change will just be considered as harmful. The ABIDIFF_ABI_CHANGE bit of the bit-field returned in the exit code is set to 1, meaning that the change requires a human review. This is a current limitation of the libabigail analysis framework that might be addressed in future refinements.</p><h3>Suppression specifications</h3> <h3>Definition</h3>
<p>A suppression specification file is a way for a user to instruct abidiff, abipkgdiff or any other relevant libabigail tool to avoid emitting reports for changes involving certain ABI artifacts.</p>
<p>It contains directives (or specifications) that describe the set of ABI artifacts to avoid emitting change reports about.</p> <h3>Introductory examples</h3>
<p>Its syntax is based on a simplified and customized form of Ini File Syntax &lt;http://en.wikipedia.org/wiki/INI_file&gt;. For instance, to specify that change reports on a type named FooPrivateType should be suppressed, one could write this suppression specification:</p> 
<pre>[suppress_type]
  name = FooPrivateType
</pre>
<p>If we want to ensure that only change reports about structures named FooPrivateType should be suppressed, we could write:</p> 
<pre>[suppress_type]
  type_kind = struct
  name = FooPrivateType
</pre>
<p>But we could also want to suppress change reports avoid typedefs named FooPrivateType. In that case we would write:</p> 
<pre>[suppress_type]
  type_kind = typedef
  name = FooPrivateType
</pre>
<p>Or, we could want to suppress change reports about all struct which names end with the string “PrivateType”:</p> 
<pre>[suppress_type]
  type_kind = struct
  name_regexp = ^.*PrivateType
</pre>
<p>Let’s now look at the generic syntax of suppression specification files.</p> <h3>Syntax</h3> <h3>Properties</h3>
<p>More generally, the format of suppression lists is organized around the concept of <i>property</i>. Every property has a name and a value, delimited by the <b>=</b> sign. E.g:</p> 
<pre>name = value
</pre>
<p>Leading and trailing white spaces are ignored around property names and values.</p> <h3>Regular expressions</h3>
<p>The value of some properties might be a regular expression. In that case, they must comply with the syntax of extended POSIX regular expressions &lt;http://www.gnu.org/software/findutils/manual/html_node/find_html/posix_002dextended-regular-expression-syntax.html#posix_002dextended-regular-expression-syntax&gt;. Note that Libabigail uses the regular expression engine of the GNU C Library &lt;http://www.gnu.org/software/libc&gt;.</p> <h3>Escaping a character in a regular expression</h3>
<p>When trying to match a string that contains a <b>*</b> character, like in the pointer type <b>int*</b>, one must be careful to notice that the character <b>*</b> is a special character in the extended POSIX regular expression syntax. And that character must be escaped for the regular expression engine. Thus the regular expression that would match the string <b>int*</b> in a suppression file should be</p> 
<pre>int\\*
</pre>
<p>Wait; but then why the two <b>\</b> characters? Well, because the <b>\</b> character is a special character in the Ini File Syntax &lt;http://en.wikipedia.org/wiki/INI_file&gt; used for specifying suppressions. So it must be escaped as well, so that the Ini File parser leaves a <b>\</b> character intact in the data stream that is handed to the regular expression engine. Hence the <b>\\</b> targeted at the Ini File parser.</p>
<p>So, in short, to escape a character in a regular expression, always prefix the character with the <b>\\</b> sequence.</p> <h3>Modus operandi</h3>
<p>Suppression specifications can be applied at two different points of the processing pipeline of libabigail.</p>
<p>In the default operating mode called “late suppression mode”, suppression specifications are applied to the result of comparing the in-memory internal representations of two ABIs. In this mode, if an ABI artifact matches a suppression specification, its changes are not mentioned in the ABI change report. The internal representation of the “suppressed” changed ABI artifact is still present in memory; it is just not mentioned in the ABI change report. The change report can still mention statistics about the number of changed ABI artifacts that were suppressed.</p>
<p>This is the default mode of interpretation of suppression specifications for most tools including abidiff and abidw.</p>
<p>There is another operating mode called the “early suppression mode” where suppression specifications are applied during the construction of the in-memory internal representation of a given ABI. In that mode, if an ABI artifact matches a suppression specification, no in-memory internal representation is built for it. As a result, no change about the matched ABI artifact is going to be mentioned in the ABI change report and no statistic about the number of suppressed ABI changes is available. Also, please note that because suppressed ABI artifacts are removed from the in-memory internal representation in this mode, the amount of memory used by the internal representation is potentially smaller than the memory consumption in the late suppression mode.</p>
<p>Please note that this mode suppresses data from the internal representation constructed by libabigail and thus can lead to unintended and surprising consequences. Consequently this mode has to be set explicitly by users either by using the drop property in a suppression specification or by using a special tool command line option like abidw –force-early-suppression.</p> <h3>Sections</h3>
<p>Properties are then grouped into arbitrarily named sections that shall not be nested. The name of the section is on a line by itself and is surrounded by square brackets, i.e:</p> 
<pre>[section_name]
property1_name = property1_value
property2_name = property2_value
</pre>
<p>A section might or might not have properties. Sections that expect to have properties and which are found nonetheless empty are just ignored. Properties that are not recognized by the reader are ignored as well.</p> <h3>Section names</h3>
<p>Each different section can be thought of as being a directive to suppress ABI change reports for a particular kind of ABI artifact.</p> <h3><b>[suppress_file]</b></h3>
<p>This directive prevents a given tool from loading a file (binary or abixml file) if its file name or other properties match certain properties. Thus, if the tool is meant to compare the ABIs of two files, and if the directive prevents it from loading either one of the files, then no comparison is performed.</p>
<p>Note that for the <b>[suppress_file]</b> directive to work, at least one of the following properties must be provided:</p> <p><b>file_name_regexp</b>, <b>file_name_not_regexp</b>, <b>soname_regexp</b>, <b>soname_not_regexp</b>.</p><p>If none of the above properties are provided, then the <b>[suppress_file]</b> directive is simply ignored.</p>
<p>The potential properties of this sections are listed below:</p> <dl> 
<dt>•</dt> 
<dd><b>file_name_not_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>file_name_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Prevents the system from loading the file which name does not match the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>file_name_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>file_name_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Prevents the system from loading the file which name matches the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>label</b></dd>
</dl><p>Usage:</p>
<p><b>label</b> <b>=</b> &lt;some-value&gt;</p><p>Define a label for the section. A label is just an informative string that might be used by the tool to refer to a type suppression in error messages. There can also be some special label names that make the suppression system behave a certain way.</p>
<dl> 
<dt>•</dt> 
<dd><b>soname_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>soname_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Prevents the system from loading the file which contains a SONAME property that matches the regular expression of this property. Note that this property also works on an abixml file if it contains a SONAME property.</p>
<dl> 
<dt>•</dt> 
<dd><b>soname_not_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>soname_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Prevents the system from loading the file which contains a SONAME property that does <i>NOT</i> match the regular expression of this property. Note that this property also works on an abixml file if it contains a SONAME property.</p><h3><b>[suppress_type]</b></h3>
<p>This directive suppresses report messages about a type change.</p>
<p>Note that for the <b>[suppress_type]</b> directive to work, at least one of the following properties must be provided:</p> <p><b>file_name_regexp</b>, <b>file_name_not_regexp</b>, <b>soname_regexp</b>, <b>soname_not_regexp</b>, <b>name</b>, <b>name_regexp</b>, <b>name_not_regexp</b>, <b>source_location_not_in</b>, <b>source_location_not_regexp</b>, <b>type_kind</b>.</p><p>If none of the above properties are provided, then the <b>[suppress_type]</b> directive is simply ignored.</p>
<p>The potential properties of this sections are listed below:</p> <dl> 
<dt>•</dt> 
<dd><b>accessed_through</b></dd>
</dl><p>Usage:</p>
<p><b>accessed_through</b> <b>=</b> &lt;some-predefined-values&gt;</p><p>Suppress change reports involving a type which is referred to either directly or through a pointer or a reference. The potential values of this property are the predefined keywords below:</p> <dl> 
<dt>•</dt> 
<dd><b>direct</b> <p>So if the <b>[suppress_type]</b> contains the property description:</p> </dd>
</dl> 
<pre>accessed_through = direct
</pre>
<p>then changes about a type that is referred-to directly (i.e, not through a pointer or a reference) are going to be suppressed.</p>
<ul> <li><b>pointer</b> <p>If the <b>accessed_through</b> property is set to the value <b>pointer</b> then changes about a type that is referred-to through a pointer are going to be suppressed.</p> </li> <li><b>reference</b> <p>If the <b>accessed_through</b> property is set to the value <b>reference</b> then changes about a type that is referred-to through a reference are going to be suppressed.</p> </li> <li><b>reference-or-pointer</b> <p>If the <b>accessed_through</b> property is set to the value <b>reference-or-pointer</b> then changes about a type that is referred-to through either a reference or a pointer are going to be suppressed.</p> </li>
</ul>
<p>For an extensive example of how to use this property, please check out the example below about suppressing change reports about types accessed either directly or through pointers.</p>
<dl> 
<dt>•</dt> 
<dd><b>changed_enumerators</b> <p>Usage:</p> </dd>
</dl> <p><b>changed_enumerators</b> <b>=</b> &lt;list-of-enumerators&gt;</p><p>Suppresses change reports involving changes in the value of enumerators of a given enum type. This property is applied if the <b>type_kind</b> property is set to the value <b>enum</b>, at least. The value of the <b>changed_enumerators</b> is a comma-separated list of the enumerators that the user expects to change. For instance:</p> 
<pre>changed_enumerators = LAST_ENUMERATORS0, LAST_ENUMERATOR1
</pre>
<dl> 
<dt>•</dt> 
<dd><b>changed_enumerators_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>changed_enumerators_regexp</b> <b>=</b> &lt;list-of-enumerator-regular-expressions&gt;</p><p>Suppresses change reports involving changes in the value of enumerators of a given enum type. This property is applied if the <b>type_kind</b> property is set to the value <b>enum</b>, at least. The value of the <b>changed_enumerators_regexp</b> property is a comma-separated list of regular expressions that should match the names of the enumerators that the user expects to change. For instance:</p> 
<pre>changed_enumerators_regexp = .*_MAX$, .*_LAST$, .*_NUM$, .*_NBITS$
</pre>
<p>In the example above, change reports to any enumerator which name ends with _MAX, _LAST, _NUM or _NBITS will be suppressed.</p>
<p>Note that for this property to be applied to changes to an enum type, the size of the enum type must <i>NOT</i> have changed.</p><dl> 
<dt>•</dt> 
<dd><b>drop</b></dd>
</dl><p>Usage:</p>
<p><b>drop</b> <b>=</b> yes | no</p><p>If a type is matched by a suppression specification which contains the “drop” property set to “yes” (or to “true”) then the type is not even going to be represented in the internal representation of the ABI being analyzed. This property makes its enclosing suppression specification to be applied in the early suppression specification mode. The net effect is that it potentially reduces the amount of memory used to represent the ABI being analyzed.</p>
<p>Please note that for <b>struct</b>, <b>class</b> or <b>enum</b> types matching a suppression specification with this property having a value set to “yes” (or to “true”), if the specification also has a <b>label</b> property with a value set to <b>libabigail::OPAQUE_TYPE_LABEL</b>, then the type is transformed into an opaque type, rather than being just dropped on the floor. That also reduces the amount of memory used to represent the ABI being analyzed, but with potentially less disruption in the resulting ABI representation.</p>
<p>Please note that for this property to be effective, the enclosing suppression specification must have at least one of the following properties specified: <b>name_regexp</b>, <b>name</b>, <b>name_regexp</b>, <b>source_location_not_in</b> or <b>source_location_not_regexp</b>.</p>
<dl> 
<dt>•</dt> 
<dd><b>file_name_not_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>file_name_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports about ABI artifacts that are defined in a binary file which name does not match the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>file_name_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>file_name_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports about ABI artifacts that are defined in a binary file which name matches the regular expression specified as value of this property.</p><dl> 
<dt>•</dt> 
<dd><b>has_data_member</b> <p>Usage:</p> </dd>
</dl> <p><b>has_data_member</b> <b>=</b> &lt;<b>list-of-data-member-names</b>&gt;</p><p>Suppresses change reports involving a type which contains data members whose names are provided in the list value of this property.</p>
<p>A usage examples of this property would be:</p> 
<pre>has_data_member = {private_data_member0, private_data_member1}
</pre>
<p>The property above would match any type which contains at least two data members whose names are <b>private_data_member0</b> and <b>private_data_member1</b>.</p>
<p>Another usage examples of this property would be:</p> 
<pre>has_data_member = another_private_data_member
</pre>
<p>The property above would match any type which contains a data member which name is <b>another_private_data_member0</b>.</p> <dl> 
<dt>•</dt> 
<dd><b>has_data_member_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>has_data_member_regexp</b> <b>=</b> &lt;<b>a-regular-expression</b>&gt;</p><p>Suppresses change reports involving a type which contains data members whose names match the regular expression provided as the value of this property.</p>
<p>A usage examples of this property would be:</p> 
<pre>has_data_member_regexp = ^private_data_member
</pre>
<p>The property above would match any type which contains data members whose names match the regular expression <b>^private_data_member</b>. In other words, it would match any type which contains data members whose names start with the string “private_data_member”.</p> <dl> 
<dt>•</dt> 
<dd><b>has_data_member_inserted_at</b></dd>
</dl><p>Usage:</p>
<p><b>has_data_member_inserted_at</b> <b>=</b> &lt;<b>offset-in-bit</b>&gt;</p><p>Suppresses change reports involving a type which has at least one data member inserted at an offset specified by the property value <b>offset-in-bit</b>. Please note that if the size of the type changed, then the type change will <i>NOT</i> be suppressed by the evaluation of this property, unless the has_size_change property is present and set to <b>yes</b>.</p>
<p>The value <b>offset-in-bit</b> is either:</p> <dl> 
<dt>•</dt> 
<dd>an integer value, expressed in bits, which denotes the offset of the insertion point of the data member, starting from the beginning of the relevant structure or class.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>data member offset selector expressions, such as:</dd>
</dl> <ul> <li>the keyword <b>end</b> which is a named constant which value equals the offset of the end of the structure or class.</li> <li>the keyword <b>offset_of_flexible_array_data_member</b> which is a named constant that evaluates to the offset of the flexible array data member contained in the relevant structure.</li> <li>the function call expression <b>offset_of(data-member-name)</b> where <i>data-member-name</i> is the name of a given data member of the relevant structure or class. The value of this function call expression is an integer that represents the offset of the data member denoted by <b>data-member-name</b>.</li> <li>the function call expression <b>offset_after(data-member-name)</b> where <i>data-member-name</i> is the name of a given data member of the relevant structure or class. The value of this function call expression is an integer that represents the offset of the point that comes right after the region occupied by the data member denoted by <b>data-member-name</b>.</li> <li>the function call expression <b>offset_of_first_data_member_regexp(data-member-name-regexp)</b> where <i>data-member-name-regexp</i> is a regular expression matching a data member. The value of this function call expression is an integer that represents the offset of the first data member which name matches the regular expression argument. If no data member of a given class type matches the regular expression, then the class type won’t match the current directive.</li> <li>the function call expression <b>offset_of_last_data_member_regexp(data-member-name-regexp)</b> where <i>data-member-name-regexp</i> is a regular expression matching a data member. The value of this function call expression is an integer that represents the offset of the last data member which name matches the regular expression argument. If no data member of a given class type matches the regular expression, then the class type won’t match the current directive.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>has_data_member_inserted_between</b></dd>
</dl><p>Usage:</p>
<p><b>has_data_member_inserted_between</b> <b>=</b> {&lt;<b>range-begin</b>&gt;, &lt;<b>range-end</b>&gt;}</p><p>Suppresses change reports involving a type which has at least one data member inserted at an offset that is comprised in the range between <b>range-begin</b> and <b>range-end</b>. Please note that each of the values <b>range-begin</b> and <b>range-end</b> can be of the same form as the has_data_member_inserted_at property above. Please also note that if the size of the type changed, then the type change will <i>NOT</i> be suppressed by the evaluation of this property, unless the has_size_change property is present and set to <b>yes</b>. Note that data member deletions happening in the range between <b>range-begin</b> and <b>range-end</b> won’t prevent the type change from being suppressed by the evaluation of this property if the size of the type doesn’t change or if the has_size_change property is present and set to <b>yes</b>.</p>
<p>Usage examples of this properties are:</p> 
<pre>has_data_member_inserted_between = {8, 64}
</pre>
<p>or:</p> 
<pre>has_data_member_inserted_between = {16, end}
</pre>
<p>or:</p> 
<pre>has_data_member_inserted_between = {offset_after(member1), end}
</pre>
<dl> 
<dt>•</dt> 
<dd><b>has_data_members_inserted_between</b></dd>
</dl><p>Usage:</p>
<p><b>has_data_members_inserted_between</b> <b>=</b> {&lt;sequence-of-ranges&gt;}</p><p>Suppresses change reports involving a type which has multiple data member inserted in various offset ranges. A usage example of this property is, for instance:</p> 
<pre>has_data_members_inserted_between = {{8, 31}, {72, 95}}
</pre>
<p>This usage example suppresses change reports involving a type which has data members inserted in bit offset ranges [8 31] and [72 95]. The length of the sequence of ranges or this <b>has_data_members_inserted_between</b> is not bounded; it can be as long as the system can cope with. The values of the boundaries of the ranges are of the same kind as for the has_data_member_inserted_at property above. Please also note that if the size of the type changed, then the type will <i>NOT</i> be suppressed by the evaluation of this property, unless the has_size_change property is present and set to <b>yes</b>. Note that data member deletions happening in the defined ranges won’t prevent the type change from being suppressed by the evaluation of this property if the size of the type doesn’t change or if the has_size_change property is present and set to <b>yes</b>.</p>
<p>Another usage example of this property is thus:</p> 
<pre>has_data_members_inserted_between =
  {
       {offset_after(member0), offset_of(member1)},
       {72, end}
  }
</pre>
<dl> 
<dt>•</dt> 
<dd><b>has_strict_flexible_array_data_member_conversion</b></dd>
</dl><p>Usage:</p>
<p><b>has_strict_flexible_array_data_member_conversion</b> <b>=</b> yes | no</p><p>Suppresses change reports involving a type which has a “fake” flexible array member at the end of the struct which is converted to a real flexible array member. This would be a member like <b>data[1]</b> being converted to <b>data[]</b>.</p>
<p>Please note that if the size of the type changed, then the type change will <i>NOT</i> be suppressed by the evaluation of this property, unless the has_size_change property is present and set to <b>yes</b>.</p>
<dl> 
<dt>•</dt> 
<dd><b>has_size_change</b></dd>
</dl><p>Usage:</p>
<p><b>has_size_change</b> <b>=</b> yes | no</p><p>This property is to be used in conjunction with the properties has_data_member_inserted_between, has_data_members_inserted_between, and has_strict_flexible_array_data_member_conversion Those properties will not match a type change if the size of the type changes, unless the <b>has_size_changes</b> property is set to <b>yes</b>.</p> <dl> 
<dt>•</dt> 
<dd><b>label</b></dd>
</dl><p>Usage:</p>
<p><b>label</b> <b>=</b> &lt;some-value&gt;</p><p>Define a label for the section. In general, a label is just an informative string that might be used by a tool to refer to a type suppression in error messages.</p>
<p>Note however that there are some special label values that can trigger a special kind of behavior. Below are those special label values:</p> <dl> 
<dt>•</dt> 
<dd><b>libabigail::OPAQUE_TYPE_LABEL</b>: A struct, class or enum type that matches a <b>[suppress_type]</b> section with this label property value is going to be replaced by an opaque type of the same kind. Note that an opaque type is essentially a declaration-only type, thus with no member. Also note that for a <b>[suppress_type]</b> section with this label to trigger the transformation of a type into an opaque type, the section must have the <b>drop</b> property value set to <b>yes|true</b>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>name</b></dd>
</dl><p>Usage:</p>
<p><b>name</b> <b>=</b> &lt;a-value&gt;</p><p>Suppresses change reports involving types whose name equals the value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>name_not_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>name_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving types whose name does <i>NOT</i> match the regular expression specified as value of this property. Said otherwise, this property specifies which types to keep, rather than types to suppress from reports.</p>
<dl> 
<dt>•</dt> 
<dd><b>name_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>name_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving types whose name matches the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>soname_not_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>soname_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports about ABI artifacts that are defined in a shared library which SONAME property does not match the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>soname_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>soname_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports about ABI artifacts that are defined in a shared library which SONAME property matches the regular expression specified as value of this property.</p><dl> 
<dt>•</dt> 
<dd><b>source_location_not_in</b></dd>
</dl><p>Usage:</p>
<p><b>source_location_not_in</b> <b>=</b> &lt;<b>list-of-file-paths</b>&gt;</p><p>Suppresses change reports involving a type which is defined in a file which path is <i>NOT</i> listed in the value <b>list-of-file-paths</b>. Note that the value is a comma-separated list of file paths e.g, this property</p> 
<pre>source_location_not_in = libabigail/abg-ir.h, libabigail/abg-dwarf-reader.h
</pre>
<p>suppresses change reports about all the types that are <i>NOT</i> defined in header files whose path end up with the strings libabigail/abg-ir.h or libabigail/abg-dwarf-reader.h.</p>
<dl> 
<dt>•</dt> 
<dd><b>source_location_not_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>source_location_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving a type which is defined in a file which path does <i>NOT</i> match the regular expression provided as value of the property. E.g, this property</p> 
<pre>source_location_not_regexp = libabigail/abg-.*\\.h
</pre>
<p>suppresses change reports involving all the types that are <i>NOT</i> defined in header files whose path match the regular expression provided a value of the property.</p>
<dl> 
<dt>•</dt> 
<dd><b>type_kind</b></dd>
</dl><p>Usage:</p> <dl> 
<dt><b><b>type_kind</b> <b>=</b> <b>class</b> | <b>struct</b> | <b>union</b> | <b>enum</b> |</b></dt> 
<dd><b>array</b> | <b>typedef</b> | <b>builtin</b></dd>
</dl>
<p>Suppresses change reports involving a certain kind of type. The kind of type to suppress change reports for is specified by the possible values listed above:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><b>class</b>: suppress change reports for class types. Note that</b></dt> 
<dd>even if class types don’t exist for C, this value still triggers the suppression of change reports for struct types, in C. In C++ however, it should do what it suggests.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b><b>struct</b>: suppress change reports for struct types in C or C++.</b></dt> 
<dd>Note that the value <b>class</b> above is a super-set of this one.</dd>
</dl>
<ul> <li><b>union</b>: suppress change reports for union types.</li> <li><b>enum</b>: suppress change reports for enum types.</li> <li><b>array</b>: suppress change reports for array types.</li> <li><b>typedef</b>: suppress change reports for typedef types.</li> <li><b>builtin</b>: suppress change reports for built-in (or native) types. Example of built-in types are char, int, unsigned int, etc.</li>
</ul>
<h3><b>[suppress_function]</b></h3>
<p>This directive suppresses report messages about changes on a set of functions.</p>
<p>Note that for the <b>[suppress_function]</b> directive to work, at least one of the following properties must be provided:</p> <p><b>label</b>, <b>file_name_regexp</b>, <b>file_name_not_regexp</b>, <b>soname_regexp</b>, <b>soname_not_regexp</b>, <b>name</b>, <b>name_regexp</b>, <b>name_not_regexp</b>, <b>parameter</b>, <b>return_type_name</b>, <b>return_type_regexp</b>, <b>symbol_name</b>, <b>symbol_name_regexp</b>, <b>symbol_name_not_regexp</b>, <b>symbol_version</b>, <b>symbol_version_regexp</b>.</p><p>If none of the above properties are provided, then the <b>[suppress_function]</b> directive is simply ignored.</p>
<p>The potential properties of this sections are:</p> <dl> 
<dt>•</dt> 
<dd><b>change_kind</b></dd>
</dl><p>Usage:</p>
<p><b>change_kind</b> <b>=</b> &lt;predefined-possible-values&gt;</p><p>Specifies the kind of changes this suppression specification should apply to. The possible values of this property as well as their meaning are listed below:</p> <ul> <li><b>function-subtype-change</b> <p>This suppression specification applies to functions that which have at least one sub-type that has changed.</p> </li> <li><b>added-function</b> <p>This suppression specification applies to functions that have been added to the binary.</p> </li> <li><b>deleted-function</b> <p>This suppression specification applies to functions that have been removed from the binary.</p> </li> <li><b>all</b> <p>This suppression specification applies to functions that have all of the changes above. Note that not providing the <b>change_kind</b> property at all is equivalent to setting it to the value <b>all</b>.</p> </li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>drop</b></dd>
</dl><p>Usage:</p>
<p><b>drop</b> <b>=</b> yes | no</p><p>If a function is matched by a suppression specification which contains the “drop” property set to “yes” (or to “true”) then the function is not even going to be represented in the internal representation of the ABI being analyzed. This property makes its enclosing suppression specification to be applied in the early suppression specification mode. The net effect is that it potentially reduces the memory used to represent the ABI being analyzed.</p>
<p>Please note that for this property to be effective, the enclosing suppression specification must have at least one of the following properties specified: <b>name_regexp</b>, <b>name</b>, <b>name_regexp</b>, <b>source_location_not_in</b> or <b>source_location_not_regexp</b>.</p>
<dl> 
<dt>•</dt> 
<dd><b>file_name_not_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>file_name_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports about ABI artifacts that are defined in a binary file which name does not match the regular expression specified as value of this property.</p>
<ul> <li><b>file_name_regexp</b> <p>Usage:</p> <p><b>file_name_regexp</b> <b>=</b> &lt;regular-expression&gt;</p> <p>Suppresses change reports about ABI artifacts that are defined in a binary file which name matches the regular expression specified as value of this property.</p> </li> <li><b>label</b></li>
</ul><p>Usage:</p>
<p><b>label</b> <b>=</b> &lt;some-value&gt;</p><p>This property is the same as the label property defined above.</p>
<dl> 
<dt>•</dt> 
<dd><b>name</b></dd>
</dl><p>Usage:</p>
<p><b>name</b> <b>=</b> &lt;some-value&gt;</p><p>Suppresses change reports involving functions whose name equals the value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>name_not_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>name_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving functions whose names don’t match the regular expression specified as value of this property.</p>
<p>The rules for functions that have several symbol names are the same rules as for the <b>name_regexp</b> property above.</p>
<dl> 
<dt>•</dt> 
<dd><b>name_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>name_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving functions whose name matches the regular expression specified as value of this property.</p>
<p>Let’s consider the case of functions that have several symbol names. This happens when the underlying symbol for the function has aliases. Each symbol name is actually one alias name.</p>
<p>In this case, if the regular expression matches the name of at least one of the aliases names, then it must match the names of all of the aliases of the function for the directive to actually suppress the diff reports for said function.</p>
<dl> 
<dt>•</dt> 
<dd><b>parameter</b></dd>
</dl><p>Usage:</p>
<p><b>parameter</b> <b>=</b> &lt;function-parameter-specification&gt;</p><p>Suppresses change reports involving functions whose parameters match the parameter specification indicated as value of this property.</p>
<p>The format of the function parameter specification is:</p>
<p><b>'</b> <b>&lt;parameter-index&gt;</b> <b>&lt;space&gt;</b> <b>&lt;type-name-or-regular-expression&gt;</b></p>
<p>That is, an apostrophe followed by a number that is the index of the parameter, followed by one of several spaces, followed by either the name of the type of the parameter, or a regular expression describing a family of parameter type names.</p>
<p>If the parameter type name is designated by a regular expression, then said regular expression must be enclosed between two slashes; like <b>/some-regular-expression/</b>.</p>
<p>The index of the first parameter of the function is zero. Note that for member functions (methods of classes), the this is the first parameter that comes after the implicit “this” pointer parameter.</p>
<p>Examples of function parameter specifications are:</p> 
<pre>'0 int
</pre>
<p>Which means, the parameter at index 0, whose type name is <b>int</b>.</p> 
<pre>'4 unsigned char*
</pre>
<p>Which means, the parameter at index 4, whose type name is <b>unsigned char*</b>.</p> 
<pre>'2 /^foo.*&amp;/
</pre>
<p>Which means, the parameter at index 2, whose type name starts with the string “foo” and ends with an ‘&amp;’. In other words, this is the third parameter and it’s a reference on a type that starts with the string “foo”.</p>
<dl> 
<dt>•</dt> 
<dd><b>return_type_name</b></dd>
</dl><p>Usage:</p>
<p><b>return_type_name</b> <b>=</b> &lt;some-value&gt;</p><p>Suppresses change reports involving functions whose return type name equals the value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>return_type_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>return_type_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving functions whose return type name matches the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>soname_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>soname_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports about ABI artifacts that are defined in a shared library which SONAME property matches the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>soname_not_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>soname_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports about ABI artifacts that are defined in a shared library which SONAME property does not match the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>symbol_name</b></dd>
</dl><p>Usage:</p>
<p><b>symbol_name</b> <b>=</b> &lt;some-value&gt;</p><p>Suppresses change reports involving functions whose symbol name equals the value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>symbol_name_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>symbol_name_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving functions whose symbol name matches the regular expression specified as value of this property.</p>
<p>Let’s consider the case of functions that have several symbol names. This happens when the underlying symbol for the function has aliases. Each symbol name is actually one alias name.</p>
<p>In this case, the regular expression must match the names of all of the aliases of the function for the directive to actually suppress the diff reports for said function.</p>
<dl> 
<dt>•</dt> 
<dd><b>symbol_name_not_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>symbol_name_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving functions whose symbol name does not match the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>symbol_version</b></dd>
</dl><p>Usage:</p>
<p><b>symbol_version</b> <b>=</b> &lt;some-value&gt;</p><p>Suppresses change reports involving functions whose symbol version equals the value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>symbol_version_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>symbol_version_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving functions whose symbol version matches the regular expression specified as value of this property.</p>
<h3><b>[suppress_variable]</b></h3>
<p>This directive suppresses report messages about changes on a set of variables.</p>
<p>Note that for the <b>[suppress_variable]</b> directive to work, at least one of the following properties must be provided:</p> <p><b>label</b>, <b>file_name_regexp</b>, <b>file_name_not_regexp</b>, <b>soname_regexp</b>, <b>soname_not_regexp</b>, <b>name</b>, <b>name_regexp</b>, <b>name_not_regexp</b>, <b>symbol_name</b>, <b>symbol_name_regexp</b>, <b>symbol_name_not_regexp</b>, <b>symbol_version</b>, <b>symbol_version_regexp</b>, <b>type_name</b>, <b>type_name_regexp</b>.</p><p>If none of the above properties are provided, then the <b>[suppress_variable]</b> directive is simply ignored.</p>
<p>The potential properties of this sections are:</p> <dl> 
<dt>•</dt> 
<dd><b>label</b></dd>
</dl><p>Usage:</p>
<p><b>label</b> <b>=</b> &lt;some-value&gt;</p><p>This property is the same as the label property defined above.</p>
<ul> <li><b>file_name_regexp</b> <p>Usage:</p> <p><b>file_name_regexp</b> <b>=</b> &lt;regular-expression&gt;</p> <p>Suppresses change reports about ABI artifacts that are defined in a binary file which name matches the regular expression specified as value of this property.</p> </li> <li><b>file_name_not_regexp</b> <p>Usage:</p> </li>
</ul> <p><b>file_name_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports about ABI artifacts that are defined in a binary file which name does not match the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>soname_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>soname_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports about ABI artifacts that are defined in a shared library which SONAME property matches the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>soname_not_regexp</b> <p>Usage:</p> </dd>
</dl> <p><b>soname_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports about ABI artifacts that are defined in a shared library which SONAME property does not match the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>name</b></dd>
</dl><p>Usage:</p>
<p><b>name</b> <b>=</b> &lt;some-value&gt;</p><p>Suppresses change reports involving variables whose name equals the value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>name_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>name_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving variables whose name matches the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>change_kind</b></dd>
</dl><p>Usage:</p>
<p><b>change_kind</b> <b>=</b> &lt;predefined-possible-values&gt;</p><p>Specifies the kind of changes this suppression specification should apply to. The possible values of this property as well as their meaning are the same as when it’s used in the [suppress_function] section.</p>
<dl> 
<dt>•</dt> 
<dd><b>symbol_name</b></dd>
</dl><p>Usage:</p>
<p><b>symbol_name</b> <b>=</b> &lt;some-value&gt;</p><p>Suppresses change reports involving variables whose symbol name equals the value of this property.</p>
<dl> 
<dt>•</dt> 
<dd>symbol_name_regexp</dd>
</dl><p>Usage:</p>
<p><b>symbol_name_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving variables whose symbol name matches the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>symbol_name_not_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>symbol_name_not_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving variables whose symbol name does not match the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>symbol_version</b></dd>
</dl><p>Usage:</p>
<p><b>symbol_version</b> <b>=</b> &lt;some-value&gt;</p><p>Suppresses change reports involving variables whose symbol version equals the value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>symbol_version_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>symbol_version_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving variables whose symbol version matches the regular expression specified as value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>type_name</b></dd>
</dl><p>Usage:</p>
<p><b>type_name</b> <b>=</b> &lt;some-value&gt;</p><p>Suppresses change reports involving variables whose type name equals the value of this property.</p>
<dl> 
<dt>•</dt> 
<dd><b>type_name_regexp</b></dd>
</dl><p>Usage:</p>
<p><b>type_name_regexp</b> <b>=</b> &lt;regular-expression&gt;</p><p>Suppresses change reports involving variables whose type name matches the regular expression specified as value of this property.</p>
<h3>Comments</h3>
<p><b>;</b> or <b>#</b> ASCII character at the beginning of a line indicates a comment. Comment lines are ignored.</p> <h3>Code examples</h3> <dl> 
<dt>1.</dt> 
<dd>Suppressing change reports about types. <p>Suppose we have a library named <b>libtest1-v0.so</b> which contains this very useful code:</p> </dd>
</dl> 
<pre>$ cat -n test1-v0.cc
     1  // A forward declaration for a type considered to be opaque to
     2  // function foo() below.
     3  struct opaque_type;
     4
     5  // This function cannot touch any member of opaque_type.  Hence,
     6  // changes to members of opaque_type should not impact foo, as far as
     7  // ABI is concerned.
     8  void
     9  foo(opaque_type*)
    10  {
    11  }
    12
    13  struct opaque_type
    14  {
    15    int member0;
    16    char member1;
    17  };
$
</pre>
<p>Let’s change the layout of struct opaque_type by inserting a data member around line 15, leading to a new version of the library, that we shall name <b>libtest1-v1.so</b>:</p> 
<pre>$ cat -n test1-v1.cc
     1  // A forward declaration for a type considered to be opaque to
     2  // function foo() below.
     3  struct opaque_type;
     4
     5  // This function cannot touch any member of opaque_type;  Hence,
     6  // changes to members of opaque_type should not impact foo, as far as
     7  // ABI is concerned.
     8  void
     9  foo(opaque_type*)
    10  {
    11  }
    12
    13  struct opaque_type
    14  {
    15    char added_member; // &lt;-- a new member got added here now.
    16    int member0;
    17    char member1;
    18  };
$
</pre>
<p>Let’s compile both examples. We shall not forget to compile them with debug information generation turned on:</p> 
<pre>$ g++ -shared -g -Wall -o libtest1-v0.so test1-v0.cc
$ g++ -shared -g -Wall -o libtest1-v1.so test1-v1.cc
</pre>
<p>Let’s ask abidiff which ABI differences it sees between <b>libtest1-v0.so</b> and <b>libtest1-v1.so</b>:</p> 
<pre>$ abidiff libtest1-v0.so libtest1-v1.so
Functions changes summary: 0 Removed, 1 Changed, 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
1 function with some indirect sub-type change:
  [C]'function void foo(opaque_type*)' has some indirect sub-type changes:
    parameter 0 of type 'opaque_type*' has sub-type changes:
      in pointed to type 'struct opaque_type':
        size changed from 64 to 96 bits
        1 data member insertion:
          'char opaque_type::added_member', at offset 0 (in bits)
        2 data member changes:
         'int opaque_type::member0' offset changed from 0 to 32
         'char opaque_type::member1' offset changed from 32 to 64
</pre>
<p>So <b>abidiff</b> reports that the opaque_type’s layout has changed in a significant way, as far as ABI implications are concerned, in theory. After all, a sub-type (<b>struct opaque_type</b>) of an exported function (<b>foo()</b>) has seen its layout change. This might have non negligible ABI implications. But in practice here, the programmer of the litest1-v1.so library knows that the “soft” contract between the function <b>foo()</b> and the type <b>struct</b> <b>opaque_type</b> is to stay away from the data members of the type. So layout changes of <b>struct opaque_type</b> should not impact <b>foo()</b>.</p>
<p>Now to teach <b>abidiff</b> about this soft contract and have it avoid emitting what amounts to false positives in this case, we write the suppression specification file below:</p> 
<pre>$ cat test1.suppr
[suppress_type]
  type_kind = struct
  name = opaque_type
</pre>
<p>Translated in plain English, this suppression specification would read: “Do not emit change reports about a struct which name is opaque_type”.</p>
<p>Let’s now invoke <b>abidiff</b> on the two versions of the library again, but this time with the suppression specification:</p> 
<pre>$ abidiff --suppressions test1.suppr libtest1-v0.so libtest1-v1.so
Functions changes summary: 0 Removed, 0 Changed (1 filtered out), 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
</pre>
<p>As you can see, <b>abidiff</b> does not report the change anymore; it tells us that it was filtered out instead.</p>
<p>Suppressing change reports about types with data member insertions</p>
<p>Suppose the first version of a library named <b>libtest3-v0.so</b> has this source code:</p> 
<pre>/* Compile this with:
     gcc -g -Wall -shared -o libtest3-v0.so test3-v0.c
 */
struct S
{
  char member0;
  int member1; /*
                  between member1 and member2, there is some padding,
                  at least on some popular platforms.  On
                  these platforms, adding a small enough data
                  member into that padding shouldn't change
                  the offset of member1.  Right?
                */
};
int
foo(struct S* s)
{
  return s-&gt;member0 + s-&gt;member1;
}
</pre>
<p>Now, suppose the second version of the library named <b>libtest3-v1.so</b> has this source code in which a data member has been added in the padding space of struct S and another data member has been added at its end:</p> 
<pre>/* Compile this with:
     gcc -g -Wall -shared -o libtest3-v1.so test3-v1.c
 */
struct S
{
  char member0;
  char inserted1; /* &lt;---- A data member has been added here...  */
  int member1;
  char inserted2; /* &lt;---- ... and another one has been added here.  */
};
int
foo(struct S* s)
{
  return s-&gt;member0 + s-&gt;member1;
}
</pre>
<p>In libtest3-v1.so, adding char data members <b>S::inserted1</b> and <b>S::inserted2</b> can be considered harmless (from an ABI compatibility perspective), at least on the x86 platform, because that doesn’t change the offsets of the data members S::member0 and S::member1. But then running <b>abidiff</b> on these two versions of library yields:</p> 
<pre>$ abidiff libtest3-v0.so libtest3-v1.so
Functions changes summary: 0 Removed, 1 Changed, 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
1 function with some indirect sub-type change:
  [C]'function int foo(S*)' has some indirect sub-type changes:
    parameter 0 of type 'S*' has sub-type changes:
      in pointed to type 'struct S':
        type size changed from 64 to 96 bits
        2 data member insertions:
          'char S::inserted1', at offset 8 (in bits)
          'char S::inserted2', at offset 64 (in bits)
$
</pre>
<p>That is, <b>abidiff</b> shows us the two changes, even though we (the developers of that very involved library) know that these changes are harmless in this particular context.</p>
<p>Luckily, we can devise a suppression specification that essentially tells abidiff to filter out change reports about adding a data member between <b>S::member0</b> and <b>S::member1</b>, and adding a data member at the end of struct S. We have written such a suppression specification in a file called test3-1.suppr and it unsurprisingly looks like:</p> 
<pre>[suppress_type]
  name = S
  has_data_member_inserted_between = {offset_after(member0), offset_of(member1)}
  has_data_member_inserted_at = end
</pre>
<p>Now running <b>abidiff</b> with this suppression specification yields:</p> 
<pre>$ ../build/tools/abidiff --suppressions test3-1.suppr libtest3-v0.so libtest3-v1.so
Functions changes summary: 0 Removed, 0 Changed (1 filtered out), 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
$
</pre>
<p>Hooora! \o/ (I guess)</p>
<p>Suppressing change reports about types accessed either directly or through pointers</p>
<p>Suppose we have a first version of an object file which source code is the file widget-v0.cc below:</p> 
<pre>// Compile with: g++ -g -c widget-v0.cc
struct widget
{
  int x;
  int y;
  widget()
    :x(), y()
  {}
};
void
fun0(widget*)
{
  // .. do stuff here.
}
void
fun1(widget&amp;)
{
  // .. do stuff here ..
}
void
fun2(widget w)
{
  // ... do other stuff here ...
}
</pre>
<p>Now suppose in the second version of that file, named widget-v1.cc, we have added some data members at the end of the type <b>struct widget</b>; here is what the content of that file would look like:</p> 
<pre>// Compile with: g++ -g -c widget-v1.cc
struct widget
{
  int x;
  int y;
  int w; // We have added these two new data members here ..
  int h; // ... and here.
  widget()
    : x(), y(), w(), h()
  {}
};
void
fun0(widget*)
{
  // .. do stuff here.
}
void
fun1(widget&amp;)
{
  // .. do stuff here ..
}
void
fun2(widget w)
{
  // ... do other stuff here ...
}
</pre>
<p>When we invoke <b>abidiff</b> on the object files resulting from the compilation of the two file above, here is what we get:</p> 
<pre> $ abidiff widget-v0.o widget-v1.o
 Functions changes summary: 0 Removed, 2 Changed (1 filtered out), 0 Added functions
 Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
 2 functions with some indirect sub-type change:
   [C]'function void fun0(widget*)' has some indirect sub-type changes:
     parameter 1 of type 'widget*' has sub-type changes:
       in pointed to type 'struct widget':
         type size changed from 64 to 128 bits
         2 data member insertions:
           'int widget::w', at offset 64 (in bits)
           'int widget::h', at offset 96 (in bits)
   [C]'function void fun2(widget)' has some indirect sub-type changes:
     parameter 1 of type 'struct widget' has sub-type changes:
       details were reported earlier
$
</pre>
<p>I guess a little bit of explaining is due here. <b>abidiff</b> detects that two data member got added at the end of <b>struct</b> <b>widget</b>. it also tells us that the type change impacts the exported function <b>fun0()</b> which uses the type <b>struct</b> <b>widget</b> through a pointer, in its signature.</p>
<p>Careful readers will notice that the change to <b>struct widget</b> also impacts the exported function <b>fun1()</b>, that uses type <b>struct widget</b> through a reference. But then <b>abidiff</b> doesn’t tell us about the impact on that function <b>fun1()</b> because it has evaluated that change as being <b>redundant</b> with the change it reported on <b>fun0()</b>. It has thus filtered it out, to avoid cluttering the output with noise.</p>
<p>Redundancy detection and filtering is fine and helpful to avoid burying the important information in a sea of noise. However, it must be treated with care, by fear of mistakenly filtering out relevant and important information.</p>
<p>That is why <b>abidiff</b> tells us about the impact that the change to <b>struct widget</b> has on function <b>fun2()</b>. In this case, that function uses the type <b>struct widget</b> <b>directly</b> (in its signature). It does not use it via a pointer or a reference. In this case, the direct use of this type causes <b>fun2()</b> to be exposed to a potentially harmful ABI change. Hence, the report about <b>fun2()</b> is not filtered out, even though it’s about that same change on <b>struct widget</b>.</p>
<p>To go further in suppressing reports about changes that are harmless and keeping only those that we know are harmful, we would like to go tell abidiff to suppress reports about this particular <b>struct widget</b> change when it impacts uses of <b>struct widget</b> through a pointer or reference. In other words, suppress the change reports about <b>fun0()</b> <b>and</b> <b>fun1()</b>. We would then write this suppression specification, in file <b>widget.suppr</b>:</p> 
<pre>[suppress_type]
  name = widget
  type_kind = struct
  has_data_member_inserted_at = end
  accessed_through = reference-or-pointer
  # So this suppression specification says to suppress reports about
  # the type 'struct widget', if this type was added some data member
  # at its end, and if the change impacts uses of the type through a
  # reference or a pointer.
</pre>
<p>Invoking <b>abidiff</b> on <b>widget-v0.o</b> and <b>widget-v1.o</b> with this suppression specification yields:</p> 
<pre>$ abidiff --suppressions widget.suppr widget-v0.o widget-v1.o
Functions changes summary: 0 Removed, 1 Changed (2 filtered out), 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
1 function with some indirect sub-type change:
  [C]'function void fun2(widget)' has some indirect sub-type changes:
    parameter 1 of type 'struct widget' has sub-type changes:
      type size changed from 64 to 128 bits
      2 data member insertions:
        'int widget::w', at offset 64 (in bits)
        'int widget::h', at offset 96 (in bits)
$
</pre>
<p>As expected, I guess.</p>
<p>Suppressing change reports about functions.</p>
<p>Suppose we have a first version a library named <b>libtest2-v0.so</b> whose source code is:</p> 
<pre> $ cat -n test2-v0.cc
  1     struct S1
  2     {
  3       int m0;
  4
  5       S1()
  6         : m0()
  7       {}
  8     };
  9
 10     struct S2
 11     {
 12       int m0;
 13
 14       S2()
 15         : m0()
 16       {}
 17     };
 18
 19     struct S3
 20     {
 21       int m0;
 22
 23       S3()
 24         : m0()
 25       {}
 26     };
 27
 28     int
 29     func(S1&amp;)
 30     {
 31       // suppose the code does something with the argument.
 32       return 0;
 33
 34     }
 35
 36     char
 37     func(S2*)
 38     {
 39       // suppose the code does something with the argument.
 40       return 0;
 41     }
 42
 43     unsigned
 44     func(S3)
 45     {
 46       // suppose the code does something with the argument.
 47       return 0;
 48     }
$
</pre>
<p>And then we come up with a second version <b>libtest2-v1.so</b> of that library; the source code is modified by making the structures <b>S1</b>, <b>S2</b>, <b>S3</b> inherit another struct:</p> 
<pre>$ cat -n test2-v1.cc
      1 struct base_type
      2 {
      3   int m_inserted;
      4 };
      5
      6 struct S1 : public base_type // &lt;--- S1 now has base_type as its base
      7                              // type.
      8 {
      9   int m0;
     10
     11   S1()
     12     : m0()
     13   {}
     14 };
     15
     16 struct S2 : public base_type // &lt;--- S2 now has base_type as its base
     17                              // type.
     18 {
     19   int m0;
     20
     21   S2()
     22     : m0()
     23   {}
     24 };
     25
     26 struct S3 : public base_type // &lt;--- S3 now has base_type as its base
     27                              // type.
     28 {
     29   int m0;
     30
     31   S3()
     32     : m0()
     33   {}
     34 };
     35
     36 int
     37 func(S1&amp;)
     38 {
     39   // suppose the code does something with the argument.
     40   return 0;
     41
     42 }
     43
     44 char
     45 func(S2*)
     46 {
     47   // suppose the code does something with the argument.
     48   return 0;
     49 }
     50
     51 unsigned
     52 func(S3)
     53 {
     54   // suppose the code does something with the argument.
     55   return 0;
     56 }
 $
</pre>
<p>Now let’s build the two libraries:</p> 
<pre>g++ -Wall -g -shared -o libtest2-v0.so test2-v0.cc
g++ -Wall -g -shared -o libtest2-v0.so test2-v0.cc
</pre>
<p>Let’s look at the output of <b>abidiff</b>:</p> 
<pre>$ abidiff libtest2-v0.so libtest2-v1.so
Functions changes summary: 0 Removed, 3 Changed, 0 Added functions
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
3 functions with some indirect sub-type change:
  [C]'function unsigned int func(S3)' has some indirect sub-type changes:
    parameter 0 of type 'struct S3' has sub-type changes:
      size changed from 32 to 64 bits
      1 base class insertion:
        struct base_type
      1 data member change:
       'int S3::m0' offset changed from 0 to 32
  [C]'function char func(S2*)' has some indirect sub-type changes:
    parameter 0 of type 'S2*' has sub-type changes:
      in pointed to type 'struct S2':
        size changed from 32 to 64 bits
        1 base class insertion:
          struct base_type
        1 data member change:
         'int S2::m0' offset changed from 0 to 32
  [C]'function int func(S1&amp;)' has some indirect sub-type changes:
    parameter 0 of type 'S1&amp;' has sub-type changes:
      in referenced type 'struct S1':
        size changed from 32 to 64 bits
        1 base class insertion:
          struct base_type
        1 data member change:
         'int S1::m0' offset changed from 0 to 32
$
</pre>
<p>Let’s tell <b>abidiff</b> to avoid showing us the differences on the overloads of <b>func</b> that takes either a pointer or a reference. For that, we author this simple suppression specification:</p> 
<pre>$ cat -n libtest2.suppr
     1 [suppress_function]
     2   name = func
     3   parameter = '0 S1&amp;
     4
     5 [suppress_function]
     6   name = func
     7   parameter = '0 S2*
$
</pre>
<p>And then let’s invoke <b>abidiff</b> with the suppression specification:</p> 
<pre>$ ../build/tools/abidiff --suppressions libtest2.suppr libtest2-v0.so libtest2-v1.so
Functions changes summary: 0 Removed, 1 Changed (2 filtered out), 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
1 function with some indirect sub-type change:
       [C]'function unsigned int func(S3)' has some indirect sub-type changes:
         parameter 0 of type 'struct S3' has sub-type changes:
           size changed from 32 to 64 bits
           1 base class insertion:
             struct base_type
           1 data member change:
            'int S3::m0' offset changed from 0 to 32
</pre>
<p>The suppression specification could be reduced using regular expressions:</p> 
<pre>$ cat -n libtest2-1.suppr
          1   [suppress_function]
          2     name = func
          3     parameter = '0 /^S.(&amp;|\\*)/
$
$ ../build/tools/abidiff --suppressions libtest2-1.suppr libtest2-v0.so libtest2-v1.so
Functions changes summary: 0 Removed, 1 Changed (2 filtered out), 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
1 function with some indirect sub-type change:
       [C]'function unsigned int func(S3)' has some indirect sub-type changes:
         parameter 0 of type 'struct S3' has sub-type changes:
           size changed from 32 to 64 bits
           1 base class insertion:
             struct base_type
           1 data member change:
            'int S3::m0' offset changed from 0 to 32
$
</pre>
<h2>TOOLS</h2> <h3>Overview</h3>
<p>The upstream code repository of Libabigail contains several tools written using the library. They are maintained and released as part of the project. All tools come with a bash-completion script.</p> <h3>Tools manuals</h3> <h3>abidiff</h3>
<p>abidiff compares the Application Binary Interfaces (ABI) of two shared libraries in ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; format. It emits a meaningful report describing the differences between the two ABIs.</p>
<p>This tool can also compare the textual representations of the ABI of two ELF binaries (as emitted by <b>abidw</b>) or an ELF binary against a textual representation of another ELF binary.</p>
<p>For a comprehensive ABI change report between two input shared libraries that includes changes about function and variable sub-types, <b>abidiff</b> uses by default, debug information in DWARF &lt;http://www.dwarfstd.org&gt; format, if present, otherwise it compares interfaces using debug information in CTF &lt;https://raw.githubusercontent.com/wiki/oracle/binutils-gdb/files/ctf-spec.pdf&gt; or BTF &lt;https://docs.kernel.org/bpf/btf.html&gt; formats, if present. Finally, if no debug info in these formats is found, it only considers ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols and report about their addition or removal.</p>
<p>This tool uses the libabigail library to analyze the binary as well as its associated debug information. Here is its general mode of operation.</p>
<p>When instructed to do so, a binary and its associated debug information is read and analyzed. To that effect, libabigail analyzes by default the descriptions of the types reachable by the interfaces (functions and variables) that are visible outside of their translation unit. Once that analysis is done, an Application Binary Interface Corpus is constructed by only considering the subset of types reachable from interfaces associated to ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the binary. It’s that final ABI corpus which libabigail considers as representing the ABI of the analyzed binary.</p>
<p>Libabigail then has capabilities to generate textual representations of ABI Corpora, compare them, analyze their changes and report about them.</p> <h3>Invocation</h3> 
<pre>abidiff [options] &lt;first-shared-library&gt; &lt;second-shared-library&gt;
</pre>
<h3>Environment</h3>
<p>abidiff loads two default suppression specifications files, merges their content and use it to filter out ABI change reports that might be considered as false positives to users.</p> <ul> <li>Default system-wide suppression specification file <p>It’s located by the optional environment variable LIBABIGAIL_DEFAULT_SYSTEM_SUPPRESSION_FILE. If that environment variable is not set, then abidiff tries to load the suppression file $libdir/libabigail/libabigail-default.abignore. If that file is not present, then no default system-wide suppression specification file is loaded.</p> </li> <li>Default user suppression specification file. <p>It’s located by the optional environment LIBABIGAIL_DEFAULT_USER_SUPPRESSION_FILE. If that environment variable is not set, then abidiff tries to load the suppression file $HOME/.abignore. If that file is not present, then no default user suppression specification is loaded.</p> </li>
</ul><h3>Options</h3> <ul> <li><b>--add-binaries1</b> &lt;<i>bin1,bin2,bin3,..</i>&gt; <p>For each of the comma-separated binaries given in argument to this option, if the binary is found in the directory specified by the <b>--added-binaries-dir1</b> option, then <b>abidiff</b> loads the ABI corpus of the binary and adds it to a set of corpora (called an ABI Corpus Group) that includes the first argument of <b>abidiff</b>.</p> <p>That ABI corpus group is then compared against the second corpus group given in argument to <b>abidiff</b>.</p> </li> <li><b>--add-binaries2</b> &lt;<i>bin1,bin2,bin3,..</i>&gt; <p>For each of the comma-separated binaries given in argument to this option, if the binary is found in the directory specified by the <b>--added-binaries-dir2</b> option, then <b>abidiff</b> loads the ABI corpus of the binary and adds it to a set of corpora(called an ABI Corpus Group) that includes the second argument of <b>abidiff</b>.</p> <p>That ABI corpus group is then compared against the first corpus group given in argument to <b>abidiff</b>.</p> </li> <li><b>--added-binaries-dir1 | --abd1</b> &lt;added-binaries-directory-1&gt; <p>This option is to be used in conjunction with the <b>--add-binaries1</b>, <b>--follow-dependencies</b> and <b>--list-dependencies</b> options. Binaries referred to by these options, if found in the directory <i>added-binaries-directory-1</i>, are loaded as ABI corpus and are added to the first ABI corpus group that is to be used in the comparison.</p> </li> <li><b>--added-binaries-dir2 | --abd2</b> &lt;added-binaries-directory-2&gt; <p>This option is to be used in conjunction with the <b>--add-binaries2</b>, <b>--follow-dependencies</b> and <b>--list-dependencies</b> options. Binaries referred to by these options, if found in the directory <i>added-binaries-directory-2</i>, are loaded as ABI corpus and are added to the second ABI corpus group to be used in the comparison.</p> </li> <li><b>--added-fns</b> <p>In the resulting report about the differences between <i>first-shared-library</i> and <i>second-shared-library</i>, only display the globally defined functions that were added to <i>second-shared-library</i>.</p> </li> <li><b>--added-vars</b> <p>In the resulting report about the differences between <i>first-shared-library</i> and <i>second-shared-library</i>, only display the global variables that were added (defined) to <i>second-shared-library</i>.</p> </li> <li><b>--allow-non-exported-interfaces</b> <p>When looking at the debug information accompanying a binary, this tool analyzes the descriptions of the types reachable by the interfaces (functions and variables) that are visible outside of their translation unit. Once that analysis is done, an ABI corpus is constructed by only considering the subset of types reachable from interfaces associated to ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the binary. It’s those final ABI Corpora that are compared by this tool.</p> <p>The problem with that approach however is that analyzing all the interfaces that are visible from outside their translation unit can amount to a lot of data, especially when those binaries are applications, as opposed to shared libraries. One example of such applications is the Linux Kernel &lt;https://kernel.org/&gt;. Analyzing massive ABI Corpora like these can be extremely slow.</p> <p>In the presence of an “average sized” binary however one can afford having libabigail analyze all interfaces that are visible outside of their translation unit, using this option.</p> <p>Note that this option is turned on by default, unless we are in the presence of the Linux Kernel &lt;https://kernel.org/&gt;.</p> </li> <li><b>--btf</b> <p>When comparing binaries, extract ABI information from BTF &lt;https://docs.kernel.org/bpf/btf.html&gt; debug information, if present.</p> </li> <li><b>--changed-fns</b> <p>In the resulting report about the differences between <i>first-shared-library</i> and <i>second-shared-library</i>, only display the changes in sub-types of the global functions defined in <i>first-shared-library</i>.</p> </li> <li><b>--changed-vars</b> <p>In the resulting report about the differences between <i>first-shared-library</i> and <i>second-shared-library</i>, only display the changes in the sub-types of the global variables defined in <i>first-shared-library</i></p> </li> <li><b>--ctf</b> <p>When comparing binaries, extract ABI information from CTF &lt;https://raw.githubusercontent.com/wiki/oracle/binutils-gdb/files/ctf-spec.pdf&gt; debug information, if present.</p> </li> <li><b>--debug-info-dir1 | --d1</b> &lt;<i>di-path1</i>&gt; <p>For cases where the debug information for <i>first-shared-library</i> is split out into a separate file, tells <b>abidiff</b> where to find that separate debug information file.</p> <p>Note that <i>di-path</i> must point to the root directory under which the debug information is arranged in a tree-like manner. Under Red Hat based systems, that directory is usually <b>&lt;root&gt;/usr/lib/debug</b>.</p> <p>This option can be provided several times with different root directories. In that case, <b>abidiff</b> will potentially look into all those root directories to find the split debug info for <i>first-shared-library</i>.</p> <p>Note also that this option is not mandatory for split debug information installed by your system’s package manager because then <b>abidiff</b> knows where to find it.</p> </li> <li><b>--debug-info-dir2 | --d2</b> &lt;<i>di-path2</i>&gt; <p>Like <b>--debug-info-dir1</b>, this options tells <b>abidiff</b> where to find the split debug information for the <i>second-shared-library</i> file.</p> <p>This option can be provided several times with different root directories. In that case, <b>abidiff</b> will potentially look into all those root directories to find the split debug info for <i>second-shared-library</i>.</p> </li> <li><b>--debug-self-comparison</b> <p>In this mode, error messages are emitted for types which fail type canonicalization, in some circumstances, when comparing a binary against itself.</p> <p>When comparing a binary against itself, canonical types of the second binary should be equal (as much as possible) to canonical types of the first binary. When some discrepancies are detected in this mode, an abort signal is emitted and execution is halted. This option should be used while executing the tool in a debugger, for troubleshooting purposes.</p> <p>This is an optional debugging and sanity check option. To enable it the libabigail package needs to be configured with the –enable-debug-self-comparison configure option.</p> </li> <li><b>--debug-tc</b> <p>In this mode, the process of type canonicalization is put under heavy scrutiny. Basically, during type canonicalization, each type comparison is performed twice: once in a structural mode (comparing every sub-type member-wise), and once using canonical comparison. The two comparisons should yield the same result. Otherwise, an abort signal is emitted and the process can be debugged to understand why the two kinds of comparison yield different results.</p> <p>This is an optional debugging and sanity check option. To enable it the libabigail package needs to be configured with the –enable-debug-type-canonicalization configure option.</p> </li> <li><b>--deleted-fns</b> <p>In the resulting report about the differences between <i>first-shared-library</i> and <i>second-shared-library</i>, only display the globally defined functions that got deleted from <i>first-shared-library</i>.</p> </li> <li><b>--deleted-vars</b> <p>In the resulting report about the differences between <i>first-shared-library</i> and <i>second-shared-library</i>, only display the globally defined variables that were deleted from <i>first-shared-library</i>.</p> </li> <li><b>--drop</b> &lt;<i>regex</i>&gt; <p>When reading the <i>first-shared-library</i> and <i>second-shared-library</i> ELF input files, drop the globally defined functions and variables which name match the regular expression <i>regex</i>. As a result, no change involving these functions or variables will be emitted in the diff report.</p> </li> <li><b>--drop-fn</b> &lt;<i>regex</i>&gt; <p>When reading the <i>first-shared-library</i> and <i>second-shared-library</i> ELF input files, drop the globally defined functions which name match the regular expression <i>regex</i>. As a result, no change involving these functions will be emitted in the diff report.</p> </li> <li><b>--drop-var</b> &lt;<i>regex</i>&gt; <p>When reading the <i>first-shared-library</i> and <i>second-shared-library</i> ELF input files, drop the globally defined variables matching a the regular expression <i>regex</i>.</p> </li> <li><b>--drop-private-types</b> <p>This option is to be used with the <b>--headers-dir1</b>, <b>header-file1</b>, <b>header-file2</b> and <b>--headers-dir2</b> options. With this option, types that are <i>NOT</i> defined in the headers are entirely dropped from the internal representation build by Libabigail to represent the ABI. They thus don’t have to be filtered out from the final ABI change report because they are not even present in Libabigail’s representation.</p> <p>Without this option however, those private types are kept in the internal representation and later filtered out from the report.</p> <p>This options thus potentially makes Libabigail consume less memory. It’s meant to be mainly used to optimize the memory consumption of the tool on binaries with a lot of publicly defined and exported types.</p> </li> <li><b>--dump-diff-tree</b></li>
</ul>

<p>After the diff report, emit a textual representation of the diff nodes tree used by the comparison engine to represent the changed functions and variables. That representation is emitted to the error output for debugging purposes. Note that this diff tree is relevant only to functions and variables that have some sub-type changes. Added or removed functions and variables do not have any diff nodes tree associated to them.</p>
<ul> <li><b>--exported-interfaces-only</b> <p>By default, when looking at the debug information accompanying a binary, this tool analyzes the descriptions of the types reachable by the interfaces (functions and variables) that are visible outside of their translation unit. Once that analysis is done, an ABI corpus is constructed by only considering the subset of types reachable from interfaces associated to ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the binary. It’s those final ABI Corpora that are compared by this tool.</p> <p>The problem with that approach however is that analyzing all the interfaces that are visible from outside their translation unit can amount to a lot of data, especially when those binaries are applications, as opposed to shared libraries. One example of such applications is the Linux Kernel &lt;https://kernel.org/&gt;. Analyzing massive ABI corpora like these can be extremely slow.</p> <p>To mitigate that performance issue, this option allows libabigail to only analyze types that are reachable from interfaces associated with defined and exported ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols.</p> <p>Note that this option is turned on by default when analyzing the Linux Kernel &lt;https://kernel.org/&gt;. Otherwise, it’s turned off by default.</p> </li> <li><b>--fail-no-debug-info</b> <p>If no debug info was found, then this option makes the program to fail. Otherwise, without this option, the program will attempt to compare properties of the binaries that are not related to debug info, like pure ELF properties.</p> </li> <li><b>--follow-dependencies | --fdeps</b> <p>For each dependency of the first argument of <b>abidiff</b>, if it’s found in the directory specified by the <b>--added-binaries-dir1</b> option, then construct an ABI corpus out of the dependency, add it to a set of corpora (called an ABI Corpus Group) that includes the first argument of <b>abidiff</b>.</p> <p>Similarly, for each dependency of the second argument of <b>abidiff</b>, if it’s found in the directory specified by the <b>--added-binaries-dir2</b> option, then construct an ABI corpus out of the dependency, add it to an ABI corpus group that includes the second argument of <b>abidiff</b>.</p> <p>These two ABI corpus groups are then compared against each other.</p> <p>Said otherwise, this makes <b>abidiff</b> compare the set of its first input and its dependencies against the set of its second input and its dependencies.</p> </li> <li><b>--harmless</b> <p>In the diff report, display only the harmless changes. By default, the harmless changes are filtered out of the diff report keep the clutter to a minimum and have a greater chance to spot real ABI issues.</p> </li> <li><b>--headers-dir1 | --hd1</b> &lt;headers-directory-path-1&gt; <p>Specifies where to find the public headers of the first shared library (or binary in general) that the tool has to consider. The tool will thus filter out ABI changes on types that are not defined in public headers.</p> <p>Note that several public header directories can be specified for the first shared library. In that case the <b>--headers-dir1</b> option should be present several times on the command line, like in the following example:</p> </li>
</ul> 
<pre>$ abidiff --headers-dir1 /some/path       \
          --headers-dir1 /some/other/path \
          binary-version-1 binary-version-2
</pre>
<dl> 
<dt>•</dt> 
<dd><b>--headers-dir2 | --hd2</b> &lt;headers-directory-path-2&gt; <p>Specifies where to find the public headers of the second shared library that the tool has to consider. The tool will thus filter out ABI changes on types that are not defined in public headers.</p> <p>Note that several public header directories can be specified for the second shared library. In that case the <b>--headers-dir2</b> option should be present several times like in the following example:</p> </dd>
</dl> 
<pre>$ abidiff --headers-dir2 /some/path       \
          --headers-dir2 /some/other/path \
          binary-version-1 binary-version-2
</pre>
<ul> <li><b>--header-file1 | --hf1</b> &lt;header-file-path-1&gt; <p>Specifies where to find one public header of the first shared library that the tool has to consider. The tool will thus filter out ABI changes on types that are not defined in public headers.</p> </li> <li><b>--header-file2 | --hf2</b> &lt;header-file-path-2&gt; <p>Specifies where to find one public header of the second shared library that the tool has to consider. The tool will thus filter out ABI changes on types that are not defined in public headers.</p> </li> <li><b>--help | -h</b> <p>Display a short help about the command and exit.</p> </li> <li><b>--ignore-soname</b> <p>Ignore differences in the SONAME when doing a comparison</p> </li> <li><b>--impacted-interfaces</b> <p>When showing leaf changes, this option instructs abidiff to show the list of impacted interfaces. This option is thus to be used in addition the <b>--leaf-changes-only</b> option, otherwise, it’s ignored.</p> </li> <li><b>--keep</b> &lt;<i>regex</i>&gt; <p>When reading the <i>first-shared-library</i> and <i>second-shared-library</i> ELF input files, keep the globally defined functions and variables which names match the regular expression <i>regex</i>. All other functions and variables are dropped on the floor and will thus not appear in the resulting diff report.</p> </li> <li><b>--keep-fn</b> &lt;<i>regex</i>&gt; <p>When reading the <i>first-shared-library</i> and <i>second-shared-library</i> ELF input files, keep the globally defined functions which name match the regular expression <i>regex</i>. All other functions are dropped on the floor and will thus not appear in the resulting diff report.</p> </li> <li><b>--keep-var</b> &lt;<i>regex</i>&gt; <p>When reading the <i>first-shared-library</i> and <i>second-shared-library</i> ELF input files, keep the globally defined which names match the regular expression <i>regex</i>. All other variables are dropped on the floor and will thus not appear in the resulting diff report.</p> </li> <li><b>--kmi-whitelist | -w</b> &lt;<i>path-to-whitelist</i>&gt; <p>When analyzing a Linux kernel binary, this option points to the white list of names of ELF symbols of functions and variables which ABI must be considered. That white list is called a “Kernel Module Interface white list”. This is because for the Kernel, we don’t talk about <b>ABI</b>; we rather talk about the interface between the Kernel and its module. Hence the term <b>KMI</b> rather than <b>ABI</b>.</p> <p>Any other function or variable which ELF symbol are not present in that white list will not be considered by this tool.</p> <p>If this option is not provided – thus if no white list is provided – then the entire KMI, that is, the set of all publicly defined and exported functions and global variables by the Linux Kernel binaries, is considered.</p> </li> <li><b>--leaf-changes-only|-l</b> only show leaf changes, so don’t show impact analysis report. This option implies <b>--redundant</b>. <p>The typical output of abidiff when comparing two binaries looks like this</p> </li>
</ul> 
<pre>$ abidiff libtest-v0.so libtest-v1.so
Functions changes summary: 0 Removed, 1 Changed, 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
1 function with some indirect sub-type change:
  [C]'function void fn(C&amp;)' at test-v1.cc:13:1 has some indirect sub-type changes:
    parameter 1 of type 'C&amp;' has sub-type changes:
      in referenced type 'struct C' at test-v1.cc:7:1:
        type size hasn't changed
        1 data member change:
         type of 'leaf* C::m0' changed:
           in pointed to type 'struct leaf' at test-v1.cc:1:1:
             type size changed from 32 to 64 bits
             1 data member insertion:
               'char leaf::m1', at offset 32 (in bits) at test-v1.cc:4:1
$
</pre>
<p>So in that example the report emits information about how the data member insertion change of “struct leaf” is reachable from function “void fn(C&amp;)”. In other words, the report not only shows the data member change on “struct leaf”, but it also shows the impact of that change on the function “void fn(C&amp;)”.</p>
<p>In abidiff parlance, the change on “struct leaf” is called a leaf change. So the <b>--leaf-changes-only --impacted-interfaces</b> options show, well, only the leaf change. And it goes like this:</p> 
<pre>$ abidiff -l libtest-v0.so libtest-v1.so
'struct leaf' changed:
  type size changed from 32 to 64 bits
  1 data member insertion:
    'char leaf::m1', at offset 32 (in bits) at test-v1.cc:4:1
  one impacted interface:
    function void fn(C&amp;)
$
</pre>
<p>Note how the report ends by showing the list of interfaces impacted by the leaf change.</p>
<p>Now if you don’t want to see that list of impacted interfaces, then you can just avoid using the <b>--impacted-interface</b> option. You can learn about that option below, in any case.</p>
<ul> <li><b>--list-dependencies | --ldeps</b> <p>This option lists all the dependencies of the input arguments of <b>abidiff</b> that are found in the directories specified by the options <b>--added-binaries-dir1</b> and <b>--added-binaries-dir2</b></p> </li> <li><b>--no-added-syms</b> <p>In the resulting report about the differences between <i>first-shared-library</i> and <i>second-shared-library</i>, do not display added functions or variables. Do not display added functions or variables ELF symbols either. All other kinds of changes are displayed unless they are explicitely forbidden by other options on the command line.</p> </li> <li><b>--no-assume-odr-for-cplusplus</b> <p>When analyzing a binary originating from C++ code using DWARF &lt;http://www.dwarfstd.org&gt; debug information, libabigail assumes the One Definition Rule &lt;https://en.wikipedia.org/wiki/One_Definition_Rule&gt; to speed-up the analysis. In that case, when several types have the same name in the binary, they are assumed to all be equal.</p> <p>This option disables that assumption and instructs libabigail to actually actually compare the types to determine if they are equal.</p> </li> <li><b>--no-architecture</b> <p>Do not take architecture in account when comparing ABIs.</p> </li> <li><b>--no-change-categorization | -x</b> <p>This option disables the categorization of changes into harmless and harmful changes. Note that this categorization is a pre-requisite for the filtering of changes so this option disables that filtering. The goal of this option is to speed-up the execution of the program for cases where the graph of changes is huge and where the user is just interested in looking at, for instance, leaf node changes without caring about their possible impact on interfaces. In that case, this option would be used along with the <b>--leaf-changes-only</b> one.</p> </li> <li><b>--no-corpus-path</b> <p>Do not emit the path attribute for the ABI corpus.</p> </li> <li><b>--no-default-suppression</b> <p>Do not load the default suppression specification files.</p> </li> <li><b>--no-harmful</b> <p>In the diff report, do not display the harmful changes. By default, only the harmful changes are displayed in diff report.</p> </li> <li><b>--no-leverage-dwarf-factorization</b> <p>When analyzing a binary which DWARF &lt;http://www.dwarfstd.org&gt; debug information was processed with the DWZ &lt;https://sourceware.org/dwz&gt; tool, the type information is supposed to be already factorized. That context is used by libabigail to perform some speed optimizations.</p> <p>This option disables those optimizations.</p> </li> <li><b>--no-linkage-name</b> <p>In the resulting report, do not display the linkage names of the added, removed, or changed functions or variables.</p> </li> <li><b>--no-linux-kernel-mode</b> <p>Without this option, if abidiff detects that the binaries it is looking at are Linux Kernel binaries (either vmlinux or modules) then it only considers functions and variables which ELF symbols are listed in the __ksymtab and __ksymtab_gpl sections.</p> <p>With this option, abidiff considers the binary as a non-special ELF binary. It thus considers functions and variables which are defined and exported in the ELF sense.</p> </li> <li><b>--no-redundant</b> <p>In the diff report, do <i>NOT</i> display redundant changes. A redundant change is a change that has been displayed elsewhere in the report. This option is switched on by default.</p> </li> <li><b>--no-show-locs</b></li>
</ul>

<p>Do not show information about where in the <i>second shared library</i> the respective type was changed.</p>
<ul> <li><b>--no-show-relative-offset-changes</b> <p>Without this option, when the offset of a data member changes, the change report not only mentions the older and newer offset, but it also mentions by how many bits the data member changes. With this option, the latter is not shown.</p> </li> <li><b>--no-unreferenced-symbols</b> <p>In the resulting report, do not display change information about function and variable symbols that are not referenced by any debug information. Note that for these symbols not referenced by any debug information, the change information displayed is either added or removed symbols.</p> </li> <li><b>--non-reachable-types|-t</b> <p>Analyze and emit change reports for all the types of the binary, including those that are not reachable from global functions and variables.</p> <p>This option might incur some serious performance degradation as the number of types analyzed can be huge. However, if paired with the <b>--headers-dir{1,2}</b> and/or <b>header-file{1,2}</b> options, the additional non-reachable types analyzed are restricted to those defined in public headers files, thus hopefully making the performance hit acceptable.</p> <p>Also, using this option alongside suppression specifications (by also using the <b>--suppressions</b> option) might help keep the number of analyzed types (and the potential performance degradation) in control.</p> <p>Note that without this option, only types that are reachable from global functions and variables are analyzed, so the tool detects and reports changes on these reachable types only.</p> </li> <li><b>--redundant</b> <p>In the diff report, do display redundant changes. A redundant change is a change that has been displayed elsewhere in the report.</p> </li> <li><b>--show-bits</b> <p>Show sizes and offsets in bits, not bytes. This option is activated by default.</p> </li> <li><b>--show-bytes</b> <p>Show sizes and offsets in bytes, not bits. By default, sizes and offsets are shown in bits.</p> </li> <li><b>--show-dec</b> <p>Show sizes and offsets in decimal base. This option is activated by default.</p> </li> <li><b>--show-hex</b> <p>Show sizes and offsets in hexadecimal base.</p> </li> <li><b>--stat</b> <p>Rather than displaying the detailed ABI differences between <i>first-shared-library</i> and <i>second-shared-library</i>, just display some summary statistics about these differences.</p> </li> <li><b>--stats</b> <p>Emit statistics about various internal things.</p> </li> <li><b>--suppressions | --suppr</b> &lt;<i>path-to-suppressions</i>&gt; <p>Use a suppression specification file located at <i>path-to-suppressions</i>. Note that this option can appear multiple times on the command line. In that case, all of the provided suppression specification files are taken into account.</p> <p>Please note that, by default, if this option is not provided, then the default suppression specification files are loaded .</p> </li> <li><b>--symtabs</b> <p>Only display the symbol tables of the <i>first-shared-library</i> and <i>second-shared-library</i>.</p> </li> <li><b>--verbose</b> <p>Emit verbose logs about the progress of miscellaneous internal things.</p> </li> <li><b>--version | -v</b> <p>Display the version of the program and exit.</p> </li>
</ul>
<h3>Return values</h3>
<p>The exit code of the <b>abidiff</b> command is either 0 if the ABI of the binaries being compared are equal, or non-zero if they differ or if the tool encountered an error.</p>
<p>In the later case, the exit code is a 8-bits-wide bit field in which each bit has a specific meaning.</p>
<p>The first bit, of value 1, named <b>ABIDIFF_ERROR</b> means there was an error.</p>
<p>The second bit, of value 2, named <b>ABIDIFF_USAGE_ERROR</b> means there was an error in the way the user invoked the tool. It might be set, for instance, if the user invoked the tool with an unknown command line switch, with a wrong number or argument, etc. If this bit is set, then the <b>ABIDIFF_ERROR</b> bit must be set as well.</p>
<p>The third bit, of value 4, named <b>ABIDIFF_ABI_CHANGE</b> means the ABI of the binaries being compared are different.</p>
<p>The fourth bit, of value 8, named <b>ABIDIFF_ABI_INCOMPATIBLE_CHANGE</b> means the ABI of the binaries compared are different in an incompatible way. If this bit is set, then the <b>ABIDIFF_ABI_CHANGE</b> bit must be set as well. If the <b>ABIDIFF_ABI_CHANGE</b> is set and the <b>ABIDIFF_INCOMPATIBLE_CHANGE</b> is <i>NOT</i> set, then it means that the ABIs being compared might or might not be compatible. In that case, a human being needs to review the ABI changes to decide if they are compatible or not.</p>
<p>Note that, at the moment, there are only a few kinds of ABI changes that would result in setting the flag <b>ABIDIFF_ABI_INCOMPATIBLE_CHANGE</b>. Those ABI changes are either:</p> <ul> <li>the removal of the symbol of a function or variable that has been defined and exported.</li> <li>the modification of the index of a member of a virtual function table (for C++ programs and libraries).</li>
</ul>
<p>With time, when more ABI change patterns are found to <i>always</i> constitute incompatible ABI changes, we will adapt the code to recognize those cases and set the <b>ABIDIFF_ABI_INCOMPATIBLE_CHANGE</b> accordingly. So, if you find such patterns, please let us know.</p>
<p>The remaining bits are not used for the moment.</p> <h3>Usage examples</h3> <dl> 
<dt>1.</dt> 
<dd>Detecting an ABI change in a sub-type of a function:</dd>
</dl> 
<pre>$ cat -n test-v0.cc
         1      // Compile this with:
         2      //   g++ -g -Wall -shared -o libtest-v0.so test-v0.cc
         3
         4      struct S0
         5      {
         6        int m0;
         7      };
         8
         9      void
        10      foo(S0* /*parameter_name*/)
        11      {
        12        // do something with parameter_name.
        13      }
$
$ cat -n test-v1.cc
         1      // Compile this with:
         2      //   g++ -g -Wall -shared -o libtest-v1.so test-v1.cc
         3
         4      struct type_base
         5      {
         6        int inserted;
         7      };
         8
         9      struct S0 : public type_base
        10      {
        11        int m0;
        12      };
        13
        14      void
        15      foo(S0* /*parameter_name*/)
        16      {
        17        // do something with parameter_name.
        18      }
$
$ g++ -g -Wall -shared -o libtest-v0.so test-v0.cc
$ g++ -g -Wall -shared -o libtest-v1.so test-v1.cc
$
$ abidiff libtest-v0.so libtest-v1.so; echo &quot;exit code: $?&quot;
Functions changes summary: 0 Removed, 1 Changed, 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
1 function with some indirect sub-type change:
  [C]'function void foo(S0*)' has some indirect sub-type changes:
        parameter 0 of type 'S0*' has sub-type changes:
          in pointed to type 'struct S0':
            size changed from 32 to 64 bits
            1 base class insertion:
              struct type_base
            1 data member change:
             'int S0::m0' offset changed from 0 to 32
exit code: 4
$
</pre>
<p>Note how the exit code is 4, meaning the third bit ABIDIFF_ABI_CHANGE of value 4 is set to 1. This means the tool categorizes the ABI change as harmful and thus requires a user review.</p> <dl> 
<dt>2.</dt> 
<dd>Detecting an incompatible ABI change in the type of a function:</dd>
</dl> 
<pre>$ cat -n test-v0.cc
     1  // Compile this with:
     2  //   g++ -g -Wall -shared -o libtest-v0.so test-v0.cc
     3
     4  struct S0
     5  {
     6    int m0;
     7  };
     8
     9  S0
    10  foo()
    11  {
    12    S0 s = {};
    13    return s;
    14  }
$
$ cat -n test-v1.cc
     1  // Compile this with:
     2  //   g++ -g -Wall -shared -o libtest-v1.so test-v1.cc
     3
     4  struct type_base
     5  {
     6    int inserted;
     7  };
     8
     9  struct S0 : public type_base
    10  {
    11    int m0;
    12  };
    13
    14  S0
    15  foo()
    16  {
    17    S0 s = {};
    18    return s;
    19  }
$
$ g++ -g -Wall -shared -o libtest-v0.so test-v0.cc
$ g++ -g -Wall -shared -o libtest-v1.so test-v1.cc
$
$ abidiff libtest-v0.so libtest-v1.so; echo &quot;exit code: $?&quot;
Functions changes summary: 0 Removed, 1 Changed, 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
1 function with incompatible sub-type changes:
  [C] 'function S0 foo(void)' at test-v0.cc:10:1 has some sub-type changes:
    return type changed:
      type size changed from 32 to 64 (in bits)
      1 base class insertion:
        struct type_base at test-v1.cc:4:1
      1 data member change:
        'int m0' offset changed from 0 to 32 (in bits) (by +32 bits)
exit code: 12
$
</pre>
<p>Note how the exit code is 12, meaning both the third bit ABIDIFF_ABI_CHANGE of value 4 and the fourth bit ABIDIFF_ABI_INCOMPATIBLE_CHANGE of value 8 are set to 1. This means the tool categorizes the ABI change as incompatible. It’s an ABI break.</p> <dl> 
<dt>3.</dt> 
<dd>Detecting another change in a sub-type of a function:</dd>
</dl> 
<pre>$ cat -n test-v0.cc
         1      // Compile this with:
         2      //   g++ -g -Wall -shared -o libtest-v0.so test-v0.cc
         3
         4      struct S0
         5      {
         6        int m0;
         7      };
         8
         9      void
        10      foo(S0&amp; /*parameter_name*/)
        11      {
        12        // do something with parameter_name.
        13      }
$
$ cat -n test-v1.cc
         1      // Compile this with:
         2      //   g++ -g -Wall -shared -o libtest-v1.so test-v1.cc
         3
         4      struct S0
         5      {
         6        char inserted_member;
         7        int m0;
         8      };
         9
        10      void
        11      foo(S0&amp; /*parameter_name*/)
        12      {
        13        // do something with parameter_name.
        14      }
$
$ g++ -g -Wall -shared -o libtest-v0.so test-v0.cc
$ g++ -g -Wall -shared -o libtest-v1.so test-v1.cc
$
$ abidiff libtest-v0.so libtest-v1.so; echo &quot;exit code: $?&quot;
Functions changes summary: 0 Removed, 1 Changed, 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
1 function with some indirect sub-type change:
  [C]'function void foo(S0&amp;)' has some indirect sub-type changes:
        parameter 0 of type 'S0&amp;' has sub-type changes:
          in referenced type 'struct S0':
            size changed from 32 to 64 bits
            1 data member insertion:
              'char S0::inserted_member', at offset 0 (in bits)
            1 data member change:
             'int S0::m0' offset changed from 0 to 32
exit code: 4
$
</pre>
<dl> 
<dt>4.</dt> 
<dd>Detecting that functions got removed or added to a library:</dd>
</dl> 
<pre>$ cat -n test-v0.cc
         1      // Compile this with:
         2      //   g++ -g -Wall -shared -o libtest-v0.so test-v0.cc
         3
         4      struct S0
         5      {
         6        int m0;
         7      };
         8
         9      void
        10      foo(S0&amp; /*parameter_name*/)
        11      {
        12        // do something with parameter_name.
        13      }
$
$ cat -n test-v1.cc
         1      // Compile this with:
         2      //   g++ -g -Wall -shared -o libtest-v1.so test-v1.cc
         3
         4      struct S0
         5      {
         6        char inserted_member;
         7        int m0;
         8      };
         9
        10      void
        11      bar(S0&amp; /*parameter_name*/)
        12      {
        13        // do something with parameter_name.
        14      }
$
$ g++ -g -Wall -shared -o libtest-v0.so test-v0.cc
$ g++ -g -Wall -shared -o libtest-v1.so test-v1.cc
$
$ abidiff libtest-v0.so libtest-v1.so; echo &quot;exit code: $?&quot;
Functions changes summary: 1 Removed, 0 Changed, 1 Added functions
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
1 Removed function:
  'function void foo(S0&amp;)'    {_Z3fooR2S0}
1 Added function:
  'function void bar(S0&amp;)'    {_Z3barR2S0}
exit code: 12
$
</pre>
<dl> 
<dt>5.</dt> 
<dd>Comparing two sets of binaries that are passed on the command line:</dd>
</dl> 
<pre>$ abidiff --add-binaries1=file2-v1              \
          --add-binaries2=file2-v2,file2-v1     \
          --added-binaries-dir1 dir1            \
          --added-binaries-dir2 dir2            \
          file1-v1 file1-v2
</pre>
<p>Note that the files <b>file2-v1</b>, and <b>file2-v2</b> are to be found in <b>dir1</b> and <b>dir2</b> or in the current directory.</p>
<dl> 
<dt>6.</dt> 
<dd>Compare two libraries and their dependencies:</dd>
</dl> 
<pre>$ abidiff --follow-dependencies                      \
          --added-binaries-dir1 /some/where          \
          --added-binaries-dir2 /some/where/else     \
          foo bar
</pre>
<p>This compares the set of binaries comprised by <b>foo</b> and its dependencies against the set of binaries comprised by <b>bar</b> and its dependencies.</p>
<h3>abipkgdiff</h3>
<p><b>abipkgdiff</b> compares the Application Binary Interfaces (ABI) of the ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; binaries contained in two sets of software packages. The software package formats currently supported are Deb &lt;https://en.wikipedia.org/wiki/Deb_%28file_format%29&gt;, RPM &lt;https://en.wikipedia.org/wiki/RPM_Package_Manager&gt;, tar &lt;https://en.wikipedia.org/wiki/Tar_%28computing%29&gt; archives (either compressed or not) and plain directories that contain binaries.</p>
<p>The ABI of the binaries contained in the second set of packages is compared against the ABI of the binaries contained in the first set of packages.</p>
<p>For a comprehensive ABI change report that includes changes about function and variable sub-types, the two input package sets must be accompanied with their debug information packages that contain debug information either in DWARF &lt;http://www.dwarfstd.org&gt;, CTF &lt;https://raw.githubusercontent.com/wiki/oracle/binutils-gdb/files/ctf-spec.pdf&gt; or in BTF &lt;https://docs.kernel.org/bpf/btf.html&gt; formats. Please note however that some packages contain binaries that embed the debug information directly in a section of said binaries. In those cases, obviously, no separate debug information package is needed as the tool will find the debug information inside the binaries.</p>
<p>By default, <b>abipkgdiff</b> uses debug information in DWARF &lt;http://www.dwarfstd.org&gt; format, if present, otherwise it compares binaries interfaces using debug information in CTF &lt;https://raw.githubusercontent.com/wiki/oracle/binutils-gdb/files/ctf-spec.pdf&gt; or in BTF &lt;https://docs.kernel.org/bpf/btf.html&gt; formats, if present. Finally, if no debug info in these formats is found, it only considers ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols and report about their addition or removal.</p>
<p>This tool uses the libabigail library to analyze the binary as well as its associated debug information. Here is its general mode of operation.</p>
<p>When instructed to do so, a binary and its associated debug information is read and analyzed. To that effect, libabigail analyzes by default the descriptions of the types reachable by the interfaces (functions and variables) that are visible outside of their translation unit. Once that analysis is done, an Application Binary Interface Corpus is constructed by only considering the subset of types reachable from interfaces associated to ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the binary. It’s that final ABI corpus which libabigail considers as representing the ABI of the analyzed binary.</p>
<p>Libabigail then has capabilities to generate textual representations of ABI Corpora, compare them, analyze their changes and report about them.</p> <h3>Invocation</h3> 
<pre>abipkgdiff [options] &lt;package1&gt; &lt;package2&gt;
</pre>
<p><b>package1</b> and <b>package2</b> are the packages that contain the binaries to be compared.</p>
<p>An alternate invocation style would be:</p> 
<pre>abipkgdiff [options] --set1 &lt;pkg1-v1&gt; &lt;pkg2-v1&gt; &lt;pkg3-v1&gt; \
                     --set2 &lt;pkg1-v2&gt; &lt;pkg2-v2&gt; &lt;pkg3-v2&gt;
</pre>
<p>where the ABI of binaries contained in the second set of packages are compared against binaries contained in the first set of packages.</p> <h3>Environment</h3>
<p>abipkgdiff loads two default suppression specifications files, merges their content and use it to filter out ABI change reports that might be considered as false positives to users.</p> <ul> <li>Default system-wide suppression specification file <p>It’s located by the optional environment variable LIBABIGAIL_DEFAULT_SYSTEM_SUPPRESSION_FILE. If that environment variable is not set, then abipkgdiff tries to load the suppression file $libdir/libabigail/libabigail-default.abignore. If that file is not present, then no default system-wide suppression specification file is loaded.</p> </li> <li>Default user suppression specification file. <p>It’s located by the optional environment LIBABIGAIL_DEFAULT_USER_SUPPRESSION_FILE. If that environment variable is not set, then abipkgdiff tries to load the suppression file $HOME/.abignore. If that file is not present, then no default user suppression specification is loaded.</p> </li>
</ul><p>In addition to those default suppression specification files, abipkgdiff will also look inside the packages being compared and if it sees a file that ends with the extension <b>.abignore</b>, then it will consider it as a suppression specification and it will combine it to the default suppression specification that might be already loaded.</p>
<p>The user might as well use the <b>--suppressions</b> option (that is documented further below) to provide a suppression specification.</p> <h3>Options</h3> <ul> <li><b>--allow-non-exported-interfaces</b> <p>When looking at the debug information accompanying a binary, this tool analyzes the descriptions of the types reachable by the interfaces (functions and variables) that are visible outside of their translation unit. Once that analysis is done, an ABI corpus is constructed by only considering the subset of types reachable from interfaces associated to ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the binary. It’s those final ABI Corpora that are compared by this tool.</p> <p>The problem with that approach however is that analyzing all the interfaces that are visible from outside their translation unit can amount to a lot of data, especially when those binaries are applications, as opposed to shared libraries. One example of such applications is the Linux Kernel &lt;https://kernel.org/&gt;. Analyzing massive ABI Corpora like these can be extremely slow.</p> <p>In the presence of an “average sized” binary however one can afford having libabigail analyze all interfaces that are visible outside of their translation unit, using this option.</p> <p>Note that this option is turned on by default, unless we are in the presence of the Linux Kernel &lt;https://kernel.org/&gt;.</p> </li> <li><b>--btf</b></li>
</ul> <p>This is used to compare packages with BTF &lt;https://docs.kernel.org/bpf/btf.html&gt; debug information, if present.</p><dl> 
<dt>•</dt> 
<dd><b>--ctf</b></dd>
</dl> <p>This is used to compare packages with CTF &lt;https://raw.githubusercontent.com/wiki/oracle/binutils-gdb/files/ctf-spec.pdf&gt; debug information, if present.</p><ul> <li><b>--debug-info-pkg1 | --d1</b> &lt;path&gt; <p>For cases where the debug information for <i>package1</i> is split out into a separate file, tells <b>abipkgdiff</b> where to find that separate debug information package.</p> <p>Note that the debug info for <i>package1</i> can have been split into several different debug info packages. In that case, several instances of this options can be provided, along with those several different debug info packages.</p> </li> <li><b>--debug-info-pkg2 | --d2</b> &lt;path&gt; <p>For cases where the debug information for <i>package2</i> is split out into a separate file, tells <b>abipkgdiff</b> where to find that separate debug information package.</p> <p>Note that the debug info for <i>package2</i> can have been split into several different debug info packages. In that case, several instances of this options can be provided, along with those several different debug info packages.</p> </li> <li><b>--devel-pkg1 | --devel1</b> &lt;path&gt; <p>Specifies where to find the Development Package &lt;https://fedoraproject.org/wiki/Packaging:Guidelines?rd=Packaging/Guidelines#Devel_Packages&gt; associated with the first package to be compared. That Development Package &lt;https://fedoraproject.org/wiki/Packaging:Guidelines?rd=Packaging/Guidelines#Devel_Packages&gt; at <b>path</b> should at least contain header files in which public types exposed by the libraries (of the first package to be compared) are defined. When this option is provided, the tool filters out reports about ABI changes to types that are <i>NOT</i> defined in these header files.</p> </li> <li><b>--devel-pkg2 | --devel2</b> &lt;path&gt; <p>Specifies where to find the Development Package &lt;https://fedoraproject.org/wiki/Packaging:Guidelines?rd=Packaging/Guidelines#Devel_Packages&gt; associated with the second package to be compared. That Development Package &lt;https://fedoraproject.org/wiki/Packaging:Guidelines?rd=Packaging/Guidelines#Devel_Packages&gt; at <b>path</b> should at least contains header files in which public types exposed by the libraries (of the second package to be compared) are defined. When this option is provided, the tool filters out reports about ABI changes to types that are <i>NOT</i> defined in these header files.</p> </li> <li><b>--drop-private-types</b> <p>This option is to be used with the <b>--devel-pkg1</b> and <b>--devel-pkg2</b> options. With this option, types that are <i>NOT</i> defined in the headers are entirely dropped from the internal representation build by Libabigail to represent the ABI. They thus don’t have to be filtered out from the final ABI change report because they are not even present in Libabigail’s representation.</p> <p>Without this option however, those private types are kept in the internal representation and later filtered out from the report.</p> <p>This options thus potentially makes Libabigail consume less memory. It’s meant to be mainly used to optimize the memory consumption of the tool on binaries with a lot of publicly defined and exported types.</p> </li> <li><b>--dso-only</b> <p>Compare ELF files that are shared libraries, only. Do not compare executable files, for instance.</p> </li> <li><b>--exported-interfaces-only</b> <p>By default, when looking at the debug information accompanying a binary, this tool analyzes the descriptions of the types reachable by the interfaces (functions and variables) that are visible outside of their translation unit. Once that analysis is done, an ABI corpus is constructed by only considering the subset of types reachable from interfaces associated to ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the binary. It’s those final ABI Corpora that are compared by this tool.</p> <p>The problem with that approach however is that analyzing all the interfaces that are visible from outside their translation unit can amount to a lot of data, especially when those binaries are applications, as opposed to shared libraries. One example of such applications is the Linux Kernel &lt;https://kernel.org/&gt;. Analyzing massive ABI corpora like these can be extremely slow.</p> <p>To mitigate that performance issue, this option allows libabigail to only analyze types that are reachable from interfaces associated with defined and exported ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols.</p> <p>Note that this option is turned on by default when analyzing the Linux Kernel &lt;https://kernel.org/&gt;. Otherwise, it’s turned off by default.</p> </li> <li><b>--fail-no-dbg</b> <p>Make the program fail and return a non-zero exit code if couldn’t read any of the debug information that comes from the debug info packages that were given on the command line. If no debug info package were provided on the command line then this option is not active.</p> <p>Note that the non-zero exit code returned by the program as a result of this option is the constant <b>ABIDIFF_ERROR</b>. To know the numerical value of that constant, please refer to the exit code documentation.</p> </li> <li><b>--full-impact|-f</b> <p>When comparing two Linux Kernel packages, this function instructs <b>abipkgdiff</b> to emit the so-called <b>full impact report</b>, which is the default report kind emitted by the <b>abidiff</b> tool:</p> </li>
</ul> 
<pre>$ abidiff libtest-v0.so libtest-v1.so
Functions changes summary: 0 Removed, 1 Changed, 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
1 function with some indirect sub-type change:
  [C]'function void fn(C&amp;)' at test-v1.cc:13:1 has some indirect sub-type changes:
    parameter 1 of type 'C&amp;' has sub-type changes:
      in referenced type 'struct C' at test-v1.cc:7:1:
        type size hasn't changed
        1 data member change:
         type of 'leaf* C::m0' changed:
           in pointed to type 'struct leaf' at test-v1.cc:1:1:
             type size changed from 32 to 64 bits
             1 data member insertion:
               'char leaf::m1', at offset 32 (in bits) at test-v1.cc:4:1
$
</pre>
<ul> <li><b>--harmless</b> <p>In the diff report, display only the harmless changes. By default, the harmless changes are filtered out of the diff report keep the clutter to a minimum and have a greater chance to spot real ABI issues.</p> </li> <li><b>--help | -h</b> <p>Display a short help about the command and exit.</p> </li> <li><b>--ignore-soname</b> <p>If two binaries with different SONAMEs have the same name in the old and new packages to be compared, this option forces abipkgdiff to compare them regardless of their obvious SONAME change. This allows the analysis of the ABI changes that might have led developers to change the SONAME.</p> </li> <li><b>--impacted-interfaces</b></li>
</ul>

<p>When showing leaf changes, this option instructs abipkgdiff to show the list of impacted interfaces. This option is thus to be used in addition to the <b>--leaf-changes-only</b> option, or, when comparing two Linux Kernel packages. Otherwise, it’s simply ignored.</p>
<ul> <li><b>--keep-tmp-files</b> <p>Do not erase the temporary directory files that are created during the execution of the tool.</p> </li> <li><b>--leaf-changes-only|-l</b> only show leaf changes, so don’t show impact analysis report. This option implies <b>--redundant</b> <p>The typical output of <b>abipkgdiff</b> and <b>abidiff</b> when comparing two binaries, that we shall call <b>full impact report</b>, looks like this</p> </li>
</ul> 
<pre>$ abidiff libtest-v0.so libtest-v1.so
Functions changes summary: 0 Removed, 1 Changed, 0 Added function
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
1 function with some indirect sub-type change:
  [C]'function void fn(C&amp;)' at test-v1.cc:13:1 has some indirect sub-type changes:
    parameter 1 of type 'C&amp;' has sub-type changes:
      in referenced type 'struct C' at test-v1.cc:7:1:
        type size hasn't changed
        1 data member change:
         type of 'leaf* C::m0' changed:
           in pointed to type 'struct leaf' at test-v1.cc:1:1:
             type size changed from 32 to 64 bits
             1 data member insertion:
               'char leaf::m1', at offset 32 (in bits) at test-v1.cc:4:1
$
</pre>
<p>So in that example the report emits information about how the data member insertion change of “struct leaf” is reachable from function “void fn(C&amp;)”. In other words, the report not only shows the data member change on “struct leaf”, but it also shows the impact of that change on the function “void fn(C&amp;)”.</p>
<p>In abidiff (and abipkgdiff) parlance, the change on “struct leaf” is called a leaf change. So the <b>--leaf-changes-only</b> <b>--impacted-interfaces</b> options show, well, only the leaf change. And it goes like this:</p> 
<pre>$ abidiff -l libtest-v0.so libtest-v1.so
'struct leaf' changed:
  type size changed from 32 to 64 bits
  1 data member insertion:
    'char leaf::m1', at offset 32 (in bits) at test-v1.cc:4:1
  one impacted interface:
    function void fn(C&amp;)
$
</pre>
<p>Note how the report ends up by showing the list of interfaces impacted by the leaf change. That’s the effect of the additional <b>--impacted-interfaces</b> option.</p>
<p>Now if you don’t want to see that list of impacted interfaces, then you can just avoid using the <b>--impacted-interface</b> option. You can learn about that option below, in any case.</p>
<p>Please note that when comparing two Linux Kernel packages, it’s this <b>leaf changes report</b> that is emitted, by default. The normal so-called <b>full impact report</b> can be emitted with the option <b>--full-impact</b> which is documented later below.</p>
<ul> <li><b>--linux-kernel-abi-whitelist | -w</b> &lt;<i>path-to-whitelist</i>&gt; <p>When comparing two Linux kernel RPM packages, this option points to the white list of names of ELF symbols of functions and variables that must be compared for ABI changes. That white list is called a “Linux kernel ABI white list”.</p> <p>Any other function or variable which ELF symbol are not present in that white list will not be considered by the ABI comparison process.</p> <p>If this option is not provided – thus if no white list is provided – then the ABI of all publicly defined and exported functions and global variables by the Linux Kernel binaries are compared.</p> <p>Please note that if a white list package is given in parameter, this option handles it just fine, like if the –wp option was used.</p> </li> <li><b>--no-abignore</b> <p>Do not search the package for the presence of suppression files.</p> </li> <li><b>--no-added-binaries</b> <p>Do not show the list of binaries that got added to the second package.</p> <p>Please note that the presence of such added binaries is not considered like an ABI change by this tool; as such, it doesn’t have any impact on the exit code of the tool. It does only have an informational value. Removed binaries are, however, considered as an ABI change.</p> </li> <li><b>--no-added-syms</b> <p>Do not show the list of functions, variables, or any symbol that was added.</p> </li> <li><b>--no-assume-odr-for-cplusplus</b> <p>When analysing a binary originating from C++ code using DWARF &lt;http://www.dwarfstd.org&gt; debug information, libabigail assumes the One Definition Rule &lt;https://en.wikipedia.org/wiki/One_Definition_Rule&gt; to speed-up the analysis. In that case, when several types have the same name in the binary, they are assumed to all be equal.</p> <p>This option disables that assumption and instructs libabigail to actually actually compare the types to determine if they are equal.</p> </li> <li><b>--no-default-suppression</b> <p>Do not load the default suppression specification files.</p> </li> <li><b>--no-leverage-dwarf-factorization</b> <p>When analysing a binary which DWARF &lt;http://www.dwarfstd.org&gt; debug information was processed with the DWZ &lt;https://sourceware.org/dwz&gt; tool, the type information is supposed to be already factorized. That context is used by libabigail to perform some speed optimizations.</p> <p>This option disables those optimizations.</p> </li> <li><b>--no-linkage-name</b> <p>In the resulting report, do not display the linkage names of the added, removed, or changed functions or variables.</p> </li> <li><b>--no-parallel</b> <p>By default, <b>abipkgdiff</b> will use all the processors it has available to execute concurrently. This option tells it not to extract packages or run comparisons in parallel.</p> </li> <li><b>--non-reachable-types|-t</b> <p>Analyze and emit change reports for all the types of the binary, including those that are not reachable from global functions and variables.</p> <p>This option might incur some serious performance degradation as the number of types analyzed can be huge. However, if paired with the <b>--devel-pkg{1,2}</b> options, the additional non-reachable types analyzed are restricted to those defined in the public headers files carried by the referenced development packages, thus hopefully making the performance hit acceptable.</p> <p>Also, using this option alongside suppression specifications (by also using the <b>--suppressions</b> option) might help keep the number of analyzed types (and the potential performance degradation) in control.</p> <p>Note that without this option, only types that are reachable from global functions and variables are analyzed, so the tool detects and reports changes on these reachable types only.</p> </li> <li><b>--no-show-locs</b></li>
</ul>

<p>Do not show information about where in the <i>second shared library</i> the respective type was changed.</p>
<dl> 
<dt>•</dt> 
<dd><b>--no-show-relative-offset-changes</b></dd>
</dl> <p>Without this option, when the offset of a data member changes, the change report not only mentions the older and newer offset, but it also mentions by how many bits the data member changes. With this option, the latter is not shown.</p><ul> <li><b>--no-unreferenced-symbols</b> <p>In the resulting report, do not display change information about function and variable symbols that are not referenced by any debug information. Note that for these symbols not referenced by any debug information, the change information displayed is either added or removed symbols.</p> </li> <li><b>--show-bits</b> <p>Show sizes and offsets in bits, not bytes. This option is activated by default.</p> </li> <li><b>--show-bytes</b> <p>Show sizes and offsets in bytes, not bits. By default, sizes and offsets are shown in bits.</p> </li> <li><b>--show-dec</b> <p>Show sizes and offsets in decimal base. This option is activated by default.</p> </li> <li><b>--show-hex</b> <p>Show sizes and offsets in hexadecimal base.</p> </li> <li><b>--show-identical-binaries</b></li>
</ul>

<p>Show the names of the all binaries compared, including the binaries whose ABI compare equal. By default, when this option is not provided, only binaries with ABI changes are mentionned in the output.</p>
<ul> <li><b>--private-dso</b> <p>By default, <b>abipkgdiff</b> does not compare DSOs that are private to the RPM package. A private DSO is a DSO which SONAME is <i>NOT</i> advertised in the “provides” property of the RPM.</p> <p>This option instructs <b>abipkgdiff</b> to <i>also</i> compare DSOs that are <i>NOT</i> advertised in the “provides” property of the RPM.</p> <p>Please note that the fact that (by default) <b>abipkgdiff</b> skips private DSO is a feature that is available only for RPMs, at the moment. We would happily accept patches adding that feature for other package formats.</p> </li> <li><b>--redundant</b></li>
</ul>

<p>In the diff reports, do display redundant changes. A redundant change is a change that has been displayed elsewhere in a given report.</p>
<dl> 
<dt>•</dt> 
<dd><b>--self-check</b> <p>This is used to test the underlying Libabigail library. When in used, the command expects only on input package, along with its associated debug info packages. The command then compares each binary inside the package against its own ABIXML representation. The result of the comparison should yield the empty set if Libabigail behaves correctly. Otherwise, it means there is an issue that ought to be fixed. This option is used by people interested in Libabigail development for regression testing purposes. Here is an example of the use of this option:</p> </dd>
</dl> 
<pre>$ abipkgdiff --self-check --d1 mesa-libGLU-debuginfo-9.0.1-3.fc33.x86_64.rpm  mesa-libGLU-9.0.1-3.fc33.x86_64.rpm
 ==== SELF CHECK SUCCEEDED for 'libGLU.so.1.3.1' ====
$
</pre>
<ul> <li><b>--set1</b> &lt;package1-path&gt; &lt;package2-path&gt; &lt;package2-path&gt; … <p>Specifies the first set of packages whose binaries are to be compared against the second one. Note that the second set of packages is to be specified using the option <b>--set2</b>.</p> </li> <li><b>--set2</b> &lt;package1-path&gt; &lt;package2-path&gt; &lt;package2-path&gt; … <p>Specifies the second set of packages whose binaries are to be compared against the second one. Note that the first set of packages is to be specified using the option <b>--set1</b>.</p> </li> <li><b>--suppressions | --suppr</b> &lt;<i>path-to-suppressions</i>&gt; <p>Use a suppression specification file located at <i>path-to-suppressions</i>. Note that this option can appear multiple times on the command line. In that case, all of the suppression specification files are taken into account.</p> <p>Please note that, by default, if this option is not provided, then the default suppression specification files are loaded .</p> </li> <li><i>–version | -v</i> <p>Display the version of the program and exit.</p> </li> <li><b>--wp</b> &lt;<i>path-to-whitelist-package</i>&gt; <p>When comparing two Linux kernel RPM packages, this option points an RPM package containining several white lists of names of ELF symbols of functions and variables that must be compared for ABI changes. Those white lists are called “Linux kernel ABI white lists”.</p> <p>From the content of that white list package, this program then chooses the appropriate Linux kernel ABI white list to consider when comparing the ABI of Linux kernel binaries contained in the Linux kernel packages provided on the command line.</p> <p>That choosen Linux kernel ABI white list contains the list of names of ELF symbols of functions and variables that must be compared for ABI changes.</p> <p>Any other function or variable which ELF symbol are not present in that white list will not be considered by the ABI comparison process.</p> <p>Note that this option can be provided twice (not mor than twice), specifying one white list package for each Linux Kernel package that is provided on the command line.</p> <p>If this option is not provided – thus if no white list is provided – then the ABI of all publicly defined and exported functions and global variables by the Linux Kernel binaries are compared.</p> </li> <li><b>--verbose</b> <p>Emit verbose progress messages.</p> </li> <li><b>--verbose-diff</b> <p>Emit timed verbose progress messages about the diffing process. This option implies the –verbose one.</p> </li>
</ul>
<h3>Return value</h3>
<p>The exit code of the <b>abipkgdiff</b> command is either 0 if the ABI of the binaries compared are equal, or non-zero if they differ or if the tool encountered an error.</p>
<p>In the later case, the value of the exit code is the same as for the abidiff tool.</p> <h3>kmidiff</h3>
<p><b>kmidiff</b> compares the binary Kernel Module Interfaces of two Linux Kernel trees. The binary KMI is the interface that the Linux Kernel exposes to its modules. The trees we are interested in here are the result of the build of the Linux Kernel source tree.</p> <h3>General approach</h3>
<p>And example of how to build your kernel if you want to compare it to another one using kmidiff is:</p> 
<pre>git clone -b v4.5 git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git linux/v4.5
cd linux/v4.5
make allyesconfig all
</pre>
<p>Then install the modules into a directory, for instance, the build/modules sub-directory of the your kernel source tree:</p> 
<pre>mkdir build/modules
make modules_install INSTALL_MOD_DIR=build/modules
</pre>
<p>Then construct a list of interfaces exported by the kernel, that you want to compare:</p> 
<pre>cat &gt; kmi-whitelist &lt;&lt; EOF
[kernel_4.5_kmi_whitelist]
 init_task
 schedule
 dev_queue_xmit
 __kmalloc
 printk
EOF
</pre>
<p>Suppose you’ve done something similar for the v4.6 branch of the Linux kernel, you now have these two directories: <b>linux/v4.5</b> and <b>linux/v4.6</b>. Their modules are present under the directories <b>linux/v4.5/build/modules</b> and <b>linux/v4.6/build/modules</b>.</p>
<p>To Comparing their KMI <b>kmidiff</b> needs to know where to find the vmlinux binaries and their associated modules. Here would be what the command line looks like:</p> 
<pre>kmidiff                                     \
  --kmi-whitelist  linux/v4.6/kmi-whitelist \
  --vmlinux1       linux/v4.5/vmlinux       \
  --vmlinux2       linux/v4.6/vmlinux       \
                   linux/v4.5/build/modules \
                   linux/v4.6/build/modules
</pre>
<p>This tool uses the libabigail library to analyze the binary as well as its associated debug information. Here is its general mode of operation.</p>
<p>When instructed to do so, a binary and its associated debug information is read and analyzed. To that effect, libabigail analyzes by default the descriptions of the types reachable by the interfaces (functions and variables) that are visible outside of their translation unit. Once that analysis is done, an Application Binary Interface Corpus is constructed by only considering the subset of types reachable from interfaces associated to ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the binary. It’s that final ABI corpus which libabigail considers as representing the ABI of the analyzed binary.</p>
<p>Libabigail then has capabilities to generate textual representations of ABI Corpora, compare them, analyze their changes and report about them.</p> <h3>Invocation</h3>
<p>More generally, <b>kmidiff</b> is invoked under the form:</p> 
<pre>kmidiff [options] &lt;first-modules-dir&gt; &lt;second-modules-dir&gt;
</pre>
<h3>Environment</h3>
<p>By default, <b>kmidiff</b> compares all the interfaces (exported functions and variables) between the Kernel and its modules. In practice, though, some users might want to compare a subset of the those interfaces.</p>
<p>By default, <b>kmidiff</b> uses debug information in the DWARF &lt;http://www.dwarfstd.org&gt; debug info format, if present, otherwise it compares interfaces using CTF &lt;https://raw.githubusercontent.com/wiki/oracle/binutils-gdb/files/ctf-spec.pdf&gt; or BTF &lt;https://docs.kernel.org/bpf/btf.html&gt; debug info formats, if present. Finally, if no debug info in these formats is found, it only considers ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols and report about their addition or removal.</p>
<p>Users can then define a “white list” of the interfaces to compare. Such a white list is a just a file in the “INI” format that looks like:</p> 
<pre>[kernel_version_x86_64_whitelist]
  function1_name
  function2_name
  global_variable1_name
  ....
</pre>
<p>Note that the name of the section (the name that is between the two brackets) of that INI file just has to end with the string “whitelist”. So you can define the name you want, for instance <b>[kernel_46_x86_64_whitelist]</b>.</p>
<p>Then each line of that whitelist file is the name of an exported function or variable. Only those interfaces along with the types reachable from their signatures are going to be compared by <b>kmidiff</b> recursively.</p>
<p>Note that by default kmidiff analyzes the types reachable from the interfaces associated with ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the Linux Kernel &lt;https://kernel.org&gt; as being the union of the <b>vmlinux</b> binary and all its compiled modules. It then compares those interfaces (along with their types).</p> <h3>Options</h3> <ul> <li><b>--help | -h</b> <p>Display a short help about the command and exit.</p> </li> <li><b>--version | -v</b> <p>Display the version of the program and exit.</p> </li> <li><b>--verbose</b> <p>Display some verbose messages while executing.</p> </li> <li><b>--debug-info-dir1 | --d1</b> &lt;<i>di-path1</i>&gt; <p>For cases where the debug information for the binaries of the first Linux kernel is split out into separate files, tells <b>kmidiff</b> where to find those separate debug information files.</p> <p>Note that <i>di-path</i> must point to the root directory under which the debug information is arranged in a tree-like manner. Under Red Hat based systems, that directory is usually <b>&lt;root&gt;/usr/lib/debug</b>.</p> </li> <li><b>--debug-info-dir2 | --d2</b> &lt;<i>di-path2</i>&gt; <p>Like <b>--debug-info-dir1</b>, this options tells <b>kmidiff</b> where to find the split debug information for the binaries of the second Linux kernel.</p> </li> <li><b>--vmlinux1 | --l1</b> &lt;<i>path-to-first-vmlinux</i>&gt; <p>Sets the path to the first <b>vmlinux</b> binary to consider. This has to be the uncompressed vmlinux binary compiled with debug info.</p> </li> <li><b>--vmlinux2 | --l2</b> &lt;<i>path-to-first-vmlinux</i>&gt; <p>Sets the path to the second <b>vmlinux</b> binary to consider. This has to be the uncompressed vmlinux binary compiled with debug info.</p> </li> <li><b>--kmi-whitelist | -w</b> &lt;<i>path-to-interface-whitelist</i>&gt; <p>Set the path to the white list of interfaces to compare while comparing the Kernel Module Interface of the first kernel against the one of the second kernel.</p> <p>If this option is not provided, <i>all</i> the exported interfaces of the two kernels are compared. That takes a lot of times and is not necessarily meaningful because many interface are probably meant to see their reachable types change.</p> <p>So please, make sure you always use this option unless you really know what you are doing.</p> </li> <li><b>--suppressions | --suppr</b> &lt;<i>path-to-suppressions</i>&gt; <p>Use a suppression specification file located at <i>path-to-suppressions</i>. Note that this option can appear multiple times on the command line. In that case, all of the provided suppression specification files are taken into account.</p> <p>Please note that, by default, if this option is not provided, then the default suppression specification files are loaded .</p> </li> <li><b>--no-change-categorization | -x</b> <p>This option disables the categorization of changes into harmless and harmful changes. Note that this categorization is a pre-requisite for the filtering of changes so this option disables that filtering. The goal of this option is to speed-up the execution of the program for cases where the graph of changes is huge and where the user is just interested in looking at, for instance, leaf node changes without caring about their possible impact on interfaces.</p> </li> <li><b>--ctf</b> <p>Extract ABI information from CTF &lt;https://raw.githubusercontent.com/wiki/oracle/binutils-gdb/files/ctf-spec.pdf&gt; debug information, if present, in the Kernel and Modules.</p> </li> <li><b>--btf</b> <p>Extract ABI information from BTF &lt;https://docs.kernel.org/bpf/btf.html&gt; debug information, if present, in the Kernel and Modules.</p> </li> <li><b>--impacted-interfaces | -i</b> <p>Tell what interfaces got impacted by each individual ABI change.</p> </li> <li><b>--full-impact | -f</b> <p>Emit a change report that shows the full impact of each change on exported interfaces. This is the default kind of report emitted by tools like <b>abidiff</b> or <b>abipkgdiff</b>.</p> </li> <li><b>--exported-interfaces-only</b> <p>When using this option, this tool analyzes the descriptions of the types reachable by the interfaces (functions and variables) associated with ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the Linux Kernel &lt;https://kernel.org&gt;.</p> <p>Otherwise, the tool also has the ability to analyze the descriptions of the types reachable by the interfaces associated with ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are visible outside their translation unit. This later possibility is however much more resource intensive and results in much slower operations.</p> <p>That is why this option is enabled by default.</p> </li> <li><b>--allow-non-exported-interfaces</b> <p>When using this option, this tool analyzes the descriptions of the types reachable by the interfaces (functions and variables) that are visible outside of their translation unit. Once that analysis is done, an ABI Corpus is constructed by only considering the subset of types reachable from interfaces associated to ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the binary. It’s that final ABI corpus which is compared against another one.</p> <p>The problem with that approach however is that analyzing all the interfaces that are visible from outside their translation unit can amount to a lot of data, leading to very slow operations.</p> <p>Note that this option is turned off by default.</p> </li> <li><b>--show-bytes</b> <p>Show sizes and offsets in bytes, not bits. This option is activated by default.</p> </li> <li><b>--show-bits</b> <p>Show sizes and offsets in bits, not bytes. By default, sizes and offsets are shown in bytes.</p> </li> <li><b>--show-hex</b> <p>Show sizes and offsets in hexadecimal base. This option is activated by default.</p> </li> <li><b>--show-dec</b> <p>Show sizes and offsets in decimal base.</p> </li>
</ul>
<h3>abidw</h3>
<p>abidw reads a shared library in ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; format and emits an XML representation of its ABI to standard output. The emitted representation format, named <b>ABIXML</b>, includes all the globally defined functions and variables, along with a complete representation of their types. It also includes a representation of the globally defined ELF symbols of the file.</p>
<p>When given the <b>--linux-tree</b> option, this program can also handle a Linux kernel &lt;https://kernel.org/&gt; tree. That is, a directory tree that contains both the vmlinux binary and Linux Kernel &lt;https://kernel.org/&gt; modules. It analyses those Linux Kernel &lt;https://kernel.org/&gt; binaries and emits an XML representation of the interface between the kernel and its module, to standard output. In this case, we don’t call it an ABI, but a KMI (Kernel Module Interface). The emitted KMI includes all the globally defined functions and variables, along with a complete representation of their types.</p>
<p>To generate either ABI or KMI representation, by default <b>abidw</b> uses debug information in the DWARF &lt;http://www.dwarfstd.org&gt; format, if present, otherwise it looks for debug information in CTF &lt;https://raw.githubusercontent.com/wiki/oracle/binutils-gdb/files/ctf-spec.pdf&gt; or BTF &lt;https://docs.kernel.org/bpf/btf.html&gt; formats, if present. Finally, if no debug info in these formats is found, it only considers ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols and report about their addition or removal.</p>
<p>This tool uses the libabigail library to analyze the binary as well as its associated debug information. Here is its general mode of operation.</p>
<p>When instructed to do so, a binary and its associated debug information is read and analyzed. To that effect, libabigail analyzes by default the descriptions of the types reachable by the interfaces (functions and variables) that are visible outside of their translation unit. Once that analysis is done, an Application Binary Interface Corpus is constructed by only considering the subset of types reachable from interfaces associated to ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the binary. It’s that final ABI corpus which libabigail considers as representing the ABI of the analyzed binary.</p>
<p>Libabigail then has capabilities to generate textual representations of ABI Corpora, compare them, analyze their changes and report about them.</p> <h3>Invocation</h3> 
<pre>abidw [options] [&lt;path-to-elf-file&gt;]
</pre>
<h3>Options</h3> <dl> 
<dt>•</dt> 
<dd><b>--abidiff</b></dd>
</dl>

<p>Load the ABI of the ELF binary given in argument, save it in libabigail’s XML format in a temporary file; read the ABI from the temporary XML file and compare the ABI that has been read back against the ABI of the ELF binary given in argument. The ABIs should compare equal. If they don’t, the program emits a diagnostic and exits with a non-zero code.</p><p>This is a debugging and sanity check option.</p>

<ul> <li><b>--abixml-version</b> <p>Display the version of the ABIXML format emitted by this program and exit.</p> </li> <li><b>--add-binaries</b> &lt;<i>bin1,bin2,…</i>&gt; <p>For each of the comma-separated binaries given in argument to this option, if the binary is found in the directory specified by the <i>–added-binaries-dir</i> option, then load the ABI corpus of the binary and add it to a set of ABI corpora (called a ABI Corpus Group) made of the binary denoted by the Argument of <b>abidw</b>. That corpus group is then serialized out.</p> </li> <li><b>--added-binaries-dir | --abd</b> &lt;<i>dir-path</i>&gt; <p>This option is to be used in conjunction with the <b>--add-binaries</b>, the <b>--follow-dependencies</b> or the <b>--list-dependencies</b> option. Binaries listed as arguments of the <b>--add-binaries</b> option or being dependencies of the input binary in the case of the <b>--follow-dependencies</b> option and found in the directory &lt;<i>dir-path</i>&gt; are going to be loaded as ABI corpus and added to the set of ABI corpora (called an ABI corpus group) built and serialized.</p> </li> <li><b>--allow-non-exported-interfaces</b> <p>When looking at the debug information accompanying a binary, this tool analyzes the descriptions of the types reachable by the interfaces (functions and variables) that are visible outside of their translation unit. Once that analysis is done, an ABI corpus is constructed by only considering the subset of types reachable from interfaces associated to ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the binary. It’s that final ABI corpus which textual representation is saved as <b>ABIXML</b>.</p> <p>The problem with that approach however is that analyzing all the interfaces that are visible from outside their translation unit can amount to a lot of data, especially when those binaries are applications, as opposed to shared libraries. One example of such applications is the Linux Kernel &lt;https://kernel.org/&gt;. Analyzing massive ABI corpora like these can be extremely slow.</p> <p>In the presence of an “average sized” binary however one can afford having libabigail analyze all interfaces that are visible outside of their translation unit, using this option.</p> <p>Note that this option is turned on by default, unless we are in the presence of the Linux Kernel &lt;https://kernel.org/&gt;.</p> </li> <li><b>--annotate</b></li>
</ul>

<p>Annotate the ABIXML output with comments above most elements. The comments are made of the pretty-printed form types, declaration or even ELF symbols. The purpose is to make the ABIXML output more human-readable for debugging or documenting purposes.</p>
<ul> <li><b>--btf</b> <p>Extract ABI information from BTF &lt;https://docs.kernel.org/bpf/btf.html&gt; debug information, if present in the given object.</p> </li> <li><b>--check-alternate-debug-info</b> &lt;<i>elf-path</i>&gt; <p>If the debug info for the file <i>elf-path</i> contains a reference to an alternate debug info &lt;alt-di-label&gt; file, <b>abidw</b> checks that it can find that alternate debug info file. In that case, it emits a meaningful success message mentioning the full path to the alternate debug info file found. Otherwise, it emits an error code.</p> </li> <li><b>--check-alternate-debug-info-base-name</b> &lt;<i>elf-path</i>&gt; <p>Like <b>--check-alternate-debug-info</b>, but in the success message, only mention the base name of the debug info file; not its full path.</p> </li> <li><b>--debug-abidiff</b></li>
</ul>

<p>Same as <b>--abidiff</b> but in debug mode. In this mode, error messages are emitted for types which fail type canonicalization.</p><p>This is an optional debugging and sanity check option. To enable it the libabigail package needs to be configured with the –enable-debug-self-comparison option.</p>

<ul> <li><b>--ctf</b> <p>Extract ABI information from CTF &lt;https://raw.githubusercontent.com/wiki/oracle/binutils-gdb/files/ctf-spec.pdf&gt; debug information, if present in the given object.</p> </li> <li><b>--debug-info-dir | -d</b> &lt;<i>dir-path</i>&gt; <p>In cases where the debug info for <i>path-to-elf-file</i> is in a separate file that is located in a non-standard place, this tells <b>abidw</b> where to look for that debug info file.</p> <p>Note that <i>dir-path</i> must point to the root directory under which the debug information is arranged in a tree-like manner. Under Red Hat based systems, that directory is usually <b>&lt;root&gt;/usr/lib/debug</b>.</p> <p>This option can be provided several times with different root directories. In that case, <b>abidw</b> will potentially look into all those root directories to find the split debug info for the elf file.</p> <p>Note that this option is not mandatory for split debug information installed by your system’s package manager because then <b>abidw</b> knows where to find it.</p> </li> <li><b>--debug-type-canonicalization | --debug-tc</b></li>
</ul>

<p>Debug the type canonicalization process. This is done by using structural and canonical equality when canonicalizing every single type. Structural and canonical equality should yield the same result. If they don’t yield the same result for a given type, then it means that the canonicalization of that type went wrong. In that case, an error message is emitted and the execution of the program is aborted.</p><p>This option is available only if the package was configured with the –enable-debug-type-canonicalization option.</p>

<ul> <li><b>--drop-private-types</b> <p>This option is implicitly set by option –headers-dir and –header-file options.</p> <p>With this option, types that are <i>NOT</i> defined in the headers are entirely dropped from the internal representation build by Libabigail to represent the ABI and will not end up in the abi XML file.</p> <p>This option is provided or compatibility reasons only and should not be explicitly used anymore.</p> </li> <li><b>--drop-undefined-syms</b> <p>With this option functions or variables for which the (exported) ELF symbol is undefined are dropped from the internal representation build by Libabigail to represent the ABI and will not end up in the abi XML file.</p> </li> <li><b>--exported-interfaces-only</b> <p>By default, when looking at the debug information accompanying a binary, this tool analyzes the descriptions of the types reachable by the interfaces (functions and variables) that are visible outside of their translation unit. Once that analysis is done, an ABI corpus is constructed by only considering the subset of types reachable from interfaces associated to ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols that are defined and exported by the binary. It’s that final ABI corpus which textual representation is saved as <b>ABIXML</b>.</p> <p>The problem with that approach however is that analyzing all the interfaces that are visible from outside their translation unit can amount to a lot of data, especially when those binaries are applications, as opposed to shared libraries. One example of such applications is the Linux Kernel &lt;https://kernel.org/&gt;. Analyzing massive ABI corpora like these can be extremely slow.</p> <p>To mitigate that performance issue, this option allows libabigail to only analyze types that are reachable from interfaces associated with defined and exported ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; symbols.</p> <p>Note that this option is turned on by default when analyzing the Linux Kernel &lt;https://kernel.org/&gt;. Otherwise, it’s turned off by default.</p> </li> <li><b>--fail-no-debug-info</b> <p>If the program could not find the debug info for the input binary, then it exits with a non-zero error code. Without this option, the program emits the ABI information about ELF symbols, in the absence of the debug info. In that case, type information is omitted.</p> </li> <li><b>--follow-dependencies</b> <p>For each dependency of the input binary of <b>abidw</b>, if it is found in the directory specified by the <b>--added-binaries-dir</b> option, then construct an ABI corpus out of the dependency and add it to a set of ABI corpora (called an ABI Corpus Group) along with the ABI corpus of the input binary of the program. The ABI Corpus Group is then serialized out.</p> </li> <li><b>--force-early-suppression</b> <p>This option must be used alongside option –suppression.</p> <p>It forces suppression specifications to be applied in early suppression mode. Artifacts of the internal representation that are matched by suppression specifications are thus suppressed from memory.</p> <p>If this option is not used then only suppression specifications with the drop property set to ‘yes’ are effective. All other suppression specification directives will appear to be ignored.</p> </li> <li><b>--headers-dir | --hd</b> &lt;headers-directory-path-1&gt; <p>Specifies where to find the public headers of the binary that the tool has to consider. The tool will thus filter out types that are not defined in public headers. This option implicitly sets option –drop-private-types.</p> <p>Note that several public header directories can be specified for the binary to consider. In that case the <b>--header-dir</b> option should be present several times on the command line, like in the following example:</p> </li>
</ul> 
<pre>$ abidw --header-dir /some/path       \
        --header-dir /some/other/path \
        binary &gt; binary.abi
</pre>
<ul> <li><b>--header-file | --hf</b> &lt;header-file-path&gt; <p>Specifies where to find one of the public headers of the abi file that the tool has to consider. The tool will thus filter out types that are not defined in public headers.</p> <p>This option implicitly sets option –drop-private-types.</p> </li> <li><b>--help | -h</b> <p>Display a short help about the command and exit.</p> </li> <li><b>--kmi-whitelist | --kmi-stablelist |-w</b> &lt;<i>path-to-stablelist</i>&gt; <p>When analyzing a Linux Kernel &lt;https://kernel.org/&gt; binary, this option points to the list of names of ELF symbols of functions and variables which ABI must be written out. Any function or variable with a name that is not included in that list will not ignored. That list is called a “ Kernel Module Interface stable list”. This is because for the Kernel, we don’t talk about the ABI; we rather talk about the interface between the Kernel and its module. Hence the term <b>KMI</b> rather than <b>KABI</b>.</p> <p>Any other function or variable which ELF symbol are not present in that stable list will not be considered by the KMI writing process.</p> <p>If this option is not provided – thus if no stable list is provided – then the entire KMI, that is, all publicly defined and exported functions and global variables by the Linux Kernel &lt;https://kernel.org/&gt; binaries is emitted.</p> </li> <li><b>--list-dependencies</b> <p>For each dependency of the input binary of``abidw``, if it’s found in the directory specified by the <b>--added-binaries-dir</b> option, then the name of the dependency is printed out.</p> </li> <li><b>--load-all-types</b> <p>By default, <b>libabigail</b> (and thus <b>abidw</b>) only loads types that are reachable from functions and variables declarations that are publicly defined and exported by the binary. So only those types are present in the output of <b>abidw</b>. This option however makes <b>abidw</b> load <i>all</i> the types defined in the binaries, even those that are not reachable from public declarations.</p> </li> <li><b>--linux-tree | --lt</b> <p>Make <b>abidw</b> to consider the input path as a path to a directory containing the vmlinux binary as several kernel modules binaries. In that case, this program emits the representation of the Kernel Module Interface (KMI) on the standard output.</p> <p>Below is an example of usage of <b>abidw</b> on a Linux Kernel &lt;https://kernel.org/&gt; tree.</p> <p>First, checkout a Linux Kernel &lt;https://kernel.org/&gt; source tree and build it. Then install the kernel modules in a directory somewhere. Copy the vmlinux binary into that directory too. And then serialize the KMI of that kernel to disk, using <b>abidw</b>:</p> </li>
</ul> 
<pre>$ git clone git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git
$ cd linux &amp;&amp; git checkout v4.5
$ make allyesconfig all
$ mkdir build-output
$ make INSTALL_MOD_PATH=./build-output modules_install
$ cp vmlinux build-output/modules/4.5.0
$ abidw --linux-tree build-output/modules/4.5.0 &gt; build-output/linux-4.5.0.kmi
</pre>
<ul> <li><b>--no-assume-odr-for-cplusplus</b> <p>When analysing a binary originating from C++ code using DWARF &lt;http://www.dwarfstd.org&gt; debug information, libabigail assumes the One Definition Rule &lt;https://en.wikipedia.org/wiki/One_Definition_Rule&gt; to speed-up the analysis. In that case, when several types have the same name in the binary, they are assumed to all be equal.</p> <p>This option disables that assumption and instructs libabigail to actually actually compare the types to determine if they are equal.</p> </li> <li><b>--no-corpus-path</b> <p>Do not emit the path attribute for the ABI corpus.</p> </li> <li><b>--no-elf-needed</b> <p>Do not include the list of DT_NEEDED dependency names in the corpus.</p> </li> <li><b>--no-leverage-dwarf-factorization</b> <p>When analysing a binary which DWARF &lt;http://www.dwarfstd.org&gt; debug information was processed with the DWZ &lt;https://sourceware.org/dwz&gt; tool, the type information is supposed to be already factorized. That context is used by libabigail to perform some speed optimizations.</p> <p>This option disables those optimizations.</p> </li> <li><b>--no-load-undefined-interfaces</b> <p>By default, <b>libabigail</b> (and thus <b>abidw</b>) loads information about undefined function and variable symbols as well as functions and variables that are associated with those undefined symbols. Those are called undefined interfaces. This option however makes makes <b>abidw</b> avoid loading information about undefined interfaces. The resulting XML file thus doesn’t contain information about those undefined interfaces.</p> </li> <li><b>--no-linux-kernel-mode</b> <p>Without this option, if abipkgiff detects that the binaries it is looking at are Linux Kernel binaries (either vmlinux or modules) then it only considers functions and variables which ELF symbols are listed in the __ksymtab and __ksymtab_gpl sections.</p> <p>With this option, abipkgdiff considers the binary as a non-special ELF binary. It thus considers functions and variables which are defined and exported in the ELF sense.</p> </li> <li><b>--noout</b> <p>This option instructs <b>abidw</b> to not emit the XML representation of the ABI. So it only reads the ELF and debug information, builds the internal representation of the ABI and exits. This option is usually useful for debugging purposes.</p> </li> <li><b>--no-parameter-names</b> <p>In the emitted ABI representation, do not show names of function parameters, just the types.</p> </li> <li><b>--no-show-locs</b></li>
</ul>

<p>In the emitted ABI representation, do not show file, line or column where ABI artifacts are defined.</p>
<ul> <li><b>--no-write-default-sizes</b> <p>In the XML ABI representation, do not write the size-in-bits for pointer type definitions, reference type definitions, function declarations and function types when they are equal to the default address size of the translation unit. Note that libabigail before 1.8 will not set the default size and will interpret types without a size-in-bits attribute as zero sized.</p> </li> <li><b>--out-file | -o</b> &lt;<i>file-path</i>&gt; <p>This option instructs <b>abidw</b> to emit the XML representation of <i>path-to-elf-file</i> into the file <i>file-path</i>, rather than emitting it to its standard output.</p> </li> <li><b>--stats</b> <p>Emit statistics about various internal things.</p> </li> <li><b>--suppressions | suppr</b> &lt;<i>path-to-suppression-specifications-file</i>&gt; <p>Use a suppression specification file located at <i>path-to-suppression-specifications-file</i>. Note that this option can appear multiple times on the command line. In that case, all of the provided suppression specification files are taken into account. ABI artifacts matched by the suppression specifications are suppressed from the output of this tool.</p> <p>Only suppression specifications that have the drop property set to ‘yes’ are going to be effective. All other suppression specification directives will appear as being ignored, unless the command line option –force-early-suppression is provided.</p> </li> <li><b>--type-id-style</b> &lt;<b>sequence``|``hash</b>&gt; <p>This option controls how types are idenfied in the generated XML files. The default <b>sequence</b> style just numbers (with <b>type-id-</b> as prefix) the types in the order they are encountered. The <b>hash</b> style uses a (stable, portable) hash of libabigail’s internal type names and is intended to make the XML files easier to diff.</p> </li> <li><b>--verbose</b> <p>Emit verbose logs about the progress of miscellaneous internal things.</p> </li> <li><b>--version | -v</b> <p>Display the version of the program and exit.</p> </li>
</ul>
<h3>Usage examples</h3> <dl> 
<dt>1.</dt> 
<dd>Emitting an <b>ABIXML</b> representation of a binary:</dd>
</dl> 
<pre>$ abidw binary &gt; binary.abi
</pre>
<dl> 
<dt>2.</dt> 
<dd>Emitting an <b>ABIXML</b> representation of a set of binaries specified on the command line:</dd>
</dl> 
<pre>$ abidw --added-binaries=bin1,bin2,bin3  \
        --added-binaries-dir /some/where \
        binary &gt; binaries.abi
</pre>
<p>Note that the binaries bin1, bin2 and bin3 are to be found in the directory <b>/some/where</b>. A representation of the ABI of the set of binaries <b>binary, bin1, bin2</b> and <b>bin3</b> called an <b>ABI corpus group</b> is serialized in the file binaries.abi.</p>
<dl> 
<dt>3.</dt> 
<dd>Emitting an <b>ABIXML</b> representation of a binary and its dependencies:</dd>
</dl> 
<pre>$ abidw --follow-dependencies              \
        --added-binaries-dir /some/where   \
        binary &gt; binary.abi
</pre>
<p>Note that only the dependencies that are found in the directory <b>/some/where</b> are analysed. Their ABIs, along with the ABI the binary named <b>binary</b> are represented as an ABI corpus group and serialized in the file <b>binary.abi</b>, in the ABIXML format.</p>
<h3>Notes</h3> <h3>Alternate debug info files</h3>
<p>As of the version 4 of the DWARF specification, Alternate debug information &lt;http://www.dwarfstd.org/ShowIssue.php?issue=120604.1&gt; is a GNU &lt;http://www.gnu.org&gt; extension to the DWARF specification. It has however been proposed for inclusion into the upcoming version 5 of the DWARF standard. You can read more about the GNU extensions to the DWARF standard here &lt;https://fedorahosted.org/elfutils/wiki/DwarfExtensions&gt;.</p> <h3>abidb</h3>
<p><b>abidb</b> manages a git repository of abixml files describing shared libraries, and checks binaries against them. <b>elfutils</b> and <b>libabigail</b> programs are used to query and process the binaries. <b>abidb</b> works well with <b>debuginfod</b> to fetch needed DWARF content automatically.</p> <h3>Invocation</h3> 
<pre>abidb [OPTIONS] [--submit PATH1 PATH2 ...] [--check PATH1 PATH2 ...]
</pre>
<h3>Common Options</h3> <ul> <li><b>--abicompat PATH</b> <p>Specify the path to the <b>abicompat</b> program to use. By default, in the absence of this option, the <b>abicompat</b> program found in directories listed in the $PATH environment is used.</p> </li> <li><b>--abidw PATH</b> <p>Specify the path to the <b>abidw</b> program to use. By default, in the absence of this option, the <b>abidw</b> program found in directories listed in the $PATH environment is used.</p> </li> <li><b>--distrobranch BRANCH</b> <p>Specify the git branch for the abixml files in the git repo. The default is a string like DISTRO/VERSION/ARCHITECTURE, computed from the running environment.</p> </li> <li><b>--git REPO</b> <p>Specify the preexisting git working tree for abidb to submit to or check against. The default is the current working directory. It may be used concurrently by multiple “check” operations, but only one “submit” operation.</p> </li> <li><b>--help | -h</b> <p>Display a short help about the command and exit.</p> </li> <li><b>--loglevel LOGLEVEL</b> <p>Specify the diagnostic level for messages to stderr. One of <b>debug</b>, <b>info</b>, <b>warning</b>, <b>error</b>, or <b>critical</b>; case-insensitive. The default is <b>info</b>.</p> </li> <li><b>--timeout SECONDS</b> <p>Specify a maximum limit to the execution time (in seconds) allowed for the <b>abidw</b> and <b>abicompat</b> programs that are executed. By default, no limit is set for the execution time of these programs.</p> </li>
</ul>
<h3>Submit Options</h3> <ul> <li><b>--allow-no-debug-info</b> <p>By default, the program fails to submit a binary if its associated debug info could not be found. With this option however if no debug info was found, then the ABI information submitted for the binary only comes from ELF symbols; the type information is omitted.</p> </li> <li><b>--archive | -Z .EXT[=CMD]</b> <p>Designate PATH names with a <b>.EXT</b> suffix to be treated as archives. If <b>CMD</b> is present, pipe the PATH through the given shell command, otherwise pass as if through <b>cat</b>. The resulting stream is then opened by <b>libarchive</b>, to enumerate the contents of a wide variety of possible archive file format. Process each file in the archive individually into abixml.</p> <p>For example, <b>-Z .zip</b> will process each file in a zip file, and <b>-Z .deb='dpkg-deb --fsys-tarfile'</b> will process each payload file in a Debian archive.</p> </li> <li><b>--filter REGEX</b> <p>Limit files selected for abixml extraction to those that match the given regular expression. The default is <b>/lib.*\.so</b>, as a heuristic to identify shared libraries.</p> </li> <li><b>--submit PATH1 PATH2 ...</b> <p>Using <b>abidw</b>, extract abixml for each of the listed files, generally shared libraries, subject to the filename filter and the archive decoding options. Save the output of each <b>abidw</b> run into the selected distrobranch of the selected git repo. If <b>--submit</b> and <b>--check</b> are both given, do submit operations first.</p> </li> <li><b>--sysroot PREFIX</b> Specify the a prefix path that is to be removed from submitted file names.</li>
</ul>
<h3>Check Options</h3> <ul> <li><b>--check PATH1 PATH2 ...</b> <p>Using <b>abidiff</b>, compare each of the listed file, generally executables, against abixml documents for selected versions for all shared libraries needed by the executable. These are listed by enumerating the dynamic segment tags <b>DT_NEEDED</b> of the executable.</p> </li> <li><b>--ld-library-path DIR1:DIR2:DIR3...</b> <p>Select the search paths for abixml documents used to locate any particular <b>SONAME</b> . The first given directory wins. However, all versions of the same <b>SONAME</b> in that directory are selected for comparison. The default is unspecified, which means to search for all matching <b>SONAME</b> entries in the distrobranch, regardless of specific directory.</p> </li>
</ul>
<h3>Exit Code</h3>
<p>In case of successful submission and/or checking of all paths, the exit code is 0.</p>
<p>In case of error, the exit code of <b>abidb</b> is nonzero, and a brief listing of the binaries unable to be submitted and/or checked is printed.</p> <h3>Git Repository Schema</h3>
<p><b>abidb</b> stores abixml documents in a git repo with the following naming schema within the distrobranch:</p> <dl> 
<dt>1.</dt> 
<dd>The directory path leading to the shared library file</dd> 
<dt>2.</dt> 
<dd>The SONAME of the shared library file, as a subdirectory name</dd> 
<dt>3.</dt> 
<dd>A file named BUILDID.xml, where <b>BUILDID</b> is the hexadecimal ELF build-id note of the shared library.</dd>
</dl><p>For example:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">shared library file name</td> <td>abixml path in git</td> </tr> <tr> <td style="border-right-style: solid;">/usr/lib64/libc.so.6.2.32 /usr/lib64/libc.so.6.2.33 /lib/ld-linux.so.2</td> <td>/usr/lib64/libc.so.6/788cdd41a15985bf8e0a48d213a46e07d58822df.xml /usr/lib64/libc.so.6/e2ca832f1c2112aea9d7b9bc639e97e873a6b516.xml /lib/ld-linux.so.2/b65f3c15b129f33f44f504da1719926aec03c07d.xml</td> </tr>
</table>
<p>The intent of including the buildid in the name is so that as a distro is updated with multiple versions of a given shared library, they can be represented nearby but non-conflicting. The <b>SONAME</b> is used in the second-last name component, inspired the behavior of <b>ld.so</b> and <b>ldconfig</b>, which rely on symbolic links to map references from the <b>SONAME</b> to an actual file.</p> <h3>See Also</h3> <ul> <li>ELF: &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt;</li> <li>DWARF: &lt;https://www.dwarfstd.org&gt;</li> <li>Debuginfod: &lt;https://sourceware.org/elfutils/Debuginfod.html&gt;</li> <li>Git: &lt;https://git-scm.com/&gt;</li> <li>Libarchive: &lt;https://www.libarchive.org/&gt;</li>
</ul>
<h3>abicompat</h3>
<p>abicompat checks that an application that links against a given shared library is still ABI compatible with a subsequent version of that library. If the new version of the library introduces an ABI incompatibility, then abicompat hints the user at what exactly that incompatibility is.</p> <h3>Invocation</h3> 
<pre>abicompat [options] [&lt;application&gt; &lt;shared-library-first-version&gt; &lt;shared-library-second-version&gt;]
</pre>
<h3>Options</h3> <ul> <li><b>--help</b> <p>Display a short help about the command and exit.</p> </li> <li><i>–version | -v</i> <p>Display the version of the program and exit.</p> </li> <li><b>--list-undefined-symbols | -u</b> <p>Display the list of undefined symbols of the application and exit.</p> </li> <li><b>--show-base-names | -b</b> <p>In the resulting report emitted by the tool, this option makes the application and libraries be referred to by their base names only; not by a full absolute name. This can be useful for use in scripts that wants to compare names of the application and libraries independently of what their directory names are.</p> </li> <li><b>--app-debug-info-dir | --appd</b> &lt;path-to-app-debug-info-directory&gt; <p>Set the path to the directory under which the debug information of the application is supposed to be laid out. This is useful for application binaries for which the debug info is in a separate set of files.</p> </li> <li><b>--lib-debug-info-dir1 | --libd1</b> &lt;path-to-lib1-debug-info&gt; <p>Set the path to the directory under which the debug information of the first version of the shared library is supposed to be laid out. This is useful for shared library binaries for which the debug info is in a separate set of files.</p> </li> <li><b>--lib-debug-info-dir2 | --libd2</b> &lt;path-to-lib1-debug-info&gt; <p>Set the path to the directory under which the debug information of the second version of the shared library is supposed to be laid out. This is useful for shared library binaries for which the debug info is in a separate set of files.</p> </li> <li><b>--suppressions | --suppr</b> &lt;<i>path-to-suppressions</i>&gt; <p>Use a suppression specification file located at <i>path-to-suppressions</i>. Note that this option can appear multiple times on the command line; all the suppression specification files are then taken into account.</p> </li> <li><b>--no-show-locs</b></li>
</ul>

<p>Do not show information about where in the <i>second shared library</i> the respective type was changed.</p>
<ul> <li><b>--btf</b> <p>When comparing binaries, extract ABI information from BTF debug information, if present.</p> </li> <li><b>--ctf</b> <p>When comparing binaries, extract ABI information from CTF debug information, if present.</p> </li> <li><b>--fail-no-debug-info</b> <p>If no debug info was found, then this option makes the program to fail. Otherwise, without this option, the program will attempt to compare properties of the binaries that are not related to debug info, like pure ELF properties.</p> </li> <li><b>--ignore-soname</b> <p>Ignore differences in the SONAME when doing a comparison</p> </li> <li><b>--weak-mode</b> <p>This triggers the weak mode of <b>abicompat</b>. In this mode, only one version of the library is required. That is, abicompat is invoked like this:</p> </li>
</ul> 
<pre>abicompat --weak-mode &lt;the-application&gt; &lt;the-library&gt;
</pre>
<p>Note that the <b>--weak-mode</b> option can even be omitted if only one version of the library is given, along with the application; in that case, <b>abicompat</b> automatically switches to operate in weak mode:</p> 
<pre>abicompat &lt;the-application&gt; &lt;the-library&gt;
</pre>
<p>In this weak mode, the types of functions and variables exported by the library and consumed by the application (as in, the symbols of the these functions and variables are undefined in the application and are defined and exported by the library) are compared to the version of these types as expected by the application. And if these two versions of types are different, <b>abicompat</b> tells the user what the differences are.</p>
<p>In other words, in this mode, <b>abicompat</b> checks that the types of the functions and variables exported by the library mean the same thing as what the application expects, as far as the ABI is concerned.</p>
<p>Note that in this mode, <i>abicompat</i> doesn’t detect exported functions or variables (symbols) that are expected by the application but that are removed from the library. That is why it is called <b>weak</b> mode.</p>
<h3>Return values</h3>
<p>The exit code of the <b>abicompat</b> command is either 0 if the ABI of the binaries being compared are equal, or non-zero if they differ or if the tool encountered an error.</p>
<p>In the later case, the exit code is a 8-bits-wide bit field in which each bit has a specific meaning.</p>
<p>The first bit, of value 1, named <b>ABIDIFF_ERROR</b> means there was an error.</p>
<p>The second bit, of value 2, named <b>ABIDIFF_USAGE_ERROR</b> means there was an error in the way the user invoked the tool. It might be set, for instance, if the user invoked the tool with an unknown command line switch, with a wrong number or argument, etc. If this bit is set, then the <b>ABIDIFF_ERROR</b> bit must be set as well.</p>
<p>The third bit, of value 4, named <b>ABIDIFF_ABI_CHANGE</b> means the ABI of the binaries being compared are different.</p>
<p>The fourth bit, of value 8, named <b>ABIDIFF_ABI_INCOMPATIBLE_CHANGE</b> means the ABI of the binaries compared are different in an incompatible way. If this bit is set, then the <b>ABIDIFF_ABI_CHANGE</b> bit must be set as well. If the <b>ABIDIFF_ABI_CHANGE</b> is set and the <b>ABIDIFF_INCOMPATIBLE_CHANGE</b> is <i>NOT</i> set, then it means that the ABIs being compared might or might not be compatible. In that case, a human being needs to review the ABI changes to decide if they are compatible or not.</p>
<p>The remaining bits are not used for the moment.</p> <h3>Usage examples</h3> <dl> 
<dt>•</dt> 
<dd>Detecting a possible ABI incompatibility in a new shared library version:</dd>
</dl> 
<pre>$ cat -n test0.h
     1  struct foo
     2  {
     3    int m0;
     4
     5    foo()
     6      : m0()
     7    {}
     8  };
     9
    10  foo*
    11  first_func();
    12
    13  void
    14  second_func(foo&amp;);
    15
    16  void
    17  third_func();
$
$ cat -n test-app.cc
     1  // Compile with:
     2  //  g++ -g -Wall -o test-app -L. -ltest-0 test-app.cc
     3
     4  #include &quot;test0.h&quot;
     5
     6  int
     7  main()
     8  {
     9    foo* f = first_func();
    10    second_func(*f);
    11    return 0;
    12  }
$
$ cat -n test0.cc
     1  // Compile this with:
     2  //  g++ -g -Wall -shared -o libtest-0.so test0.cc
     3
     4  #include &quot;test0.h&quot;
     5
     6  foo*
     7  first_func()
     8  {
     9    foo* f = new foo();
    10    return f;
    11  }
    12
    13  void
    14  second_func(foo&amp;)
    15  {
    16  }
    17
    18  void
    19  third_func()
    20  {
    21  }
$
$ cat -n test1.h
     1  struct foo
     2  {
     3    int  m0;
     4    char m1; /* &lt;-- a new member got added here! */
     5
     6    foo()
     7    : m0(),
     8      m1()
     9    {}
    10  };
    11
    12  foo*
    13  first_func();
    14
    15  void
    16  second_func(foo&amp;);
    17
    18  void
    19  third_func();
$
$ cat -n test1.cc
     1  // Compile this with:
     2  //  g++ -g -Wall -shared -o libtest-1.so test1.cc
     3
     4  #include &quot;test1.h&quot;
     5
     6  foo*
     7  first_func()
     8  {
     9    foo* f = new foo();
    10    return f;
    11  }
    12
    13  void
    14  second_func(foo&amp;)
    15  {
    16  }
    17
    18  /* Let's comment out the definition of third_func()
    19     void
    20     third_func()
    21     {
    22     }
    23  */
$
</pre>

<dl> 
<dt>•</dt> 
<dd>Compile the first and second versions of the libraries: <b>libtest-0.so</b> and <b>libtest-1.so</b>:</dd>
</dl> 
<pre>$ g++ -g -Wall -shared -o libtest-0.so test0.cc
$ g++ -g -Wall -shared -o libtest-1.so test1.cc
</pre>
<dl> 
<dt>•</dt> 
<dd>Compile the application and link it against the first version of the library, creating the <b>test-app</b> binary:</dd>
</dl> 
<pre>$ g++ -g -Wall -o test-app -L. -ltest-0.so test-app.cc
</pre>
<dl> 
<dt>•</dt> 
<dd>Now, use <b>abicompat</b> to see if libtest-1.so is ABI compatible with app, with respect to the ABI of libtest-0.so:</dd>
</dl> 
<pre>$ abicompat test-app libtest-0.so libtest-1.so
ELF file 'test-app' might not be ABI compatible with 'libtest-1.so' due to differences with 'libtest-0.so' below:
Functions changes summary: 0 Removed, 2 Changed, 0 Added functions
Variables changes summary: 0 Removed, 0 Changed, 0 Added variable
2 functions with some indirect sub-type change:
  [C]'function foo* first_func()' has some indirect sub-type changes:
    return type changed:
      in pointed to type 'struct foo':
        size changed from 32 to 64 bits
        1 data member insertion:
          'char foo::m1', at offset 32 (in bits)
  [C]'function void second_func(foo&amp;)' has some indirect sub-type changes:
    parameter 0 of type 'foo&amp;' has sub-type changes:
      referenced type 'struct foo' changed, as reported earlier
$
</pre>
<dl> 
<dt>•</dt> 
<dd>Now use the weak mode of abicompat, that is, providing just the application and the new version of the library:</dd>
</dl> 
<pre>$ abicompat --weak-mode test-app libtest-1.so
functions defined in library
    'libtest-1.so'
have sub-types that are different from what application
    'test-app'
expects:
  function foo* first_func():
    return type changed:
      in pointed to type 'struct foo':
        size changed from 32 to 64 bits
        1 data member insertion:
          'char foo::m1', at offset 32 (in bits)
$
</pre>
<h3>abilint</h3>
<p>abilint parses the native XML representation of an ABI as emitted by abidw. Once it has parsed the XML representation of the ABI, <b>abilint</b> builds and in-memory model from it. It then tries to save it back to an XML form, to standard output. If that read-write operation succeeds chances are the input XML ABI representation is meaningful.</p>
<p>Note that the main intent of this tool to help debugging issues in the underlying Libabigail library.</p>
<p>Note also that <b>abilint</b> can also read an ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; input file, build the in-memory model for its ABI, and serialize that model back into XML to standard output. In that case, the ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; input file must be accompanied with its debug information in the DWARF &lt;http://www.dwarfstd.org&gt; format.</p> <h3>Invocation</h3> 
<pre>abilint [options] [&lt;abi-file1&gt;]
</pre>
<h3>Options</h3> <ul> <li><b>--annotate</b> <p>Annotate the ABIXML output with comments above most elements. The comments are made of the pretty-printed form of types, declaration or even ELF symbols. The purpose is to make the ABIXML output more human-readable for debugging or documenting purposes.</p> </li> <li><b>--ctf</b> <p>Extract ABI information from CTF debug information, if present in the given object.</p> </li> <li><b>--debug-info-dir</b> &lt;<i>path</i>&gt; <p>When reading an ELF &lt;http://en.wikipedia.org/wiki/Executable_and_Linkable_Format&gt; input file which debug information is split out into a separate file, this options tells <b>abilint</b> where to find that separate debug information file.</p> <p>Note that <i>path</i> must point to the root directory under which the debug information is arranged in a tree-like manner. Under Red Hat based systems, that directory is usually <b>&lt;root&gt;/usr/lib/debug</b>.</p> <p>Note also that this option is not mandatory for split debug information installed by your system’s package manager because then <b>abidiff</b> knows where to find it.</p> </li> <li><b>--diff</b> <p>For XML inputs, perform a text diff between the input and the memory model saved back to disk. This can help to spot issues in the handling of the XML format by the underlying Libabigail library.</p> </li> <li><b>--header-file | --hf</b> &lt;header-file-path&gt; <p>Specifies where to find one of the public headers of the abi file that the tool has to consider. The tool will thus filter out types that are not defined in public headers.</p> </li> <li><b>--headers-dir | --hd</b> &lt;headers-directory-path-1&gt; <p>Specifies where to find the public headers of the first shared library that the tool has to consider. The tool will thus filter out types that are not defined in public headers.</p> </li> <li><b>--help</b> <p>Display a short help message and exits.</p> </li> <li><b>--noout</b> <p>Do not display anything on standard output. The return code of the command is the only way to know if the command succeeded.</p> </li> <li><b>--suppressions | suppr</b> &lt;<i>path-to-suppression-specifications-file</i>&gt; <p>Use a suppression specification file located at <i>path-to-suppression-specifications-file</i>. Note that this option can appear multiple times on the command line. In that case, all of the provided suppression specification files are taken into account. ABI artifacts matched by the suppression specifications are suppressed from the output of this tool.</p> </li> <li><b>--stdin | --</b> <p>Read the input content from standard input.</p> </li> <li><b>--tu</b> <p>Expect the input XML to represent a single translation unit.</p> </li> <li><i>–verbose</i> <p>Shows verbose messages about internal stuff. This is used to debug the tool and its underlying library.</p> </li> <li><i>–version | -v</i> <p>Display the version of the program and exit.</p> </li>
</ul>
<h3>fedabipkgdiff</h3>
<p><b>fedabipkgdiff</b> compares the ABI of shared libraries in Fedora &lt;https://getfedora.org&gt; packages. It’s a convenient way to do so without having to manually download packages from the Fedora Build System &lt;http://koji.fedoraproject.org/koji&gt;.</p>
<p><b>fedabipkgdiff</b> knows how to talk with the Fedora Build System &lt;http://koji.fedoraproject.org/koji&gt; to find the right packages versions, their associated debug information and development packages, download them, compare their ABI locally, and report about the possible ABI changes.</p>
<p>Note that by default, this tool reports ABI changes about types that are defined in public header files found in the development packages associated with the packages being compared. It also reports ABI changes about functions and global variables whose symbols are defined and exported in the ELF binaries found in the packages being compared.</p> <h3>Invocation</h3> 
<pre>fedabipkgdiff [option] &lt;NVR&gt; ...
</pre>
<h3>Environment</h3>
<p>fedabipkgdiff loads two default suppression specifications files, merges their content and use it to filter out ABI change reports that might be considered as false positives to users.</p> <ul> <li>Default system-wide suppression specification file <p>It’s located by the optional environment variable LIBABIGAIL_DEFAULT_SYSTEM_SUPPRESSION_FILE. If that environment variable is not set, then fedabipkgdiff tries to load the suppression file $libdir/libabigail/libabigail-default.abignore. If that file is not present, then no default system-wide suppression specification file is loaded.</p> </li> <li>Default user suppression specification file. <p>It’s located by the optional environment LIBABIGAIL_DEFAULT_USER_SUPPRESSION_FILE. If that environment variable is not set, then fedabipkgdiff tries to load the suppression file $HOME/.abignore. If that file is not present, then no default user suppression specification is loaded.</p> </li>
</ul><h3>Options</h3> <ul> <li><b>--abipkgdiff</b> &lt;path/to/abipkgdiff&gt; <p>Specify an alternative abipkgdiff instead of the one installed in system.</p> </li> <li><b>--all-subpackages</b> <p>Instructs the tool to also compare the ABI of the binaries in the sub-packages of the packages specified.</p> </li> <li><b>--clean-cache</b> <p>If you want to clean cache both before and after ABI comparison, <b>--clean-cache</b> is the convenient way for you to save typing of two options at same time.</p> </li> <li><b>--clean-cache-after</b> <p>Clean cache after ABI comparison.</p> </li> <li><b>--clean-cache-before</b> <p>Clean cache before ABI comparison.</p> </li> <li><b>--debug</b> <p>Emit debugging messages about the execution of the program. Details about each method invocation, including input parameters and returned values, are emitted.</p> </li> <li><b>--dry-run</b> <p>Don’t actually perform the ABI comparison. Details about what is going to be done are emitted on standard output.</p> </li> <li><b>--dso-only</b> <p>Compares the ABI of shared libraries only. If this option is not provided, the tool compares the ABI of all ELF binaries found in the packages.</p> </li> <li><b>--from</b> &lt;distro&gt; <p>Specifies the name of the baseline Fedora &lt;https://getfedora.org&gt; distribution in which to find the first build that is used for comparison. The <b>distro</b> value can be any valid value of the RPM macro <b>%{?dist}</b> for Fedora &lt;https://getfedora.org&gt;, for example, <b>fc4</b>, <b>fc23</b>, <b>fc25</b>.</p> </li> <li><b>--help | -h</b> <p>Display a short help about the command and exit.</p> </li> <li><b>--no-default-suppression</b> <p>Do not load the default suppression specification files.</p> </li> <li><b>--no-devel-pkg</b> <p>Do not take associated development packages into account when performing the ABI comparison. This makes the tool report ABI changes about all types that are reachable from functions and global variables which symbols are defined and publicly exported in the binaries being compared, even if those types are not defined in public header files available from the packages being compared.</p> </li> <li><b>--private-dso</b> <p>Compare the ABI of shared libraries that are private to the packages. If this option is not provided, shared libraries that are private to the packages being considered are not compared.</p> </li> <li><b>--server</b> &lt;URL&gt; <p>Specifies the URL of the Koji &lt;https://fedoraproject.org/wiki/Koji&gt; XMLRPC service the tool talks to. The default value of this option is &lt;http://koji.fedoraproject.org/kojihub&gt;.</p> </li> <li><b>--show-identical-binaries</b></li>
</ul>

<p>Show the names of the all binaries compared, including the binaries whose ABI compare equal. By default, when this option is not provided, only binaries with ABI changes are mentionned in the output.</p>
<ul> <li><b>--suppressions</b> &lt;<i>path-to-suppresions</i>&gt; <p>Use a suppression specification file located at <i>path-to-suppressions</i>.</p> </li> <li><b>--to</b> &lt;distro&gt; <p>Specifies the name of the Fedora &lt;https://getfedora.org&gt; distribution in which to find the build that is compared against the baseline specified by option <b>--from</b>. The <b>distro</b> value could be any valid value of the RPM macro <b>%{?dist}</b> for Fedora &lt;https://getfedora.org&gt;, for example, <b>fc4</b>, <b>fc23</b>.</p> </li> <li><b>--topurl</b> &lt;URL&gt; <p>Specifies the URL of the package store the tool downloads RPMs from. The default value of this option is &lt;https://kojipkgs.fedoraproject.org&gt;.</p> </li> <li><b>--traceback</b> <p>Show traceback when an exception raised. This is useful for developers of the tool itself to know more exceptional errors.</p> </li>
</ul>
<p>Note that a build is a specific version and release of an RPM package. It’s specified by its the package name, version and release. These are specified by the Fedora Naming Guidelines &lt;https://fedoraproject.org/wiki/Packaging:NamingGuidelines&gt;</p> <h3>Return value</h3>
<p>The exit code of the <b>abipkgdiff</b> command is either 0 if the ABI of the binaries compared are equivalent, or non-zero if they differ or if the tool encountered an error.</p>
<p>In the later case, the value of the exit code is the same as for the abidiff tool.</p> <h3>Use cases</h3>
<p>Below are some usage examples currently supported by <b>fedabipkgdiff</b>.</p> <dl> 
<dt>1.</dt> 
<dd>Compare the ABI of binaries in a local package against the ABI of the latest stable package in Fedora &lt;https://getfedora.org&gt; 23. <p>Suppose you have built just built the <b>httpd</b> package and you want to compare the ABI of the binaries in this locally built package against the ABI of the binaries in the latest <b>http</b> build from Fedora &lt;https://getfedora.org&gt; 23. The command line invocation would be:</p> </dd>
</dl> 
<pre>$ fedabipkgdiff --from fc23 ./httpd-2.4.18-2.fc24.x86_64.rpm
</pre>
<dl> 
<dt>2.</dt> 
<dd>Compare the ABI of binaries in two local packages. <p>Suppose you have built two versions of package httpd, and you want to see what ABI differences between these two versions of RPM files. The command line invocation would be:</p> </dd>
</dl> 
<pre>$ fedabipkgdiff path/to/httpd-2.4.23-3.fc23.x86_64.rpm another/path/to/httpd-2.4.23-4.fc24.x86_64.rpm
</pre>
<p>All what fedabipkgdiff does happens on local machine without the need of querying or downloading RPMs from Koji.</p>
<dl> 
<dt>3.</dt> 
<dd>Compare the ABI of binaries in the latest build of the <b>httpd</b> package in <b>Fedora 23</b> against the ABI of the binaries in the latest build of the same package in 24. <p>In this case, note that neither of the two packages are available locally. The tool is going to talk with the Fedora Build System &lt;http://koji.fedoraproject.org/koji&gt;, determine what the versions and releases of the latest packages are, download them and perform the comparison locally. The command line invocation would be:</p> </dd>
</dl> 
<pre>$ fedabipkgdiff --from fc23 --to fc24 httpd
</pre>
<dl> 
<dt>4.</dt> 
<dd>Compare the ABI of binaries of two builds of the <b>httpd</b> package, designated their versions and releases. <p>If we want to do perform the ABI comparison for all the processor architectures supported by Fedora &lt;https://getfedora.org&gt; the command line invocation would be:</p> </dd>
</dl> 
<pre>$ fedabipkgdiff httpd-2.8.14.fc23 httpd-2.8.14.fc24
</pre>
<p>But if we want to perform the ABI comparison for a specific architecture, say, x86_64, then the command line invocation would be:</p> 
<pre>$ fedabipkgdiff httpd-2.8.14.fc23.x86_64 httpd-2.8.14.fc24.x86_64
</pre>
<dl> 
<dt>5.</dt> 
<dd>If the use wants to also compare the sub-packages of a given package, she can use the –all-subpackages option. The first command of the previous example would thus look like:</dd>
</dl> 
<pre>$ fedabipkgdiff --all-subpackages httpd-2.8.14.fc23 httpd-2.8.14.fc24
</pre>
<h2>Author</h2>
<p>Dodji Seketeli</p> <h2>Copyright</h2>
<p>2014-2025, Red Hat, Inc.</p>
