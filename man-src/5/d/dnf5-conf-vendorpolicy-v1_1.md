---
title: "dnf5.conf-vendorpolicy-v1_1(5)"
name: "dnf5-conf-vendorpolicy-v1_1"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dnf5-conf-vendorpolicy-v1_1/"
description: "dnf5.conf-vendorpolicy-v1_1 – DNF5 Vendor Change Policy File Reference - v1.1"
---

<p>dnf5.conf-vendorpolicy-v1_1 – DNF5 Vendor Change Policy File Reference - v1.1</p> <h2>DESCRIPTION</h2>
<p>This document describes the structure and syntax of the DNF5 Vendor Change Policy configuration files using <b>version 1.1</b> format.</p>
<p>For general information about vendor change policy files, see DNF5 Vendor Change Policy File Reference.</p> <h2>FILE STRUCTURE</h2> <h3>Required Fields</h3> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>String <p>Configuration file format version.</p> <p>For this format, must be set to <b>&quot;1.1&quot;</b>.</p> <p>This field is mandatory and must be specified at the top level of the TOML file.</p> <p>Example:</p> </dd>
</dl> 
<pre>version = '1.1'
</pre>
<p><b>Note:</b></p> <p>For the configuration file to have any effect on vendor change policy, it must contain at least one of the supported lists (see below): <b>outgoing_vendors</b>, <b>incoming_vendors</b>, <b>equivalent_vendors</b>, <b>outgoing_packages</b>, or <b>incoming_packages</b>.</p><p>If the file contains no lists, it will be loaded and its version will be validated, but it will not define any rules and will not affect vendor manager behavior.</p>
<h3>Vendor Mapping Definition</h3>
<p>The following vendor lists can be used to define vendor mappings. All lists are optional and can be freely combined. All conditions are evaluated together.</p> <dl> 
<dt><b><b>[[outgoing_vendors]]</b></b></dt> 
<dd>Array of tables <p>List of vendors from which changes are allowed (outgoing package vendors).</p> </dd> 
<dt><b><b>[[incoming_vendors]]</b></b></dt> 
<dd>Array of tables <p>List of vendors to which changes are allowed (incoming package vendors).</p> </dd> 
<dt><b><b>[[equivalent_vendors]]</b></b></dt> 
<dd>Array of tables <p>List of vendors that are mutually equivalent. Changes are allowed in both directions between all vendors in this list.</p> <p><b>Note:</b></p> </dd>
</dl> <p><b>equivalent_vendors</b> is actually a shorthand notation. It is equivalent to listing the same vendors in both <b>outgoing_vendors</b> and <b>incoming_vendors</b>.</p><p><b>Important:</b></p> <p>A vendor change during package replacement is allowed <b>only if both conditions</b> <b>are met simultaneously</b>:</p>
<ul> <li>The vendor of the outgoing (installed) package is listed in <b>outgoing_vendors</b> or <b>equivalent_vendors</b> (or both <b>outgoing_vendors</b> and <b>equivalent_vendors</b> are missing, which allows any vendor)</li> <li>The vendor of the incoming (new) package is listed in <b>incoming_vendors</b> or <b>equivalent_vendors</b> (or both <b>incoming_vendors</b> and <b>equivalent_vendors</b> are missing, which allows any vendor)</li>
</ul>
<h3>Vendor Entry Fields</h3>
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
</dl><h3>Package Filtering</h3>
<p>Vendor change policies can be further restricted to apply only to specific packages using package filters. These are optional and allow fine-grained control over which packages are allowed to change vendors.</p> <dl> 
<dt><b><b>[[outgoing_packages]]</b></b></dt> 
<dd>Array of tables <p>List of package filters that restrict which outgoing (installed) packages are allowed to change vendors. If omitted, all packages are allowed to change from their current vendor.</p> </dd> 
<dt><b><b>[[incoming_packages]]</b></b></dt> 
<dd>Array of tables <p>List of package filters that restrict which incoming (new) packages are allowed to be installed with a vendor change. If omitted, all packages are allowed to be installed regardless of vendor.</p> </dd>
</dl><h3>Package Filter Entry Fields</h3>
<p>Each entry in <b>[[outgoing_packages]]</b> or <b>[[incoming_packages]]</b> can contain:</p> <dl> 
<dt><b><b>filters</b></b></dt> 
<dd>Array of tables <p>Required field.</p> <p>List of filter conditions that must all match for the package to be affected by this rule. Each filter is a table with the following fields:</p> </dd>
</dl> <dl> 
<dt><b><b>filter</b></b></dt> 
<dd>String <p>Required field.</p> <p>The package attribute to filter on.</p> <p>Supported values:</p> </dd>
</dl> <ul> <li><b>&quot;name&quot;</b> - package name</li> <li><b>&quot;source_name&quot;</b> - source package name</li> <li><b>&quot;evr&quot;</b> - Epoch-Version-Release string</li> <li><b>&quot;epoch&quot;</b> - epoch number</li> <li><b>&quot;version&quot;</b> - version string</li> <li><b>&quot;release&quot;</b> - release string</li> <li><b>&quot;arch&quot;</b> - package architecture</li> <li><b>&quot;repoid&quot;</b> - repository ID</li> <li><b>&quot;cmdline_repo&quot;</b> - whether the package is from command-line repository (boolean)</li>
</ul>
<dl> 
<dt><b><b>value</b></b></dt> 
<dd>String <p>Required field.</p> <p>The value to match against.</p> </dd>
</dl> <ul> <li>For <b>cmdline_repo</b> filter, use <b>&quot;true&quot;</b>/<b>&quot;1&quot;</b> or <b>&quot;false&quot;</b>/<b>&quot;0&quot;</b></li> <li>For <b>epoch</b> filter, use a numeric string (e.g., <b>&quot;0&quot;</b>, <b>&quot;1&quot;</b>)</li> <li>For other filters, use appropriate string values</li>
</ul>
<dl> 
<dt><b><b>comparator</b></b></dt> 
<dd>String <p>Optional field.</p> <p>The matching method to use.</p> <p>Default: <b>&quot;EXACT&quot;</b></p> <p><b>For string-based filters</b> (<b>name</b>, <b>source_name</b>, <b>arch</b>, <b>repoid</b>):</p> <p>Same values as for vendor comparator: <b>EXACT</b>, <b>NOT_EXACT</b>, <b>IEXACT</b>, <b>NOT_IEXACT</b>, <b>CONTAINS</b>, <b>NOT_CONTAINS</b>, <b>ICONTAINS</b>, <b>NOT_ICONTAINS</b>, <b>STARTSWITH</b>, <b>ISTARTSWITH</b>, <b>ENDSWITH</b>, <b>IENDSWITH</b>, <b>REGEX</b>, <b>IREGEX</b>, <b>GLOB</b>, <b>NOT_GLOB</b>, <b>IGLOB</b>, <b>NOT_IGLOB</b></p> <p><b>For version-based filters</b> (<b>evr</b>, <b>epoch</b>, <b>version</b>, <b>release</b>):</p> </dd>
</dl> <ul> <li><b>&quot;EXACT&quot;</b> - equal to</li> <li><b>&quot;NOT_EXACT&quot;</b> - not equal to</li> <li><b>&quot;GT&quot;</b> - greater than</li> <li><b>&quot;GTE&quot;</b> - greater than or equal to</li> <li><b>&quot;LT&quot;</b> - less than</li> <li><b>&quot;LTE&quot;</b> - less than or equal to</li>
</ul>
<p><b>Note:</b></p> <p>Version-based filters use proper RPM version comparison semantics instead of lexical string comparison. This ensures correct version ordering (e.g., &quot;1.10&quot; &gt; &quot;1.9&quot;).</p><p><b>Note:</b></p> <p>The <b>cmdline_repo</b> filter only supports <b>&quot;EXACT&quot;</b> comparator.</p><dl> 
<dt><b><b>exclude</b></b></dt> 
<dd>Boolean <p>Optional field.</p> <p>If <b>true</b>, packages matching the filters are excluded from the rule. This is useful for defining exceptions. Exclusion rules must appear before the rules from which packages should be excluded.</p> <p>Default: <b>false</b></p> </dd>
</dl><h2>EXAMPLES</h2> <h3>Example 1: Allow change from &quot;VendorA&quot; to &quot;VendorB&quot;</h3>
<p>This example shows the minimal required configuration, allowing a change from &quot;VendorA&quot; to &quot;VendorB&quot;, but not the reverse.</p> 
<pre>version = '1.1'
[[outgoing_vendors]]
vendor = 'VendorA'
[[incoming_vendors]]
vendor = 'VendorB'
</pre>
<h3>Example 2: Allow change from any vendor to &quot;My Trusted Vendor&quot;</h3>
<p>This example shows allowing a change from any vendor to &quot;My Trusted Vendor&quot;, but not the reverse. Missing <b>outgoing_vendors</b> means any vendor is allowed.</p> 
<pre>version = '1.1'
[[incoming_vendors]]
vendor = 'My Trusted Vendor'
</pre>
<h3>Example 3: Equivalent vendors</h3>
<p>This example shows vendors that are mutually equivalent, allowing changes in both directions.</p> 
<pre>version = '1.1'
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
<pre>version = '1.1'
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
<h3>Example 5: Combining equivalent vendors with incoming vendors</h3>
<p>This example demonstrates combining <b>equivalent_vendors</b> with <b>incoming_vendors</b>, a feature introduced in version <b>&quot;1.1&quot;</b>. &quot;First Vendor&quot; and &quot;Second Vendor&quot; are mutually equivalent, and both can change to &quot;Third Vendor&quot;.</p> 
<pre>version = '1.1'
[[equivalent_vendors]]
vendor = 'First Vendor'
[[equivalent_vendors]]
vendor = 'Second Vendor'
[[incoming_vendors]]
vendor = 'Third Vendor'
</pre>
<h3>Example 6: Allow command-line packages from any vendor</h3>
<p>This example allows installing packages from the command-line repository from any vendor, bypassing vendor restrictions.</p> 
<pre>version = '1.1'
[[incoming_packages]]
filters = [
  { filter = 'cmdline_repo', value = 'true' }
]
</pre>
<h3>Example 7: Command-line packages with exclusion</h3>
<p>This example allows installing packages from the command-line repository from any vendor, except for packages whose names start with &quot;mypackage&quot;.</p> 
<pre>version = '1.1'
[[incoming_packages]]
filters = [
  { filter = 'name', value = 'mypackage', comparator = 'STARTSWITH' }
]
exclude = true
[[incoming_packages]]
filters = [
  { filter = 'cmdline_repo', value = 'true' }
]
</pre>
<h3>Example 8: Allow change from any vendor to specific one with package filtering</h3>
<p>This example allows a change from any vendor to &quot;My Vendor&quot;, but only for incoming packages whose source package name is &quot;mypackage&quot; and version is greater than or equal to &quot;2.0&quot;.</p> 
<pre>version = '1.1'
[[incoming_packages]]
filters = [
  { filter = 'source_name', value = 'mypackage' },
  { filter = 'version', value = '2.0', comparator = 'GTE' }
]
[[incoming_vendors]]
vendor = 'My Vendor'
</pre>
<h2>SEE ALSO</h2> <ul> <li>DNF5 Vendor Change Policy File Reference</li> <li>DNF5 Vendor Change Policy File Reference - v1.0</li> <li><b>dnf5.conf(5)</b>, DNF5 Configuration Reference</li>
</ul><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
