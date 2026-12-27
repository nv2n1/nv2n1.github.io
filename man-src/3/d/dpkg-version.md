---
title: "Dpkg::Version(3)"
name: "dpkg-version"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-version/"
description: "Dpkg::Version – handling and comparing dpkg-style version numbers"
---

<p>Dpkg::Version – handling and comparing dpkg-style version numbers</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::Version module provides pure-Perl routines to compare dpkg-style version numbers (as used in Debian packages) and also an object oriented interface overriding perl operators to do the right thing when you compare Dpkg::Version object between them.</p> <h2>METHODS</h2>
<dl> 
<dt>$v = Dpkg::Version-&gt;new($version, %opts)</dt> 
<dd>Create a new Dpkg::Version object corresponding to the version indicated in the string (scalar) $version. By default it will accept any string and consider it as a valid version, but this can be controlled with the &quot;check&quot; option. <p>You can always call $v-&gt;<b>is_valid()</b> later on to verify that the version is valid.</p> <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>check</b></dt> 
<dd>Setting this option to true will return undef if the version is invalid (see $v-&gt;<b>version_check()</b> for details).</dd>
</dl> 
<dl> 
<dt>boolean evaluation</dt> 
<dd>When the Dpkg::Version object is used in a boolean evaluation (for example in &quot;if ($v)&quot; or &quot;$v ? \&quot;$v\&quot; : 'default'&quot;) it returns true if the version stored is valid ($v-&gt;<b>is_valid()</b>) and false otherwise. <p><b>Notice</b>: Between dpkg 1.15.7.2 and 1.19.1 this overload used to return $v-&gt;<b>as_string()</b> if $v-&gt;<b>is_valid()</b>, a breaking change in behavior that caused &quot;0&quot; versions to be evaluated as false. To catch any possibly intended code that relied on those semantics, this overload emitted a warning with category &quot;Dpkg::Version::semantic_change::overload::bool&quot; between dpkg 1.19.1 and 1.20.0. Once fixed, or for already valid code the warning could be quiesced for that specific versions with</p>  <pre>  no if $Dpkg::Version::VERSION eq '1.02',
     warnings =&gt; qw(Dpkg::Version::semantic_change::overload::bool);
    </pre> <p>added after the &quot;use Dpkg::Version&quot;.</p> </dd> 
<dt>$v-&gt;<b>is_valid()</b></dt> 
<dd>Returns true if the version is valid, false otherwise.</dd> 
<dt>$v-&gt;<b>epoch()</b>, $v-&gt;<b>version()</b>, $v-&gt;<b>revision()</b></dt> 
<dd>Returns the corresponding part of the full version string.</dd> 
<dt>$v-&gt;<b>is_native()</b></dt> 
<dd>Returns true if the version is native, false if it has a revision. <p><b>Note</b>: On some vendors, dpkg has been made incoherent, and a native source package format can end up having a non-native version, adding to the confusion of the whole concept. And while this method would be fine to be used on vendors that have a coherent native source concept, this is not a pattern that will be portably relied on. Thus this method is being deprecated. Depending on the context, using the $v-&gt;<b>has_revision()</b> method might be sensible.</p> </dd> 
<dt>$v-&gt;<b>has_epoch()</b></dt> 
<dd>Returns true if the version has an epoch, false otherwise.</dd> 
<dt>$v-&gt;<b>has_revision()</b></dt> 
<dd>Returns true if the version has a revision, false otherwise.</dd> 
<dt>$v1 &lt;=&gt; $v2, $v1 &lt; $v2, $v1 &lt;= $v2, $v1 &gt; $v2, $v1 &gt;= $v2</dt> 
<dd>Numerical comparison of various versions numbers. One of the two operands needs to be a Dpkg::Version, the other one can be anything provided that its string representation is a version number.</dd> 
<dt>&quot;$v&quot;, $v-&gt;<b>as_string()</b>, $v-&gt;as_string(%opts)</dt> 
<dd>Accepts an optional option hash reference, affecting the string conversion. <p>Options:</p> </dd>
</dl> <dl> 
<dt>omit_epoch (defaults to 0)</dt> 
<dd>Omit the epoch, if present, in the output string.</dd> 
<dt>omit_revision (defaults to 0)</dt> 
<dd>Omit the revision, if present, in the output string.</dd>
</dl> <p>Returns the string representation of the version number.</p> <h2>FUNCTIONS</h2>
<p>All the functions are exported by default.</p>
<dl> 
<dt>version_compare($a, $b)</dt> 
<dd>Returns -1 if $a is earlier than $b, 0 if they are equal and 1 if $a is later than $b. <p>If $a or $b are not valid version numbers, it dies with an error.</p> </dd> 
<dt>version_compare_relation($a, $rel, $b)</dt> 
<dd>Returns the result (0 or 1) of the given comparison operation. This function is implemented on top of <b>version_compare()</b>. <p>Allowed values for $rel are the exported constants REL_GT, REL_GE, REL_EQ, REL_LE, REL_LT. Use <b>version_normalize_relation()</b> if you have an input string containing the operator.</p> </dd> 
<dt>$rel = version_normalize_relation($rel_string)</dt> 
<dd>Returns the normalized constant of the relation $rel (a value among REL_GT, REL_GE, REL_EQ, REL_LE and REL_LT). Supported relations names in input are: &quot;gt&quot;, &quot;ge&quot;, &quot;eq&quot;, &quot;le&quot;, &quot;lt&quot;, &quot;&gt;&gt;&quot;, &quot;&gt;=&quot;, &quot;=&quot;, &quot;&lt;=&quot;, &quot;&lt;&lt;&quot;. &quot;&gt;&quot; and &quot;&lt;&quot; are also supported but should not be used as they are obsolete aliases of &quot;&gt;=&quot; and &quot;&lt;=&quot;.</dd> 
<dt>version_compare_string($a, $b)</dt> 
<dd>String comparison function used for comparing non-numerical parts of version numbers. Returns -1 if $a is earlier than $b, 0 if they are equal and 1 if $a is later than $b. <p>The &quot;~&quot; character always sort lower than anything else. Digits sort lower than non-digits. Among remaining characters alphabetic characters (A-Z, a-z) sort lower than the other ones. Within each range, the ASCII decimal value of the character is used to sort between characters.</p> </dd> 
<dt>version_compare_part($a, $b)</dt> 
<dd>Compare two corresponding sub-parts of a version number (either upstream version or debian revision). <p>Each parameter is split by <b>version_split_digits()</b> and resulting items are compared together. As soon as a difference happens, it returns -1 if $a is earlier than $b, 0 if they are equal and 1 if $a is later than $b.</p> </dd> 
<dt>@items = version_split_digits($version)</dt> 
<dd>Splits a string in items that are each entirely composed either of digits or of non-digits. For instance for &quot;1.024~beta1+svn234&quot; it would return (&quot;1&quot;, &quot;.&quot;, &quot;024&quot;, &quot;~beta&quot;, &quot;1&quot;, &quot;+svn&quot;, &quot;234&quot;).</dd> 
<dt>($ok, $msg) = version_check($version)</dt> 
 
<dt>$ok = version_check($version)</dt> 
<dd>Checks the validity of $version as a version number. Returns 1 in $ok if the version is valid, 0 otherwise. In the latter case, $msg contains a description of the problem with the $version scalar.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.05 (dpkg 1.23.3)</h3>
<p>New methods: $v-&gt;<b>has_epoch()</b>, $v-&gt;<b>has_revision()</b>.</p> <h3>Version 1.04 (dpkg 1.23.0)</h3>
<p>Deprecated method: $v-&gt;<b>is_native()</b>.</p> <h3>Version 1.03 (dpkg 1.20.0)</h3>
<p>Remove deprecation warning from semantic change in 1.02.</p> <h3>Version 1.02 (dpkg 1.19.1)</h3>
<p>Semantic change: bool evaluation semantics restored to their original behavior.</p> <h3>Version 1.01 (dpkg 1.17.0)</h3>
<p>New argument: Accept an options argument in $v-&gt;<b>as_string()</b>.</p>
<p>New method: $v-&gt;<b>is_native()</b>.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
