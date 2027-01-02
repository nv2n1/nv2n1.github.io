---
title: "Petal::Utils(3)"
name: "petal-utils"
section: "3"
letter: "p"
url: "/docs/linux/man/3-petal-utils/"
description: "Petal::Utils – Useful template modifiers for Petal."
---

<p>Petal::Utils – Useful template modifiers for Petal.</p> <h2>SYNOPSIS</h2>
<pre><code>  # install the default set of Petal modifiers:
  use Petal::Utils;
  # you can also install modifiers manually:
  Petal::Utils-&gt;install( 'some_modifier', ':some_set' );
  # see below for modifiers available &amp; template syntax</code></pre><h2>DESCRIPTION</h2>
<p>The Petal::Utils package contains commonly used Petal modifiers (or plugins), and bundles them with an easy-to-use installation interface. By default, a set of modifiers are installed into Petal when you use this module. You can change which modifiers are installed by naming them after the use statement:</p>

<pre>  # use the default set:
  use Petal::Utils qw( :default );
  # use the date set of modifiers:
  use Petal::Utils qw( :date );
  # use only named modifiers, plus the debug set:
  use Petal::Utils qw( UpperCase Date :debug );
  # don't install any modifiers
  use Petal::Utils qw();
</pre>
<p>You'll find a list of plugin sets throughout this document. You can also get a complete list by looking at the variable:</p>

<pre>  %Petal::Utils::PLUGIN_SET;
</pre>
<p>For details on how the plugins are installed, see the &quot;Advanced Petal&quot; section of the Petal documentation.</p> <h2>MODIFIERS</h2>
<p>Each modifier is listed under the set it belongs to.</p> <h3>:text</h3>
<dl> 
<dt>lowercase:, lc: $string</dt> 
<dd>Make the entire string lowercase.  <pre>  &lt;p tal:content=&quot;lc: $string&quot;&gt;lower&lt;/p&gt;
    </pre> </dd> 
<dt>uppercase:, uc: $string</dt> 
<dd>Make the entire string uppercase.  <pre>  &lt;p tal:content=&quot;uc: $string&quot;&gt;upper&lt;/p&gt;
    </pre> </dd> 
<dt>uc_first: $string</dt> 
<dd>Make the first letter of the string uppercase.  <pre>  &lt;p tal:content=&quot;uc_first: $string&quot;&gt;uc_first&lt;/p&gt;
    </pre> </dd> 
<dt>substr: $string [offset] [length] [ellipsis]</dt> 
<dd>Extract a substring from a string. Optionally add an ellipsis (...) to the end. See also, perldoc -f substr.  <pre>  &lt;span petal:content=&quot;substr:$str&quot;&gt;string&lt;/span&gt;       # does nothing
  &lt;span petal:content=&quot;substr:$str 2&quot;&gt;string&lt;/span&gt;     # cuts the first two chars
  &lt;span petal:content=&quot;substr:$str 2 5&quot;&gt;string&lt;/span&gt;   # extracts chars 2-7
  &lt;span petal:content=&quot;substr:$str 2 5 1&quot;&gt;string with ellipsis&lt;/span&gt;  # same as above and adds an ellipsis
    </pre> </dd> 
<dt>printf: format list</dt> 
<dd>The printf modifier acts exactly like Perl's sprintf function to print formatted strings.  <pre>  &lt;p petal:content=&quot;printf:'%s' 'Astro'&quot;&gt;Astro&lt;/p&gt;
  &lt;p petal:content=&quot;printf:'$%0.2f' '2.5'&quot;&gt;$2.50&lt;/p&gt;
    </pre> </dd>
</dl> <h3>:date</h3>
<dl> 
<dt>date: $date</dt> 
<dd>Convert a <b>time()</b> integer to a date string using Date::Format.  <pre>  &lt;span tal:replace=&quot;date: $date&quot;&gt;Jan  1 1970 01:00:01&lt;/span&gt;
    </pre> </dd> 
<dt>us_date: $date</dt> 
<dd>Convert an international date stamp (e.g., yyyymmdd, yyyy-mm-dd, yyyy/mm/dd) to US format (mm/dd/yyyy).  <pre>  &lt;p tal:content=&quot;us_date: $date&quot;&gt;2003-09-05&lt;/p&gt;
    </pre> </dd>
</dl> <h3>:logic</h3>
<dl> 
<dt>if: $expr1 then: $expr2 else: $expr3</dt> 
<dd>Do an if/then/else test and return the value of the expression executed. Truthfulness of $expr1 is according to Perl (e.g., non-zero, non-empty string).  <pre>  &lt;p tal:attributes=&quot;class if: on_a_page then: a_class else: another_class&quot;&gt;
    Some text here...
  &lt;/p&gt;
    </pre> </dd> 
<dt>or: $expr1 $expr2</dt> 
<dd>Do a logical or. Truthfulness is according to Perl (e.g., non-zero, non-empty string).  <pre>  &lt;p tal:if=&quot;or: $first $second&quot;&gt;
    first or second = &lt;span tal:replace=&quot;or: $first $second&quot;&gt;or&lt;/span&gt;
  &lt;/p&gt;
    </pre> </dd> 
<dt>and: $expr1 $expr2</dt> 
<dd>Do a logical and. Truthfulness is according to Perl (e.g., non-zero, non-empty string).  <pre>  first and second = &lt;span tal:replace=&quot;and: $first $second&quot;&gt;and&lt;/span&gt;
    </pre> </dd> 
<dt>equal:, eq: $expr1 $expr2</dt> 
<dd>Test for equality. Numbers are compared with &quot;==&quot;, strings with &quot;eq&quot;. Truthfulness is according to Perl (e.g., non-zero, non-empty string).  <pre>  first eq second = &lt;span tal:replace=&quot;eq: $first $second&quot;&gt;equal&lt;/span&gt;
    </pre> </dd> 
<dt>like: $expr $regex</dt> 
<dd>Test for equality to a regular expression (see perlre).  <pre>  name like regex = &lt;span tal:replace=&quot;like: $name ^Will.+m&quot;&gt;like&lt;/span&gt;
    </pre> </dd> 
<dt>decode, decode: expression search result [search result]... [default]</dt> 
<dd>The decode function has the functionality of an IF-THEN-ELSE statement. A case-sensitive regex comparison is performed. All text strings must be enclosed in single quotes.  <pre>    'expression' is the value to compare.
    'search' is the value that is compared against expression.
    'result' is the value returned, if expression is equal to search.
    'default. is optional.  If no matches are found, the decode will return
      default.  If default is omitted, then the decode statement will return
      null (if no matches are found). 
  &lt;p petal:content=&quot;decode:$str 'dog' 'Satchel'&quot;&gt;100&lt;/p&gt;  # if $str = dog, returns Satchel
  &lt;p petal:content=&quot;decode:$str 'cat' 'Buckey' 'Satchel'&quot;&gt;Astro&lt;/p&gt;  # if $str = cat, returns Buckey, else Satchel
    </pre> </dd>
</dl> <h3>:list</h3>
<dl> 
<dt>sort: $list</dt> 
<dd>Sort the values in a list before returning it.  <pre>  &lt;ul&gt;
    &lt;li tal:repeat=&quot;item sort: $array_ref&quot;&gt;$item&lt;/li&gt;
  &lt;/ul&gt;
    </pre> </dd> 
<dt>limit: $list count</dt> 
<dd>Limit the values in a list before returning it.  <pre>  &lt;ul&gt;
    &lt;li tal:repeat=&quot;item limit: $array_ref 2&quot;&gt;$item&lt;/li&gt;
  &lt;/ul&gt;
    </pre> </dd> 
<dt>limitr: $list count</dt> 
<dd>Shuffle the list then limit the returned values to the specified count.  <pre>  &lt;ul&gt;
    &lt;li tal:repeat=&quot;item limitr: $array_ref 2&quot;&gt;$item&lt;/li&gt;
  &lt;/ul&gt;
    </pre> </dd>
</dl> <h3>:hash</h3>
<dl> 
<dt>keys: $hash</dt> 
<dd>Return a list of keys for a hashref. Note: It appears that values cannot be accessed with dynamic keys. If you need the keys and values, use &quot;each:&quot;.  <pre>  &lt;ul&gt;
    &lt;li tal:repeat=&quot;key keys: $hash_ref&quot;&gt;&lt;span tal:replace=&quot;key&quot;&gt;key&lt;/span&gt;&lt;/li&gt;
  &lt;/ul&gt;
    </pre> </dd> 
<dt>each: $hash</dt> 
<dd>Return a list of key/value pairs for a hashref.  <pre>  &lt;ul&gt;
    &lt;li tal:repeat=&quot;item each: $hash_ref&quot;&gt;
      &lt;span tal:replace=&quot;item/key&quot;&gt;key&lt;/span&gt; =&gt; &lt;span tal:replace=&quot;item/val&quot;&gt;value&lt;/span&gt;
    &lt;/li&gt;
  &lt;/ul&gt;
    </pre> </dd>
</dl> <h3>:uri</h3>
<dl> 
<dt>uri_escape: $expr</dt> 
<dd>Use URI::Escape's <b>uri_escape()</b> to escape the return value of the expression.  <pre>  &lt;a href=&quot;http://foo/get.html?item=${uri_escape: item/key}&quot;&gt;get $item/key&lt;/a&gt;
    </pre> </dd> 
<dt>create_href: $url [protocol]</dt> 
<dd>Creates an absolute uri from a url with the given protocol (e.g., http, ftp -- do not include the protocol separators). If the url does not have the protocol included, it will be appended. If no protocol is given, 'http' will be used.  <pre>  &lt;a petal:attr=&quot;href create_href:$url&quot;&gt;HTTP Link&lt;/a&gt;
  &lt;a petal:attr=&quot;href create_href:$url ftp&quot;&gt;FTP Link&lt;/a&gt;
    </pre> </dd>
</dl> <h3>:debug</h3>
<dl> 
<dt>dump: $expr</dt> 
<dd>Dump the data strcture of the value given.  <pre>  dump name: &lt;span tal:replace=&quot;dump: name&quot;&gt;dump&lt;/span&gt;
    </pre> </dd>
</dl> <h2>SUPERSETS</h2>
<p>At the time of writing, the following supersets were available:</p>

<pre>   ':none'    =&gt; [],
   ':all'     =&gt; [qw( :default :hash :debug )],
   ':default' =&gt; [qw( :text :date :logic :list )],
</pre>
<p>See %Petal::Utils::PLUGIN_SET for an up-to-date list.</p> <h2>CONTRIBUTING</h2>
<p>Contributions to the modifiers are welcome! You can suggest new modifiers to add to the suite. You will have better luck getting your modifier added by providing a module (see lib/Petal/Utils/And.pm for an example), a patch to Utils.pm (with a modified PLUGIN_SET and documentation for your new modifier), and a test suite. All modifiers are subject to the discretion of the authors.</p> <h2>AUTHORS</h2>
<p>William McKee &lt;william@knowmad.com&gt;, and Steve Purkis &lt;spurkis@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003-2004 William McKee &amp; Steve Purkis.</p>
<p>This module is free software and is distributed under the same license as Perl itself. Use it at your own risk.</p> <h2>THANKS</h2>
<p>Thanks to Jean-Michel Hiver for making Petal available to the Perl community.</p> <h2>SEE ALSO</h2>
<p>Petal</p>
