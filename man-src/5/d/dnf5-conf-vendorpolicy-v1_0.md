---
title: "dnf5.conf-vendorpolicy-v1_0(5)"
name: "dnf5-conf-vendorpolicy-v1_0"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dnf5-conf-vendorpolicy-v1_0/"
description: "dnf5.conf-vendorpolicy-v1_0 – DNF5 Vendor Change Policy File Reference - v1.0"
---

<p>dnf5.conf-vendorpolicy-v1_0 – DNF5 Vendor Change Policy File Reference - v1.0</p> <h2>DESCRIPTION</h2>
<p>This document describes the structure and syntax of the DNF5 Vendor Change Policy configuration files using <b>version 1.0</b> format.</p>
<p>For general information about vendor change policy files, see DNF5 Vendor Change Policy File Reference.</p> <h2>FILE STRUCTURE</h2> <h3>Required Fields</h3> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>String <p>Configuration file format version.</p> <p>For this format, must be set to <b>&quot;1.0&quot;</b>.</p> <p>This field is mandatory and must be specified at the top level of the TOML file.</p> <p>Example:</p> </dd>
</dl> 
<pre>version = '1.0'
</pre>
<p><b>Note:</b></p> <p>For the configuration file to have any effect on vendor change policy, it must define vendor mappings using one of the allowed configurations (see below).</p><p>If the file contains no vendor lists, it will be loaded and its version will be validated, but it will not define any rules and will not affect vendor manager behavior.</p>
<h3>Vendor Mapping Definition</h3>
<p>The file can use one of the following vendor definition methods. <b>Only one method can be used</b>.</p>
<p><b>Option 1: Separate Lists (outgoing + incoming)</b></p> <dl> 
<dt><b><b>[[outgoing_vendors]]</b></b></dt> 
<dd>Array of tables <p>List of vendors from which changes are allowed (outgoing package vendors).</p> </dd> 
<dt><b><b>[[incoming_vendors]]</b></b></dt> 
<dd>Array of tables <p>List of vendors to which changes are allowed (incoming package vendors).</p> </dd>
</dl><p><b>Note:</b></p> <p><b>outgoing_vendors</b> and <b>incoming_vendors</b> must be either both present or both missing.</p><p><b>Important:</b></p> <p>A vendor change during package replacement is allowed <b>only if both conditions</b> <b>are met simultaneously</b>:</p>
<ul> <li>The vendor of the outgoing (installed) package is listed in <b>outgoing_vendors</b></li> <li>The vendor of the incoming (new) package is listed in <b>incoming_vendors</b></li>
</ul>
<p><b>Option 2: Equivalent Vendors</b></p> <dl> 
<dt><b><b>[[equivalent_vendors]]</b></b></dt> 
<dd>Array of tables <p>List of vendors that are mutually equivalent. Changes are allowed in both directions between all vendors in this list.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Cannot combine <b>equivalent_vendors</b> with <b>outgoing_vendors</b> or <b>incoming_vendors</b>. However, <b>equivalent_vendors</b> is actually a shorthand notation. It is equivalent to listing the same vendors in both <b>outgoing_vendors</b> and <b>incoming_vendors</b>.</p><h3>Vendor Entry Fields</h3>
<p>Each entry in <b>[[outgoing_vendors]]</b>, <b>[[incoming_vendors]]</b>, or <b>[[equivalent_vendors]]</b> can contain the following fields:</p> <dl> 
<dt><b><b>vendor</b></b></dt> 
<dd>String <p>Required field.</p> <p>Vendor name or pattern for matching.</p> </dd> 
<dt><b><b>comparator</b></b></dt> 
<dd>String <p>Optional field.</p> <p>The matching method to use when comparing vendor strings.</p> <p>Default: <b>&quot;EXACT&quot;</b></p> <p>Supported values:</p> </dd>
</dl> <ul> <li><b>&quot;EXACT&quot;</b> - exact match (case-sensitive)</li> <li><b>&quot;IEXACT&quot;</b> - exact match (case-insensitive)</li> <li><b>&quot;GLOB&quot;</b> - glob pattern (case-sensitive)</li> <li><b>&quot;IGLOB&quot;</b> - glob pattern (case-insensitive)</li> <li><b>&quot;REGEX&quot;</b> - regular expression (case-sensitive)</li> <li><b>&quot;IREGEX&quot;</b> - regular expression (case-insensitive)</li> <li><b>&quot;CONTAINS&quot;</b> - contains string (case-sensitive)</li> <li><b>&quot;ICONTAINS&quot;</b> - contains string (case-insensitive)</li> <li><b>&quot;STARTSWITH&quot;</b> - starts with (case-sensitive)</li> <li><b>&quot;ISTARTSWITH&quot;</b> - starts with (case-insensitive)</li> <li><b>&quot;ENDSWITH&quot;</b> - ends with (case-sensitive)</li> <li><b>&quot;IENDSWITH&quot;</b> - ends with (case-insensitive)</li> <li><b>&quot;NOT_EXACT&quot;</b>, <b>&quot;NOT_IEXACT&quot;</b>, <b>&quot;NOT_GLOB&quot;</b>, <b>&quot;NOT_IGLOB&quot;</b>, <b>&quot;NOT_CONTAINS&quot;</b>, <b>&quot;NOT_ICONTAINS&quot;</b> - negated variants</li>
</ul>
<dl> 
<dt><b><b>exclude</b></b></dt> 
<dd>Boolean <p>Optional field.</p> <p>If <b>true</b>, the vendor is excluded from the rule. This is useful for defining exceptions to more general rules. Rules (vendor entries) are processed in the order they are defined. This means that an exclude rule must appear before the rules from which the vendor should be excluded.</p> <p>Default: <b>false</b></p> </dd>
</dl><h2>EXAMPLES</h2> <h3>Example 1: Allow change from &quot;VendorA&quot; to &quot;VendorB&quot;</h3>
<p>This example shows the minimal required configuration, allowing a change from &quot;VendorA&quot; to &quot;VendorB&quot;, but not the reverse.</p> 
<pre>version = '1.0'
[[outgoing_vendors]]
vendor = 'VendorA'
[[incoming_vendors]]
vendor = 'VendorB'
</pre>
<h3>Example 2: Allow change from any vendor to &quot;My Trusted Vendor&quot;</h3>
<p>This example shows allowing a change from any vendor to &quot;My Trusted Vendor&quot;, but not the reverse (requires explicit rule for allowing all vendors).</p> 
<pre>version = '1.0'
[[outgoing_vendors]]
vendor = ''
comparator = 'CONTAINS'
[[incoming_vendors]]
vendor = 'My Trusted Vendor'
</pre>
<h3>Example 3: Equivalent vendors</h3>
<p>This example shows vendors that are mutually equivalent, allowing changes in both directions.</p> 
<pre>version = '1.0'
# All following vendors are mutually equivalent
[[equivalent_vendors]]
vendor = 'Fedora Project'
[[equivalent_vendors]]
vendor = 'Red Hat'
comparator = 'ISTARTSWITH'
[[equivalent_vendors]]
vendor = 'CentOS'
comparator = 'ISTARTSWITH'
</pre>
<h3>Example 4: Equivalent vendors with an exclusion</h3>
<p>This example shows a vendor policy for SUSE-related vendors with an exclusion for openSUSE Build Service.</p> 
<pre>version = '1.0'
# All following vendors are mutually equivalent except excluded ones
[[equivalent_vendors]]
vendor = 'openSUSE Build Service'
comparator = 'ISTARTSWITH'
exclude = true
[[equivalent_vendors]]
vendor = 'SUSE'
comparator = 'ISTARTSWITH'
[[equivalent_vendors]]
vendor = 'openSUSE'
comparator = 'ISTARTSWITH'
</pre>
<h2>SEE ALSO</h2> <ul> <li>DNF5 Vendor Change Policy File Reference</li> <li>DNF5 Vendor Change Policy File Reference - v1.1</li> <li><b>dnf5.conf(5)</b>, DNF5 Configuration Reference</li>
</ul><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
