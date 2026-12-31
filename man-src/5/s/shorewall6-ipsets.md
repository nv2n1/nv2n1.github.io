---
title: "shorewall6-ipsets(5)"
name: "shorewall6-ipsets"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-ipsets/"
description: "ipsets – Specifying the name if an ipset in Shorewall configuration files"
---

<p>ipsets – Specifying the name if an ipset in Shorewall configuration files</p> <h2>SYNOPSIS</h2>
<p>+ipsetname</p><p>+ipsetname[flag,...]</p><p>+[ipsetname,...]</p><h2>DESCRIPTION</h2>
<p>Note: In the above syntax descriptions, the square brackets (&quot;[]&quot;) are to be taken literally rather than as meta-characters.</p>
<p>In most places where a network address may be entered, an ipset may be substituted. Set names must be prefixed by the character &quot;+&quot;, must start with a letter and may be composed of alphanumeric characters, &quot;-&quot; and &quot;_&quot;.</p>
<p>Whether the set is matched against the packet source or destination is determined by which column the set name appears (SOURCE or DEST). For those set types that specify a tuple, two alternative syntaxes are available:</p>
<p>[<i>number</i>] - Indicates that 'src' or
<br/> 'dst' should be repeated <i>number</i> times.
<br/> Example: myset[2].</p>
<p>[<i>flag</i>,...] where
<br/> <i>flag</i> is <b>src</b> or
<br/> <b>dst</b>. Example: myset[src,dst].</p>
<p>In a SOURCE or SPORT column, the following pairs are equivalent:</p>

<p>•+myset[2] and +myset[src,src]</p>
<p>In a DEST or DPORT column, the following pairs are equivalent:</p>

<p>•+myset[2] and +myset[dst,dst]</p>
<p>Beginning with Shorewall 4.4.14, multiple source or destination matches may be specified by enclosing the set names within +[...]. The set names need not be prefixed with '+'. When such a list of sets is specified, matching packets must match all of the listed sets.</p>
<p>For information about set lists and exclusion, see <b>shorewall-exclusion</b>[1] (5).</p>
<p>Beginning with Shorewall 4.5.16, you can increment one or more nfacct objects each time a packet matches an ipset. You do that by listing the objects separated by commas within parentheses.</p>
<p>Example:</p>
<p>+myset[src](myobject)</p>
<p>In that example, when the source address of a packet matches the <b>myset</b> ipset, the <b>myobject</b> nfacct counter will be incremented.</p>
<p>Beginning with Shorewall 4.6.0, an ipset name (and src/dst list, if any) can be immediately be followed by a list of match options.</p>

<p><br/>
<b>Important</b>
</p><p>These additional match options are not available in <b><a href="/docs/linux/man/5-shorewall-tcfilters/">shorewall-tcfilters</a>(5)</b>[2].</p>
 <p>Available options are:</p>
<p>nomatch</p>
<p>If the set type supports the nomatch flag, then the matching is reversed: a match with an element flagged with nomatch returns true, while a match with a plain element returns false. This option requires the 'Ipset Match nomatch' capability in your kernel and ip[6]tables.</p>
<p>no-update-counters</p>
<p>The packet and byte counters of the matching element in the set won't be updated. By default, the packet and byte counters are updated. This option and those that follow require the 'Ipset Match counters' capability in your kernel and ip[6]tables.</p>
<p>no-update-subcounters</p>
<p>The packet and byte counters of the matching element in the member set of a list type of set won't be updated. Default the packet and byte counters are updated.</p>
<p>packets=<i>value</i></p>
<p>If the packet is matched an element in the set, match only if the packet counter of the element matches the given <i>value</i> also.</p>
<p>packets&lt;<i>value</i></p>
<p>If the packet is matched an element in the set, match only if the packet counter of the element is less than the given <i>value</i> as well.</p>
<p>packets&gt;<i>value</i></p>
<p>If the packet is matched an element in the set, match only if the packet counter of the element is greater than the given <i>value</i> as well.</p>
<p>packets!=<i>value</i></p>
<p>If the packet is matched an element in the set, match only if the packet counter of the element does not match the given <i>value</i> also.</p>
<p>bytes=<i>value</i></p>
<p>If the packet is matched an element in the set, match only if the byte counter of the element matches the given <i>value</i> also.</p>
<p>bytes&lt;<i>value</i></p>
<p>If the packet is matched an element in the set, match only if the byte counter of the element is less than the given <i>value</i> as well.</p>
<p>bytes&gt;<i>value</i></p>
<p>If the packet is matched an element in the set, match only if the byte counter of the element is greater than the given <i>value</i> as well.</p>
<p>bytes&lt;&gt;<i>value</i></p>
<p>If the packet is matched an element in the set, match only if the byte counter of the element does not match the given <i>value</i> also.</p> <h2>EXAMPLES</h2>
<p>In the examples that follow, myset, myset1 and myset2 are ipsets and myObject is an NFacct object name.</p>
<p>+myset</p>
<p>+myset[src]</p>
<p>+myset[2]</p>
<p>+[myset1,myset2[dst]]</p>
<p>+myset[src](myObject)</p>
<p>+myset[src,nomatch,packets&gt;100]</p>
<p>+myset[nomatch,no-update-counters](myObject)</p> <h2>FILES</h2>
<p>/etc/shorewall/accounting</p>
<p>/etc/shorewall6/accounting</p>
<p>/etc/shorewall/blrules</p>
<p>/etc/shorewall6/blrules</p>
<p>/etc/shorewall/hosts -- <b>Note:</b> Multiple matches enclosed in +[...] may not be used in this file.</p>
<p>/etc/shorewall6/hosts -- <b>Note:</b> Multiple matches enclosed in +[...] may not be used in this file.</p>
<p>/etc/shorewall/maclist -- <b>Note:</b> Multiple matches enclosed in +[...] may not be used in this file.</p>
<p>/etc/shorewall6/maclist -- <b>Note:</b> Multiple matches enclosed in +[...] may not be used in this file.</p>
<p>/etc/shorewall/rules</p>
<p>/etc/shorewall6/rules</p>
<p>/etc/shorewall/secmarks</p>
<p>/etc/shorewall6/secmarks</p>
<p>/etc/shorewall/mangle</p>
<p>/etc/shorewall6/mangle</p>
<p>/etc/shorewall/snat</p>
<p>/etc/shorewall6/snat</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-exclusion</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-exclusion.html</p>
<dl> 
<dt> 2.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-tcfilters/">shorewall-tcfilters</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcfilters.html</p>
