---
title: "filter_syntax(5)"
name: "filter_syntax"
section: "5"
letter: "f"
url: "/docs/linux/man/5-filter_syntax/"
description: "rules.filter – Input format for filtergen packet filter compiler"
---

<p>rules.filter – Input format for filtergen packet filter compiler</p>
 <h2>INTRO</h2>
<p>This file describes the input syntax accepted by <b>filtergen</b>(8).</p>
 <h2>BASICS</h2>
<p>In general form, a filter rule is described by a <i>direction</i>, an <i>interface</i>, a <i>target</i> and (possibly empty) sets of <i>matches</i> and <i>options</i>.</p>

<p>Simple rules will look like:</p>
<p><i>direction interface match0 .. matchN target;</i></p>
<p>for example:</p>

<p><i>input eth0 source host1 dest host2 proto tcp dport http accept;</i></p>
<p>Note that the elements of the rule can be placed in any order, with the exception that the <i>interface</i> must <i>immediately</i> follow the direction. Thus, this rule is equivalent to the above (though perhaps less readable):</p>
<p><i>proto tcp source host1 dport http accept dest host2 input eth0;</i></p>
<p>The semicolon separates rules. It is optional before a closing brace or the end of a file. Whitespace is not significant. Anything after a hash (&quot;<i>#</i>&quot;) on a line is ignored.</p>
 <h3>DIRECTION</h3>
<p>A direction merely specifies whether to match packets being sent or received. The only two directions available are &quot;input&quot; and &quot;output&quot;. Forwarded packets will pass through both,</p>
 <h3>INTERFACE</h3>
<p>This specifies which real or virtual network device to filter. As far as filtergen is concerned, this is just a text string. It must be the same as the device name on the target system. Common names on Linux are &quot;eth0&quot;, &quot;eth1&quot;, ..., &quot;ppp0&quot;, etc. Other systems will have different naming rules.</p>
<p>If you want to match all interfaces, you can specify &quot;*&quot; (without the quotes).</p>
 <h3>TARGET</h3>
<p>A <i>target</i> notes what we do with a matching packet. Universal options are <i>accept</i> and <i>drop</i> which, respectively, state that the packet should be allowed as normal, or thrown away. Some backends support <i>reject</i> to throw away a packet, but send notification to the sender that it was denied, <i>masq</i> (on <i>output</i> rules only) to &quot;masquerade&quot; a packet - alter it so that it appears to come from the address of the sending interface - and <i>proxy</i> (and its deprecated alias <i>redirect</i>) to divert a connection via the local system.</p>
 <h3>MATCHES</h3>
<p>The <i>matches</i> are the meat of the rule. They apply a set of tests to a packet and decide if this rule will be used to process it. Available matches are:</p>
<p><i>source addr-range</i> <i>dest addr-range</i></p>
<p><i>proto {tcp|udp|icmp|...}</i> <i>sport port-range</i> <i>dport port-range</i> <i>icmptype icmp-type</i></p>
<p>Matches can be negated by prefixing them with a &quot;!&quot;:</p>

<pre>	input eth0 ! dest 10.0.0.3 reject;</pre>
<p>(note than not all backends can support this).</p>
 <h3>OPTIONS</h3>
<p><i>Options</i> affect the behaviour of the matcher or the target. Currently implemented are <i>log</i>, which logs packets, <i>local</i>, which means only to check packets to or from this interface, <i>forward</i> which means the opposite of <i>local</i>, and <i>oneway</i> which causes the backend to omit rules which permit return packets.</p>
<p>The <i>log</i> option can optionally specify a message to log matching packets with, where the backend supports it:</p>

<pre>	input eth0 source {
		10.0.0.0/8 192.168.0.0/16
	} log text &quot;private addresses&quot; drop;</pre>
<p>Note that the <i>oneway</i> option make have no effect when used with the <b>-l</b> command-line flag on backends which support it.</p>
 <h2>GROUPING</h2>
<p>Because it can get tedious to type:</p>

<pre>	input eth0 source foo dest bar proto tcp dport http accept;
	input eth0 source foo dest bar proto tcp dport https accept;
	input eth0 source foo dest bar proto tcp dport nntp accept;
	input eth0 source foo dest bar proto tcp sport 1:1023 dport ssh accept;
	...</pre>
<p>filter allows you to group rules with a set syntax:</p>

<pre>	input eth0 source foo dest bar proto tcp {
		dport http;
		dport https;
		dport nntp;
		sport 1:1023 dport ssh;
	} accept;</pre>
<p>Matches which accept arguments can also be grouped:</p>

<pre>	input eth0 source foo dest bar proto tcp {
		dport {http https nntp};
		sport 1:1023 dport ssh;
	} accept;</pre>
 <h2>OUT-OF-LINE GROUPS</h2>
<p>It is commonly the case that both hosts and routers have long lists of similar looking rules to allow traffic between groups of hosts, as above. What if we had another pair of hosts which needed a variety of services? We could simply put the rule groups one after the other:</p>

<pre>	input eth0 source foo dest bar proto tcp {
		dport {http https nntp};
		sport 1:1023 dport ssh;
	} accept;
	input eth0 source baz dest quux proto tcp {
		dport {1264 1521 1984 8008 8080 26000};
	} accept;</pre>
<p>The above generates 11 rules, and every additional port adds another rule through which packets will pass (well, ones which don't match any of the above). The first four output rules have the same source and destination hosts and protocol, and we know that if it doesn't match those on the first rule, it won't on the next three, either. Out-of-line groups use this fact to streamline things somewhat:</p>

<pre>	input eth0 source foo dest bar [
		proto tcp {
			dport {http https nntp};
			sport 1:1023 dport ssh;
		} accept;
	];
	input eth0 source baz dest quux [
		proto tcp { dport {1264 1521 1984 8008 8080 26000}; } accept;
	];</pre>
<p>Where the underlying system supports it, everything inside the square brackets is moved into a separate &quot;chain&quot; (in ipchains and iptables-speak) or &quot;group&quot; (in ipfilter-speak). Thus, any packet not matching &quot;source foo dest bar&quot; or &quot;source baz dest quux&quot; above will be checked against only two rules, not eleven.</p>
<p>Note that matches which must appear together, like &quot;proto tcp&quot; and &quot;sport 12345&quot; need to be either both in the group, or both out of it.</p>
 <h2>INCLUDING OTHER FILES</h2>
<p>You can, if necessary, include other files containing filtergen statements in your filter files, with the <i>include</i> directive. This is legal anywhere in the file, and acts as if you literally read the included file into the position where the <i>include</i> is placed. This allows you to, for example, specify a common set of addresses (say, your monitoring system) and reference them in multiple locations:</p>

<pre>	input eth0 {
		proto tcp dport ssh source {
			include monitoring-hosts.acl
		} accept;
		
		...
		
		# NRPE
		proto tcp dport 5666 source {
			include monitoring-hosts.acl
		} accept;
	}
	
	output eth0 {
		proto tcp sport ssh dest {
			include monitoring-hosts.acl
		} accept;
		
		...
		
		# NRPE
		proto tcp sport 5666 source {
			include monitoring-hosts.acl
		} accept;
	}</pre>
<p>Whilst you could improve this particular example without an <i>include</i> by grouping your ssh and NRPE ports together, you'd still have two places to edit when you changed your set of monitoring hosts. Using include, you can have a single place to change when you change your monitoring hosts.</p>
<p>You can also include a glob of files, rather than a single file, by using one of the shell globbing metacharacters '<i>*</i>', '<i>?</i>', or '<i>[</i>'. This will cause filtergen to expand that glob and parse the files as if you had included them one-by-one, in your locale's sorted order. This is very handy if you configure your systems with an automated system, because you can dump a series of files into a directory depending on what classes are defined, and filtergen will pick them all up. The sorting is to ensure that your rules appear in the order you want them, rather than some higgledy-piggledy mess. Note that any directories that match your glob will not be recursively included in this mode.</p>
<p>Finally, you can just provide a directory name, and filtergen will include all the files and directories under there, recursively (excluding hidden files, starting with a '.'). <b>This method of including files is strongly</b> <b>deprecated</b>. There is no defined sort order, and if your editor leaves backup or temporary files around, or your configuration management system puts it's backups in the same directory as the original file (cfengine, I'm looking at <i>you</i>), you can find yourself including files you really didn't intend -- hence why it is a bad idea. Instead, use a glob (above) with an explicit extension (we like <i>*.fg</i>) to perform your directory inclusions with minimal chance of accidents.</p>

 <h2>EXAMPLE</h2>
<p>Here's a fairly complete example, for a single-interface machine:</p>

<pre>	#
	# Example filter for (for example) a mail server
	#
	# Unfortunately, we don't have time to audit the
	# communications which go on locally
	{input lo; output lo} accept;
	# But we want to be a bit more careful when speaking
	# to the outside world
	input eth0 {
		# Sadly, we share a DMZ with Windows machines.
		# Don't log their netbios noise
		proto {tcp udp} source ournet/24 dport 137:139 drop;
		proto tcp {
			dport { smtp pop-3 } accept;
			dport ssh source ournet/24 accept;
			# We don't answer this, but don't want to
			# cause timeouts by blocking it
			dport auth reject;
			log drop;
		};
		# We don't run any UDP (or other non-TCP)
		# services
		log drop;
	};
	output eth0 {
		proto tcp {
			dport { smtp auth } accept;
			log drop;
		};
		# Outbound DNS is OK
		proto udp dport domain dest { ns0 ns1 } accept;
		log drop;
	};</pre>
 <h2>SEE ALSO</h2>
<p><b>filtergen</b>(8), <b>filter_backends</b>(7)</p>
