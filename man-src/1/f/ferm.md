---

title: "ferm(1)"
name: "ferm"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ferm/"
description: "ferm – a firewall rule parser for linux"
---

<p>ferm – a firewall rule parser for linux</p> <h2>SYNOPSIS</h2>
<pre><code>ferm options inputfile</code></pre><h2>DESCRIPTION</h2>
<p><b>ferm</b> is a frontend for <b>iptables</b>. It reads the rules from a structured configuration file and calls <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) to insert them into the running kernel.</p>
<p><b>ferm</b>'s goal is to make firewall rules easy to write and easy to read. It tries to reduce the tedious task of writing down rules, thus enabling the firewall administrator to spend more time on developing good rules than the proper implementation of the rule.</p>
<p>To achieve this, <b>ferm</b> uses a simple but powerful configuration language, which allows variables, functions, arrays, and blocks. It also allows you to include other files, allowing you to create libraries of commonly used structures and functions.</p>
<p><b>ferm</b>, pronounced &quot;firm&quot;, stands for &quot;For Easy Rule Making&quot;.</p> <h2>CAUTION</h2>
<p>This manual page does <i>not</i> intend to teach you how firewalling works and how to write good rules. There is already enough documentation on this topic.</p> <h2>INTRODUCTION</h2>
<p>Let's start with a simple example:</p>

<pre>    chain INPUT {
        proto tcp ACCEPT;
    }
</pre>
<p>This will add a rule to the predefined input chain, matching and accepting all TCP packets. Ok, let's make it more complicated:</p>

<pre>    chain (INPUT OUTPUT) {
        proto (udp tcp) ACCEPT;
    }
</pre>
<p>This will insert 4 rules, namely 2 in chain input, and 2 in chain output, matching and accepting both UDP and TCP packets. Normally you would type this:</p>

<pre>   iptables -A INPUT -p tcp -j ACCEPT
   iptables -A OUTPUT -p tcp -j ACCEPT
   iptables -A INPUT -p udp -j ACCEPT
   iptables -A OUTPUT -p udp -j ACCEPT
</pre>
<p>Note how much less typing we need to do? :-)</p>
<p>Basically, this is all there is to it, although you can make it quite more complex. Something to look at:</p>

<pre>   chain INPUT {
       policy ACCEPT;
       daddr 10.0.0.0/8 proto tcp dport ! ftp jump mychain sport :1023 TOS 4 settos 8 mark 2;
       daddr 10.0.0.0/8 proto tcp dport ftp REJECT;
   }
</pre>
<p>My point here is, that *you* need to make nice rules, keep them readable to you and others, and not make it into a mess.</p>
<p>It would aid the reader if the resulting firewall rules were placed here for reference. Also, you could include the nested version with better readability.</p>
<p>Try using comments to show what you are doing:</p>

<pre>    # this line enables transparent http-proxying for the internal network:
    proto tcp if eth0 daddr ! 192.168.0.0/255.255.255.0
        dport http REDIRECT to-ports 3128;
</pre>
<p>You will be thankful for it later!</p>

<pre>    chain INPUT {
        policy ACCEPT;
        interface (eth0 ppp0) {
            # deny access to notorious hackers, return here if no match
            # was found to resume normal firewalling
            jump badguys;
            protocol tcp jump fw_tcp;
            protocol udp jump fw_udp;
        }
    }
</pre>
<p>The more you nest, the better it looks. Make sure the order you specify is correct, you would not want to do this:</p>

<pre>    chain FORWARD {
        proto ! udp DROP;
        proto tcp dport ftp ACCEPT;
    }
</pre>
<p>because the second rule will never match. The best way is to first specify everything that is allowed, and then deny everything else. Look at the examples for more good snapshots. Most people do something like this:</p>

<pre>    proto tcp {
        dport (
            ssh http ftp
        ) ACCEPT;
        dport 1024:65535 ! syn ACCEPT;
        DROP;
    }
</pre> <h2>STRUCTURE OF A FIREWALL FILE</h2>
<p>The structure of a proper firewall file looks like simplified C-code. Only a few syntactic characters are used in ferm- configuration files. Besides these special characters, ferm uses 'keys' and 'values', think of them as options and parameters, or as variables and values, whatever.</p>
<p>With these words, you define the characteristics of your firewall. Every firewall consists of two things: First, look if network traffic matches certain conditions, and second, what to do with that traffic.</p>
<p>You may specify conditions that are valid for the kernel interface program you are using, probably <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8). For instance, in iptables, when you are trying to match TCP packets, you would say:</p>

<pre>    iptables --protocol tcp
</pre>
<p>In ferm, this will become:</p>

<pre>    protocol tcp;
</pre>
<p>Just typing this in ferm doesn't do anything, you need to tell ferm (actually, you need to tell <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) and the kernel) what to do with any traffic that matches this condition:</p>

<pre>    iptables --protocol tcp -j ACCEPT
</pre>
<p>Or, translated to <b>ferm</b>:</p>

<pre>    protocol tcp ACCEPT;
</pre>
<p>The <b>;</b> character is at the end of every ferm rule. Ferm ignores line breaks, meaning the above example is identical to the following:</p>

<pre>    protocol tcp
      ACCEPT;
</pre>
<p>Here's a list of the special characters:</p>
<dl> 
<dt><b>;</b></dt> 
<dd>This character finalizes a rule. <p>Separated by semicolons, you may write multiple rules in one line, although this decreases readability:</p>  <pre>    protocol tcp ACCEPT; protocol udp DROP;
    </pre> </dd> 
<dt><b>{}</b></dt> 
<dd>The nesting symbol defines a 'block' of rules. <p>The curly brackets contain any number of nested rules. All matches before the block are carried forward to these.</p> <p>The closing curly bracket finalizes the rule set. You should not write a ';' after that because that would be an empty rule.</p> <p>Example:</p>  <pre>    chain INPUT proto icmp {
        icmp-type echo-request ACCEPT;
        DROP;
    }
    </pre> <p>This block shows two rules inside a block, which will both be merged with anything in front of it so you will get two rules:</p>  <pre>    iptables -A INPUT -p icmp --icmp-type echo-request -j ACCEPT
    iptables -A INPUT -p icmp -j DROP
    </pre> <p>There can be multiple nesting levels:</p>  <pre>    chain INPUT {
        proto icmp {
            icmp-type echo-request ACCEPT;
            DROP;
        }
        daddr 172.16.0.0/12 REJECT;
    }
    </pre> <p>Note that the 'REJECT' rule is not affected by 'proto icmp', although there is no ';' after the closing curly brace. Translated to iptables:</p>  <pre>    iptables -A INPUT -p icmp --icmp-type echo-request -j ACCEPT
    iptables -A INPUT -p icmp -j DROP
    iptables -A INPUT -d 172.16.0.0/12 -j REJECT
    </pre> </dd> 
<dt><b>$</b></dt> 
<dd>Variable expansion. Replaces '$FOO' by the value of the variable. See the section <i>VARIABLES</i> for details.</dd> 
<dt><b>&amp;</b></dt> 
<dd>Function call. See the section <i>FUNCTIONS</i> for details.</dd> 
<dt><b>()</b></dt> 
<dd>The array symbol. Using the parentheses, you can define a 'list' of values that should be applied for the key to the left of it. <p>Example:</p>  <pre>    protocol ( tcp udp icmp )
    </pre> <p>this will result in three rules:</p>  <pre>    ... -p tcp ...
    ... -p udp ...
    ... -p icmp ...
    </pre> <p>Only values can be 'listed', so you cannot do something like this:</p>  <pre>    proto tcp ( ACCEPT LOG );
    </pre> <p>but you can do this:</p>  <pre>    chain (INPUT OUTPUT FORWARD) proto (icmp udp tcp) DROP;
    </pre> <p>(which will result in nine rules!)</p> <p>Values are separated by spaces. The array symbol is both left- and right-associative, in contrast with the nesting block, which is left-associative only.</p> </dd> 
<dt>&quot; # &quot;</dt> 
<dd>The comment symbol. Anything that follows this symbol up to the end of the line is ignored.</dd> 
<dt>`command`</dt> 
<dd>Execute the command in a shell, and insert the process output. See the section <i>backticks</i> for details.</dd> 
<dt>'string'</dt> 
<dd>Quote a string which may contain whitespaces, the dollar sign etc.  <pre>    LOG log-prefix ' hey, this is my log prefix!';
    </pre> </dd> 
<dt>&quot;string&quot;</dt> 
<dd>Quote a string (see above), but variable references with a dollar sign are evaluated:  <pre>    DNAT to &quot;$myhost:$myport&quot;;
    </pre> </dd>
</dl> <h3>Keywords</h3>
<p>In the previous section, we already introduced some basic keywords like &quot;chain&quot;, &quot;protocol&quot; and &quot;ACCEPT&quot;. Let's explore their nature.</p>
<p>There are three kinds of keywords:</p>
<ul> <li><b>location</b> keywords define where a rule will be created. Example: &quot;table&quot;, &quot;chain&quot;.</li> <li><b>match</b> keywords perform a test on all passing packets. The current rule is without effect if one (or more) of the matches does not pass. Example: &quot;proto&quot;, &quot;daddr&quot;. <p>Most matches are followed by a parameter: &quot;proto tcp&quot;, &quot;daddr 172.16.0.0/12&quot;.</p> </li> <li><b>target</b> keywords state what to do with a packet. Example: &quot;ACCEPT&quot;, &quot;REJECT&quot;, &quot;jump&quot;. <p>Some targets define more keywords to specify details: &quot;REJECT reject-with icmp-net-unreachable&quot;.</p> </li>
</ul>
<p>Every rule consists of a <b>location</b> and a <b>target</b>, plus any number of <b>matches</b>:</p>

<pre>    table filter                  # location
    proto tcp dport (http https)  # match
    ACCEPT;                       # target
</pre>
<p>Strictly speaking, there is a fourth kind: <b>ferm</b> keywords (which control ferm's internal behaviour), but they will be explained later.</p> <h3>Parameters</h3>
<p>Many keywords take parameters. These can be specified as literals, variable references or lists (arrays):</p>

<pre>    proto udp
    saddr $TRUSTED_HOSTS;
    proto tcp dport (http https ssh);
    LOG log-prefix &quot;funky wardriver alert: &quot;;
</pre>
<p>Some of them can be negated (lists cannot be negated):</p>

<pre>    proto !esp;
    proto udp dport !domain;
</pre>
<p>Keywords which take no parameters are negated by a prefixed '!':</p>

<pre>    proto tcp !syn;
</pre>
<p>Read <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) to see where the <b>!</b> can be used.</p> <h2>BASIC KEYWORDS</h2> <h3>Location keywords</h3>
<dl> 
<dt><b>domain [ip|ip6]</b></dt> 
<dd>Set the domain. &quot;ip&quot; means &quot;IPv4&quot; (iptables) and &quot;ip6&quot; is for IPv6 support, using &quot;ip6tables&quot;. The default is the one specified with <b>--domain</b> or &quot;ip&quot; if the option was not specified.</dd> 
<dt><b>table [filter|nat|mangle]</b></dt> 
<dd>Specifies which netfilter table this rule will be inserted into: &quot;filter&quot; (default), &quot;nat&quot; or &quot;mangle&quot;.</dd> 
<dt><b>chain [chain-name]</b></dt> 
<dd>Specifies the netfilter chain (within the current table) this rule will be inserted to. Common predefined chain names are &quot;INPUT&quot;, &quot;OUTPUT&quot;, &quot;FORWARD&quot;, &quot;PREROUTING&quot;, &quot;POSTROUTING&quot;, depending on the table. See the netfilter documentation for details. <p>If you specify a non-existing chain here, ferm will add the rule to a custom chain with that name.</p> </dd> 
<dt><b>policy [ACCEPT|DROP|..]</b></dt> 
<dd>Specifies the default policy for the current chain (built-in only). Can be one of the built-in targets (ACCEPT, DROP, REJECT, ...). A packet that matches no rules in a chain will be treated as specified by the policy. <p>To avoid ambiguity, always specify the policies of all predefined chains explicitly.</p> </dd> 
<dt><b>@subchain</b><b> [&quot;CHAIN-NAME&quot;] { ... }</b></dt> 
<dd>Works like the normal block operators (i.e. without the <i>@subchain</i><i></i> keyword), except that <b>ferm</b> moves rules within the curly braces into a new custom chain. The name for this chain is chosen automatically by ferm. <p>In many cases, this is faster than just a block, because the kernel may skip a huge block of rules when a precondition is false. Imagine the following example:</p>  <pre> table filter chain INPUT {
     saddr (1.2.3.4 2.3.4.5 3.4.5.6 4.5.6.7 5.6.7.8) {
         proto tcp dport (http https ssh) ACCEPT;
         proto udp dport domain ACCEPT;
     }
 }
    </pre> <p>This generates 20 rules. When a packet arrives which does not pass the <b>saddr</b> match, it nonetheless checks all 20 rules. With <b>@subchain</b><b></b>, this check is done once, resulting in faster network filtering and less CPU load:</p>  <pre> table filter chain INPUT {
     saddr (1.2.3.4 2.3.4.5 3.4.5.6 4.5.6.7 5.6.7.8) @subchain {
         proto tcp dport (http https ssh) ACCEPT;
         proto udp dport domain ACCEPT;
     }
 }
    </pre> <p>Optionally, you may define the name of the sub chain:</p>  <pre> saddr (1.2.3.4 2.3.4.5 3.4.5.6) @subchain &quot;foobar&quot; {
     proto tcp dport (http https ssh) ACCEPT;
     proto udp dport domain ACCEPT;
 }
    </pre> <p>The name can either be a quoted string literal, or an expanded ferm expression such as @cat(&quot;interface_&quot;, $iface) or @substr($var,0,20).</p> <p>You can achieve the same by explicitly declaring a custom chain, but you may feel that using <b>@subchain</b><b></b> requires less typing.</p> </dd> 
<dt><b>@gotosubchain</b><b> [&quot;CHAIN-NAME&quot;] { ... }</b></dt> 
<dd>Works like <b>@subchain</b><b></b> except that instead of using <b>jump</b> target it uses <b>goto</b> target. See discussion below for the difference between these two targets.</dd> 
<dt><b>@preserve</b><b></b></dt> 
<dd>Preserve existing rules of the current chain:  <pre> chain (foo bar) @preserve;
    </pre> <p>With this option, <b>ferm</b> loads the previous rule set using <b>iptables-save</b>, extracts all &quot;preserved&quot; chains and inserts their data into the output.</p> <p>&quot;Preserved&quot; chains must not be modified with <b>ferm</b>: no rules and no policies.</p> <p>If the chain name starts and ends with a slash, <b>ferm</b> will interpret it as as Perl regular expression and preserve all matching chains. For example, the following preserves all chains with the prefix KUBE-SEP-:</p>  <pre> chain &quot;/^KUBE-SEP-.*/&quot; @preserve;
    </pre> </dd>
</dl> <h3>Basic iptables match keywords</h3>
<dl> 
<dt><b>interface [interface-name]</b></dt> 
<dd>Define the interface name, your outside network card, like eth0, or dialup like ppp1, or whatever device you want to match for passing packets. It is equivalent to the &quot;-i&quot; switch in <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8).</dd> 
<dt><b>outerface [interface-name]</b></dt> 
<dd>Same as interface, only for matching the outgoing interface for a packet, as in <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8).</dd> 
<dt><b>protocol [protocol-name|protocol-number]</b></dt> 
<dd>Currently supported by the kernel are TCP, UDP and ICMP, or their respective numbers. <p>Instead of <b>protocol</b>, you can also use the shortcut <b>proto</b>.</p> </dd> 
<dt><b>saddr|daddr [address-spec]</b></dt> 
<dd>Matches on packets originating from the specified address (saddr) or targeted at the address (daddr). <p>Examples:</p>  <pre>    saddr 192.168.0.0/24 ACCEPT; # (identical to the next one:)
    saddr 192.168.0.0/255.255.255.0 ACCEPT;
    daddr my.domain.com ACCEPT;
    </pre> </dd> 
<dt><b>fragment</b></dt> 
<dd>Specify that only fragmented IP packets should be matched. When packets are larger than the maximum packet size your system can handle (called Maximum Transmission Unit or MTU) they will be chopped into bits and sent one by one as single packets. See <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8) if you want to find the MTU for your system (the default is usually 1500 bytes). <p>Fragments are frequently used in DOS attacks because there is no way of finding out the origin of a fragment packet.</p> </dd> 
<dt><b>sport|dport [port-spec]</b></dt> 
<dd>Matches on packets on the specified TCP or UDP port. &quot;sport&quot; matches the source port, and dport matches the destination port. <p>This match can be used only after you specified &quot;protocol tcp&quot; or &quot;protocol udp&quot; because only these two protocols actually have ports.</p> <p>And some examples of valid ports/ranges:</p>  <pre>    dport 80 ACCEPT;
    dport http ACCEPT;
    dport ssh:http ACCEPT;
    dport 0:1023 ACCEPT; # equivalent to :1023
    dport 1023:65535 ACCEPT;
    </pre> </dd> 
<dt><b>syn</b></dt> 
<dd>Specify that the SYN flag in a TCP package should be matched, which are used to build new TCP connections. You can identify incoming connections with this, and decide whether you want to allow it or not. Packets that do not have this flag are probably from an already established connection, so it's considered reasonably safe to let these through.</dd> 
<dt><b>module [module-name]</b></dt> 
<dd>Load an iptables module. Most modules provide more match keywords. We'll get to that later. <p>Instead of <b>module</b>, you can also use the shortcut <b>mod</b>.</p> </dd>
</dl> <h3>Basic target keywords</h3>
<dl> 
<dt><b>jump [custom-chain-name]</b></dt> 
<dd>Jumps to a custom chain. If no rule in the custom chain matched, netfilter returns to the next rule in the previous chain.</dd> 
<dt><b>goto [custom-chain-name]</b></dt> 
<dd>Go to a custom chain. Unlike the <b>jump</b> option, <b>RETURN</b> will not continue processing in this chain but instead in the chain that called us via <b>jump</b>.</dd> 
<dt><b>ACCEPT</b></dt> 
<dd>Accepts matching packets.</dd> 
<dt><b>DROP</b></dt> 
<dd>Drop matching packets without further notice.</dd> 
<dt><b>REJECT</b></dt> 
<dd>Rejects matching packets, i.e. send an ICMP packet to the sender, which is port-unreachable by default. You may specify another ICMP type.  <pre>    REJECT; # default to icmp-port-unreachable
    REJECT reject-with icmp-net-unreachable;
    </pre> <p>Type &quot;iptables -j REJECT -h&quot; for details.</p> </dd> 
<dt><b>RETURN</b></dt> 
<dd>Finish the current chain and return to the calling chain (if &quot;jump [custom-chain-name]&quot; was used).</dd> 
<dt><b>NOP</b></dt> 
<dd>No action at all.</dd>
</dl> <h2>ADDITIONAL KEYWORDS</h2>
<p>Netfilter is modular. Modules may provide additional targets and match keywords. The list of netfilter modules is constantly growing, and ferm tries to keep up with supporting them all. This chapter describes modules which are currently supported.</p> <h3>iptables match modules</h3>
<dl> 
<dt><b>account</b></dt> 
<dd>Account traffic for all hosts in defined network/netmask. This is one of the match modules which behave like a target, i.e. you will mostly have to use the <b>NOP</b> target.  <pre>    mod account aname mynetwork aaddr 192.168.1.0/24 ashort NOP;
    </pre> </dd> 
<dt><b>addrtype</b></dt> 
<dd>Check the address type; either source address or destination address.  <pre>    mod addrtype src-type BROADCAST;
    mod addrtype dst-type LOCAL;
    </pre> <p>Type &quot;iptables -m addrtype -h&quot; for details.</p> </dd> 
<dt><b>ah</b></dt> 
<dd>Checks the SPI header in an AH packet.  <pre>    mod ah ahspi 0x101;
    mod ah ahspi ! 0x200:0x2ff;
    </pre> <p>Additional arguments for IPv6:</p>  <pre>    mod ah ahlen 32 ACCEPT;
    mod ah ahlen !32 ACCEPT;
    mod ah ahres ACCEPT;
    </pre> </dd> 
<dt><b>bpf</b></dt> 
<dd>Match using Linux Socket Filter.  <pre>    mod bpf bytecode &quot;4,48 0 0 9,21 0 1 6,6 0 0 1,6 0 0 0&quot;;
    </pre> </dd> 
<dt><b>cgroup</b></dt> 
<dd>Match using cgroupsv2 hierarchy or legacy net_cls cgroup.  <pre>    mod cgroup path ! example/path ACCEPT;
    </pre> <p>The path is relative to the root of the cgroupsv2 hierarchy and is compared against the initial portion of a process' path in the hierarchy.</p>  <pre>    mod cgroup cgroup 10:10 DROP;
    mod cgroup cgroup 1048592 DROP;
    </pre> <p>Matches against the value of &quot;net_cls.classid&quot; set on the process' legacy net_cls cgroup. The class may be specified as a hexadecimal major:minor pair (see <b><a href="/docs/linux/man/8-tc/">tc</a></b>(8)), or as a decimal, so those two rules are equivalent.</p> </dd> 
<dt><b>comment</b></dt> 
<dd>Adds a comment of up to 256 characters to a rule, without an effect. Note that unlike ferm comments ('#'), this one will show up in &quot;iptables -L&quot;.  <pre>    mod comment comment &quot;This is my comment.&quot; ACCEPT;
    </pre> <p>The &quot;mod comment&quot; can be omitted, because ferm inserts it automatically.</p> </dd> 
<dt><b>condition</b></dt> 
<dd>Matches if a value in /proc/net/ipt_condition/NAME is 1 (path is /proc/net/ip6t_condition/NAME for the ip6 domain).  <pre>    mod condition condition (abc def) ACCEPT;
    mod condition condition !foo ACCEPT;
    </pre> </dd> 
<dt><b>connbytes</b></dt> 
<dd>Match by how many bytes or packets a connection (or one of the two flows constituting the connection) have transferred so far, or by average bytes per packet.  <pre>    mod connbytes connbytes 65536: connbytes-dir both connbytes-mode bytes ACCEPT;
    mod connbytes connbytes !1024:2048 connbytes-dir reply connbytes-mode packets ACCEPT;
    </pre> <p>Valid values for <i>connbytes-dir</i>: <i>original</i>, <i>reply</i>, <i>both</i>; for <i>connbytes-mode</i>: <i>packets</i>, <i>bytes</i>, <i>avgpkt</i>.</p> </dd> 
<dt><b>connlabel</b></dt> 
<dd>Module matches or adds connlabels to a connection.  <pre>    mod connlabel label &quot;name&quot;;
    mod connlabel label &quot;name&quot; set;
    </pre> </dd> 
<dt><b>connlimit</b></dt> 
<dd>Allows you to restrict the number of parallel TCP connections to a server per client IP address (or address block).  <pre>    mod connlimit connlimit-above 4 REJECT;
    mod connlimit connlimit-above !4 ACCEPT;
    mod connlimit connlimit-above 4 connlimit-mask 24 REJECT;
    mod connlimit connlimit-upto 4 connlimit-saddr REJECT;
    mod connlimit connlimit-above 4 connlimit-daddr REJECT;
    </pre> </dd> 
<dt><b>connmark</b></dt> 
<dd>Check the mark field associated with the connection, set by the CONNMARK target.  <pre>    mod connmark mark 64;
    mod connmark mark 6/7;
    </pre> </dd> 
<dt><b>conntrack</b></dt> 
<dd>Check connection tracking information.  <pre>    mod conntrack ctstate (ESTABLISHED RELATED);
    mod conntrack ctproto tcp;
    mod conntrack ctorigsrc 192.168.0.2;
    mod conntrack ctorigdst 1.2.3.0/24;
    mod conntrack ctorigsrcport 67;
    mod conntrack ctorigdstport 22;
    mod conntrack ctreplsrc 2.3.4.5;
    mod conntrack ctrepldst ! 3.4.5.6;
    mod conntrack ctstatus ASSURED;
    mod conntrack ctexpire 60;
    mod conntrack ctexpire 180:240;
    </pre> <p>Type &quot;iptables -m conntrack -h&quot; for details.</p> </dd> 
<dt><b>cpu</b></dt> 
<dd>Match CPU handling this packet.  <pre>    mod cpu cpu 0;
    </pre> </dd> 
<dt><b>dccp</b></dt> 
<dd>Check DCCP (Datagram Congestion Control Protocol) specific attributes. This module is automatically loaded when you use &quot;protocol dccp&quot;.  <pre>    proto dccp sport 1234 dport 2345 ACCEPT;
    proto dccp dccp-types (SYNCACK ACK) ACCEPT;
    proto dccp dccp-types !REQUEST DROP;
    proto dccp dccp-option 2 ACCEPT;
    </pre> </dd> 
<dt><b>dscp</b></dt> 
<dd>Match the 6-bit DSCP field within the TOS field.  <pre>    mod dscp dscp 11;
    mod dscp dscp-class AF41;
    </pre> </dd> 
<dt><b>dst</b></dt> 
<dd>Match the parameters in Destination Options header (IPv6).  <pre>    mod dst dst-len 10;
    mod dst dst-opts (type1 type2 ...);
    </pre> </dd> 
<dt><b>ecn</b></dt> 
<dd>Match the ECN bits of an IPv4 TCP header.  <pre>    mod ecn ecn-tcp-cwr;
    mod ecn ecn-tcp-ece;
    mod ecn ecn-ip-ect 2;
    </pre> <p>Type &quot;iptables -m ecn -h&quot; for details.</p> </dd> 
<dt><b>esp</b></dt> 
<dd>Checks the SPI header in an ESP packet.  <pre>    mod esp espspi 0x101;
    mod esp espspi ! 0x200:0x2ff;
    </pre> </dd> 
<dt><b>eui64</b></dt> 
<dd>&quot;This module matches the EUI-64 part of a stateless autoconfigured IPv6 address. It compares the EUI-64 derived from the source MAC address in Ethernet frame with the lower 64 bits of the IPv6 source address. But &quot;Universal/Local&quot; bit is not compared. This module doesn't match other link layer frame, and is only valid in the PREROUTING, INPUT and FORWARD chains.&quot;  <pre>    mod eui64 ACCEPT;
    </pre> </dd> 
<dt><b>fuzzy</b></dt> 
<dd>&quot;This module matches a rate limit based on a fuzzy logic controller [FLC].&quot;  <pre>    mod fuzzy lower-limit 10 upper-limit 20 ACCEPT;
    </pre> </dd> 
<dt><b>geoip</b></dt> 
<dd>Matches packets based on their geological location. (Needs an installed GeoDB.)  <pre>    mod geoip src-cc &quot;CN,VN,KR,BH,BR,AR,TR,IN,HK&quot; REJECT;
    mod geoip dst-cc &quot;DE,FR,CH,AT&quot; ACCEPT;
    </pre> </dd> 
<dt><b>hbh</b></dt> 
<dd>Matches the Hop-by-Hop Options header (ip6).  <pre>    mod hbh hbh-len 8 ACCEPT;
    mod hbh hbh-len !8 ACCEPT;
    mod hbh hbh-opts (1:4 2:8) ACCEPT;
    </pre> </dd> 
<dt><b>hl</b></dt> 
<dd>Matches the Hop Limit field (ip6).  <pre>    mod hl hl-eq (8 10) ACCEPT;
    mod hl hl-eq !5 ACCEPT;
    mod hl hl-gt 15 ACCEPT;
    mod hl hl-lt 2 ACCEPT;
    </pre> </dd> 
<dt><b>helper</b></dt> 
<dd>Checks which conntrack helper module tracks this connection. The port may be specified with &quot;-portnr&quot;.  <pre>    mod helper helper irc ACCEPT;
    mod helper helper ftp-21 ACCEPT;
    </pre> </dd> 
<dt><b>icmp</b></dt> 
<dd>Check ICMP specific attributes. This module is automatically loaded when you use &quot;protocol icmp&quot;.  <pre>    proto icmp icmp-type echo-request ACCEPT;
    </pre> <p>This option can also be used in be <i>ip6</i> domain, although this is called <b>icmpv6</b> in <i>ip6tables</i>.</p> <p>Use &quot;iptables -p icmp &quot;-h&quot;&quot; to obtain a list of valid ICMP types.</p> </dd> 
<dt><b>iprange</b></dt> 
<dd>Match a range of IPv4 addresses.  <pre>    mod iprange src-range 192.168.2.0-192.168.3.255;
    mod iprange dst-range ! 192.168.6.0-192.168.6.255;
    </pre> </dd> 
<dt><b>ipv4options</b></dt> 
<dd>Match on IPv4 header options like source routing, record route, timestamp and router-alert.  <pre>    mod ipv4options ssrr ACCEPT;
    mod ipv4options lsrr ACCEPT;
    mod ipv4options no-srr ACCEPT;
    mod ipv4options !rr ACCEPT;
    mod ipv4options !ts ACCEPT;
    mod ipv4options !ra ACCEPT;
    mod ipv4options !any-opt ACCEPT;
    </pre> </dd> 
<dt><b>ipv6header</b></dt> 
<dd>Matches the IPv6 extension header (ip6).  <pre>    mod ipv6header header !(hop frag) ACCEPT;
    mod ipv6header header (auth dst) ACCEPT;
    </pre> </dd> 
<dt><b>hashlimit</b></dt> 
<dd>Similar to 'mod limit', but adds the ability to add per-destination or per-port limits managed in a hash table.  <pre>    mod hashlimit  hashlimit 10/minute  hashlimit-burst 30/minute
      hashlimit-mode dstip  hashlimit-name foobar  ACCEPT;
    </pre> <p>Possible values for hashlimit-mode: dstip dstport srcip srcport (or a list with more than one of these).</p> <p>There are more possible settings, type &quot;iptables -m hashlimit -h&quot; for documentation.</p> </dd> 
<dt><b>ipvs</b></dt> 
<dd>Match IPVS connection properties.  <pre>    mod ipvs ipvs ACCEPT; # packet belongs to an IPVS connection
    mod ipvs vproto tcp ACCEPT; # VIP protocol to match; by number or name, e.g. &quot;tcp
    mod ipvs vaddr 1.2.3.4/24 ACCEPT; # VIP address to match
    mod ipvs vport http ACCEPT; # VIP port to match
    mod ipvs vdir ORIGINAL ACCEPT; # flow direction of packet
    mod ipvs vmethod GATE ACCEPT; # IPVS forwarding method used
    mod ipvs vportctl 80; # VIP port of the controlling connection to match
    </pre> </dd> 
<dt><b>length</b></dt> 
<dd>Check the package length.  <pre>    mod length length 128; # exactly 128 bytes
    mod length length 512:768; # range
    mod length length ! 256; # negated
    </pre> </dd> 
<dt><b>limit</b></dt> 
<dd>Limits the packet rate.  <pre>    mod limit limit 1/second;
    mod limit limit 15/minute limit-burst 10;
    </pre> <p>Type &quot;iptables -m limit -h&quot; for details.</p> </dd> 
<dt><b>mac</b></dt> 
<dd>Match the source MAC address.  <pre>    mod mac mac-source 01:23:45:67:89;
    </pre> </dd> 
<dt><b>mark</b></dt> 
<dd>Matches packets based on their netfilter mark field. This may be a 32 bit integer between 0 and 4294967295.  <pre>    mod mark mark 42;
    </pre> </dd> 
<dt><b>mh</b></dt> 
<dd>Matches the mobility header (domain <i>ip6</i>).  <pre>    proto mh mh-type binding-update ACCEPT;
    </pre> </dd> 
<dt><b>multiport</b></dt> 
<dd>Match a set of source or destination ports (UDP and TCP only).  <pre>    mod multiport source-ports (https ftp);
    mod multiport destination-ports (mysql domain);
    </pre> <p>This rule has a big advantage over &quot;dport&quot; and &quot;sport&quot;: it generates only one rule for up to 15 ports instead of one rule for every port.</p> <p>As a shortcut, you can use &quot;sports&quot; and &quot;dports&quot; (without &quot;mod multiport&quot;):</p>  <pre>    sports (https ftp);
    dports (mysql domain);
    </pre> </dd> 
<dt><b>nfacct</b></dt> 
<dd>Add packet accounting (bytes + packets). See also the user space tool &quot;nfacct&quot;.  <pre>    mod nfacct nfacct-name my-nfacct-object;
    </pre> </dd> 
<dt><b>nth</b></dt> 
<dd>Match every 'n'th packet.  <pre>    mod nth every 3;
    mod nth counter 5 every 2;
    mod nth start 2 every 3;
    mod nth start 5 packet 2 every 6;
    </pre> <p>Type &quot;iptables -m nth -h&quot; for details.</p> </dd> 
<dt><b>osf</b></dt> 
<dd>Match packets depending on the operating system of the sender.  <pre>    mod osf genre Linux;
    mod osf ! genre FreeBSD ttl 1 log 1;
    </pre> <p>Type &quot;iptables -m osf -h&quot; for details.</p> </dd> 
<dt><b>owner</b></dt> 
<dd>Check information about the packet creator, namely user id, group id, process id, session id and command name.  <pre>    mod owner uid-owner 0;
    mod owner gid-owner 1000;
    mod owner pid-owner 5432;
    mod owner sid-owner 6543;
    mod owner cmd-owner &quot;sendmail&quot;;
    </pre> <p>(&quot;cmd-owner&quot;, &quot;pid-owner&quot; and &quot;sid-owner&quot; require special kernel patches not included in the vanilla Linux kernel)</p> </dd> 
<dt><b>physdev</b></dt> 
<dd>Matches the physical device on which a packet entered or is about to leave the machine. This is useful for bridged interfaces.  <pre>    mod physdev physdev-in ppp1;
    mod physdev physdev-out eth2;
    mod physdev physdev-is-in;
    mod physdev physdev-is-out;
    mod physdev physdev-is-bridged;
    </pre> </dd> 
<dt><b>pkttype</b></dt> 
<dd>Check the link-layer packet type.  <pre>    mod pkttype pkt-type unicast;
    mod pkttype pkt-type broadcast;
    mod pkttype pkt-type multicast;
    </pre> </dd> 
<dt><b>policy</b></dt> 
<dd>Matches the IPsec policy being applied to this packet.  <pre>    mod policy dir out pol ipsec ACCEPT;
    mod policy strict reqid 23 spi 0x10 proto ah ACCEPT;
    mod policy mode tunnel tunnel-src 192.168.1.2 ACCEPT;
    mod policy mode tunnel tunnel-dst 192.168.2.1 ACCEPT;
    mod policy strict next reqid 24 spi 0x11 ACCEPT;
    </pre> <p>Note that the keyword <i>proto</i> is also used as a shorthand version of <i>protocol</i> (built-in match module). You can fix this conflict by always using the long keyword <i>protocol</i>.</p> </dd> 
<dt><b>psd</b></dt> 
<dd>Detect TCP/UDP port scans.  <pre>    mod psd psd-weight-threshold 21 psd-delay-threshold 300
      psd-lo-ports-weight 3 psd-hi-ports-weight 1 DROP;
    </pre> </dd> 
<dt><b>quota</b></dt> 
<dd>Implements network quotas by decrementing a byte counter with each packet.  <pre>    mod quota quota 65536 ACCEPT;
    </pre> </dd> 
<dt><b>random</b></dt> 
<dd>Match a random percentage of all packets.  <pre>    mod random average 70;
    </pre> </dd> 
<dt><b>realm</b></dt> 
<dd>Match the routing realm. Useful in environments using BGP.  <pre>    mod realm realm 3;
    </pre> </dd> 
<dt><b>recent</b></dt> 
<dd>Temporarily mark source IP addresses.  <pre>    mod recent set;
    mod recent rcheck seconds 60;
    mod recent set rsource name &quot;badguy&quot;;
    mod recent set rdest;
    mod recent rcheck rsource name &quot;badguy&quot; seconds 60;
    mod recent update seconds 120 hitcount 3 rttl;
    mod recent mask 255.255.255.0 reap;
    </pre> <p>This netfilter module has a design flaw: although it is implemented as a match module, it has target-like behaviour when using the &quot;set&quot; keyword.</p> <p>&lt;http://snowman.net/projects/ipt_recent/&gt;</p> </dd> 
<dt><b>rpfilter</b></dt> 
<dd>Checks a reply to the packet would be sent via the same interface it arrived on. Packets from the loopback interface are always permitted.  <pre>    mod rpfilter proto tcp loose RETURN;
    mod rpfilter validmark accept-local RETURN;
    mod rpfilter invert DROP;
    </pre> <p>This netfilter module is the preferred way to perform reverse path filtering for IPv6, and a powerful alternative to checks controlled by sysctl <i>net.ipv4.conf.*.rp_filter</i>.</p> </dd> 
<dt><b>rt</b></dt> 
<dd>Match the IPv6 routing header (ip6 only).  <pre>    mod rt rt-type 2 rt-len 20 ACCEPT;
    mod rt rt-type !2 rt-len !20 ACCEPT;
    mod rt rt-segsleft 2:3 ACCEPT;
    mod rt rt-segsleft !4:5 ACCEPT;
    mod rt rt-0-res rt-0-addrs (::1 ::2) rt-0-not-strict ACCEPT;
    </pre> </dd> 
<dt><b>sctp</b></dt> 
<dd>Check SCTP (Stream Control Transmission Protocol) specific attributes. This module is automatically loaded when you use &quot;protocol sctp&quot;.  <pre>    proto sctp sport 1234 dport 2345 ACCEPT;
    proto sctp chunk-types only DATA:Be ACCEPT;
    proto sctp chunk-types any (INIT INIT_ACK) ACCEPT;
    proto sctp chunk-types !all (HEARTBEAT) ACCEPT;
    </pre> <p>Use &quot;iptables -p sctp &quot;-h&quot;&quot; to obtain a list of valid chunk types.</p> </dd> 
<dt><b>set</b></dt> 
<dd>Checks the source or destination IP/Port/MAC against a set.  <pre>    mod set set badguys src DROP;
    </pre> <p>See &lt;http://ipset.netfilter.org/&gt; for more information.</p> </dd> 
<dt><b>state</b></dt> 
<dd>Checks the connection tracking state.  <pre>    mod state state INVALID DROP;
    mod state state (ESTABLISHED RELATED) ACCEPT;
    </pre> <p>Type &quot;iptables -m state -h&quot; for details.</p> </dd> 
<dt><b>statistic</b></dt> 
<dd>Successor of <b>nth</b> and <b>random</b>, currently undocumented in the <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) man page.  <pre>    mod statistic mode random probability 0.8 ACCEPT;
    mod statistic mode nth every 5 packet 0 DROP;
    </pre> </dd> 
<dt><b>string</b></dt> 
<dd>Matches a string.  <pre>    mod string string &quot;foo bar&quot; ACCEPT;
    mod string algo kmp from 64 to 128 hex-string &quot;deadbeef&quot; ACCEPT;
    </pre> </dd> 
<dt><b>tcp</b></dt> 
<dd>Checks TCP specific attributes. This module is automatically loaded when you use &quot;protocol tcp&quot;.  <pre>    proto tcp sport 1234;
    proto tcp dport 2345;
    proto tcp tcp-flags (SYN ACK) SYN;
    proto tcp tcp-flags ! (SYN ACK) SYN;
    proto tcp tcp-flags ALL (RST ACK);
    proto tcp syn;
    proto tcp tcp-option 2;
    proto tcp mss 512;
    </pre> <p>Type &quot;iptables -p tcp -h&quot; for details.</p> </dd> 
<dt><b>tcpmss</b></dt> 
<dd>Check the TCP MSS field of a SYN or SYN/ACK packet.  <pre>    mod tcpmss mss 123 ACCEPT;
    mod tcpmss mss 234:567 ACCEPT;
    </pre> </dd> 
<dt><b>time</b></dt> 
<dd>Check if the time a packet arrives is in the given range.  <pre>    mod time timestart 12:00;
    mod time timestop 13:30;
    mod time timestart 22:00 timestop 07:00 contiguous;
    mod time days (Mon Wed Fri);
    mod time datestart 2005:01:01;
    mod time datestart 2005:01:01:23:59:59;
    mod time datestop 2005:04:01;
    mod time monthday (30 31);
    mod time weekdays (Wed Thu);
    mod time timestart 12:00;
    mod time timestart 12:00 kerneltz;
    </pre> <p>Type &quot;iptables -m time -h&quot; for details.</p> </dd> 
<dt><b>tos</b></dt> 
<dd>Matches a packet on the specified TOS-value.  <pre>    mod tos tos Minimize-Cost ACCEPT;
    mod tos tos !Normal-Service ACCEPT;
    </pre> <p>Type &quot;iptables -m tos -h&quot; for details.</p> </dd> 
<dt><b>ttl</b></dt> 
<dd>Matches the TTL (time to live) field in the IP header.  <pre>    mod ttl ttl-eq 12; # ttl equals
    mod ttl ttl-gt 10; # ttl greater than
    mod ttl ttl-lt 16; # ttl less than
    </pre> </dd> 
<dt><b>u32</b></dt> 
<dd>Compares raw data from the packet. You can specify more than one filter in a ferm list; these are not expanded into multiple rules.  <pre>    mod u32 u32 '6&amp;0xFF=1' ACCEPT;
    mod u32 u32 ('27&amp;0x8f=7' '31=0x527c4833') DROP;
    </pre> </dd> 
<dt><b>unclean</b></dt> 
<dd>Matches packets which seem malformed or unusual. This match has no further parameters.</dd>
</dl> <h3>iptables target modules</h3>
<p>The following additional targets are available in ferm, provided that you enabled them in your kernel:</p>
<dl> 
<dt><b>CHECKSUM</b></dt> 
<dd>Compute packet checksum.  <pre>    CHECKSUM checksum-fill;
    </pre> </dd> 
<dt><b>CLASSIFY</b></dt> 
<dd>Set the CBQ class.  <pre>    CLASSIFY set-class 3:50;
    </pre> </dd> 
<dt><b>CLUSTERIP</b></dt> 
<dd>Configure a simple cluster of nodes that share a certain IP and MAC address. Connections are statically distributed between the nodes.  <pre>    CLUSTERIP new hashmode sourceip clustermac 00:12:34:45:67:89
      total-nodes 4 local-node 2 hash-init 12345;
    </pre> </dd> 
<dt><b>CONNMARK</b></dt> 
<dd>Sets the netfilter mark value associated with a connection.  <pre>    CONNMARK set-xmark 42/0xff;
    CONNMARK set-mark 42;
    CONNMARK save-mark;
    CONNMARK restore-mark;
    CONNMARK save-mark nfmask 0xff ctmask 0xff;
    CONNMARK save-mark mask 0x7fff;
    CONNMARK restore-mark mask 0x8000;
    CONNMARK and-mark 0x7;
    CONNMARK or-mark 0x4;
    CONNMARK xor-mark 0x7;
    CONNMARK and-mark 0x7;
    </pre> </dd> 
<dt><b>CONNSECMARK</b></dt> 
<dd>This module copies security markings from packets to connections (if unlabeled), and from connections back to packets (also only if unlabeled). Typically used in conjunction with SECMARK, it is only valid in the mangle table.  <pre>    CONNSECMARK save;
    CONNSECMARK restore;
    </pre> </dd> 
<dt><b>CT</b></dt> 
<dd>Set connection tracking parameters.  <pre>    CT notrack;
    CT helper ftp;
    CT ctevents new,related;
    CT expevents new;
    CT zone 1;
    CT zone mark;
    CT zone-orig mark;
    CT zone-reply mark;
    CT timeout 180;
    </pre> </dd> 
<dt><b>DNAT to [ip-address|ip-range|ip-port-range]</b></dt> 
<dd>Change the destination address of the packet.  <pre>    DNAT to 10.0.0.4;
    DNAT to 10.0.0.4:80;
    DNAT to 10.0.0.4:1024-2048;
    DNAT to 10.0.1.1-10.0.1.20;
    </pre> </dd> 
<dt><b>DNPT</b></dt> 
<dd>Provides stateless destination IPv6-to-IPv6 Network Prefix Translation.  <pre>    DNPT src-pfx 2001:42::/16 dst-pfx 2002:42::/16;
    </pre> </dd> 
<dt><b>ECN</b></dt> 
<dd>This target allows one to selectively work around known ECN blackholes. It can only be used in the mangle table.  <pre>    ECN ecn-tcp-remove;
    </pre> </dd> 
<dt><b>HL</b></dt> 
<dd>Modify the IPv6 Hop Limit field (ip6/mangle only).  <pre>    HL hl-set 5;
    HL hl-dec 2;
    HL hl-inc 1;
    </pre> </dd> 
<dt><b>HMARK</b></dt> 
<dd>Like MARK, i.e. set the fwmark, but the mark is calculated from hashing packet selector at choice.  <pre>    HMARK hmark-tuple &quot;src&quot; hmark-mod &quot;1&quot; hmark-offset &quot;1&quot;
      hmark-src-prefix 192.168.1.0/24 hmark-dst-prefix 192.168.2.0/24
      hmark-sport-mask 0x1234 hmark-dport-mask 0x2345
      hmark-spi-mask 0xdeadbeef hmark-proto-mask 0x42 hmark-rnd 0xcoffee;
    </pre> </dd> 
<dt><b>IDLETIMER</b></dt> 
<dd>This target can be used to identify when interfaces have been idle for a certain period of time.  <pre>    IDLETIMER timeout 60 label &quot;foo&quot;;
    </pre> </dd> 
<dt><b>IPV4OPTSSTRIP</b></dt> 
<dd>Strip all the IP options from a packet. This module does not take any options.  <pre>    IPV4OPTSSTRIP;
    </pre> </dd> 
<dt><b>JOOL</b></dt> 
<dd>Hands off packets for stateful NAT64 translation via JOOL. Target requires JOOL to be installed on the system and the jool kernel module to be loaded.  <pre>    JOOL instance &quot;foo&quot;;
    </pre> </dd> 
<dt><b>JOOL_SIIT</b></dt> 
<dd>Hands off packets for Stateless IP/ICMP Translation (SIIT) via JOOL. Target requires JOOL to be installed on the system and the jool_siit kernel module to be loaded.  <pre>    JOOL_SIIT instance &quot;foo&quot;;
    </pre> </dd> 
<dt><b>LED</b></dt> 
<dd>This creates an LED-trigger that can then be attached to system indicator lights, to blink or illuminate them when certain packets pass through the system.  <pre>    LED led-trigger-id &quot;foo&quot; led-delay 100 led-always-blink;
    </pre> </dd> 
<dt><b>LOG</b></dt> 
<dd>Log all packets that match this rule in the kernel log. Be careful with log flooding. Note that this is a &quot;non-terminating target&quot;, i.e. rule traversal continues at the next rule.  <pre>    LOG log-level warning log-prefix &quot;Look at this: &quot;;
    LOG log-tcp-sequence log-tcp-options;
    LOG log-ip-options;
    </pre> </dd> 
<dt><b>MARK</b></dt> 
<dd>Sets the netfilter mark field for the packet (a 32-bit integer between 0 and 4294967295):  <pre>    MARK set-mark 42;
    MARK set-xmark 7/3;
    MARK and-mark 31;
    MARK or-mark 1;
    MARK xor-mark 12;
    </pre> </dd> 
<dt><b>MASQUERADE</b></dt> 
<dd>Masquerades matching packets. Optionally followed by a port or port-range for iptables. Specify as &quot;123&quot;, &quot;123-456&quot; or &quot;123:456&quot;. The port range parameter specifies what local ports masqueraded connections should originate from.  <pre>    MASQUERADE;
    MASQUERADE to-ports 1234:2345;
    MASQUERADE to-ports 1234:2345 random;
    MASQUERADE to-ports 1234:2345 random-fully;
    </pre> </dd> 
<dt><b>MIRROR</b></dt> 
<dd>Experimental demonstration target which inverts the source and destination fields in the IP header.  <pre>    MIRROR;
    </pre> </dd> 
<dt><b>NETMAP</b></dt> 
<dd>Map a whole network onto another network in the <b>nat</b> table.  <pre>    NETMAP to 192.168.2.0/24;
    </pre> </dd> 
<dt><b>NOTRACK</b></dt> 
<dd>Disable connection tracking for all packets matching that rule.  <pre>    proto tcp dport (135:139 445) NOTRACK;
    </pre> </dd> 
<dt><b>RATEEST</b></dt> 
<dd> <pre>    RATEEST rateest-name &quot;foo&quot; rateest-interval 60s rateest-ewmalog 100;
    proto tcp dport (135:139 445) NOTRACK;
    </pre> </dd> 
<dt><b>NFLOG</b></dt> 
<dd>Log packets over netlink; this is the successor of <i>ULOG</i>.  <pre>    NFLOG nflog-group 5 nflog-prefix &quot;Look at this: &quot;;
    NFLOG nflog-range 256;
    NFLOG nflog-threshold 10;
    </pre> </dd> 
<dt><b>NFQUEUE</b></dt> 
<dd>Userspace queueing, requires nfnetlink_queue kernel support.  <pre>    proto tcp dport ftp NFQUEUE queue-num 20;
    </pre> </dd> 
<dt><b>QUEUE</b></dt> 
<dd>Userspace queueing, the predecessor to <b>NFQUEUE</b>. All packets go to queue 0.  <pre>    proto tcp dport ftp QUEUE;
    </pre> </dd> 
<dt><b>REDIRECT to-ports [ports]</b></dt> 
<dd>Transparent proxying: alter the destination IP of the packet to the machine itself.  <pre>    proto tcp dport http REDIRECT to-ports 3128;
    proto tcp dport http REDIRECT to-ports 3128 random;
    </pre> </dd> 
<dt><b>SAME</b></dt> 
<dd>Similar to SNAT, but a client is mapped to the same source IP for all its connections.  <pre>    SAME to 1.2.3.4-1.2.3.7;
    SAME to 1.2.3.8-1.2.3.15 nodst;
    SAME to 1.2.3.16-1.2.3.31 random;
    </pre> </dd> 
<dt><b>SECMARK</b></dt> 
<dd>This is used to set the security mark value associated with the packet for use by security subsystems such as SELinux. It is only valid in the mangle table.  <pre>    SECMARK selctx &quot;system_u:object_r:httpd_packet_t:s0&quot;;
    </pre> </dd> 
<dt><b>SET [add-set|del-set] [setname] [flag(s)]</b></dt> 
<dd>Add the IP to the specified set. See &lt;http://ipset.netfilter.org/&gt;  <pre>    proto icmp icmp-type echo-request SET add-set badguys src;
    SET add-set &quot;foo&quot; timeout 60 exist;
    </pre> </dd> 
<dt><b>SNAT to [ip-address|ip-range|ip-port-range]</b></dt> 
<dd>Change the source address of the packet.  <pre>    SNAT to 1.2.3.4;
    SNAT to 1.2.3.4:20000-30000;
    SNAT to 1.2.3.4 random;
    </pre> </dd> 
<dt><b>SNPT</b></dt> 
<dd>Provides stateless source IPv6-to-IPv6 Network Prefix Translation.  <pre>    SNPT src-pfx 2001:42::/16 dst-pfx 2002:42::/16;
    </pre> </dd> 
<dt><b>SYNPROXY</b></dt> 
<dd>TCP 3-way handshake proxy: let the firewall handle the TCP 3-way handshake and only establish a connection with the server socket once the client handshake has finished.  <pre>    SYNPROXY wscale 7 mss 1460 timestamp sack-perm
    </pre> </dd> 
<dt><b>TCPMSS</b></dt> 
<dd>Alter the MSS value of TCP SYN packets.  <pre>    TCPMSS set-mss 1400;
    TCPMSS clamp-mss-to-pmtu;
    </pre> </dd> 
<dt><b>TCPOPTSTRIP</b></dt> 
<dd>This target will strip TCP options off a TCP packet.  <pre>    TCPOPTSTRIP strip-options (option1 option2 ...);
    </pre> </dd> 
<dt><b>TOS set-tos [value]</b></dt> 
<dd>Set the TCP package Type Of Service bit to this value. This will be used by whatever traffic scheduler is willing to, mostly your own Linux-machine, but maybe more. The original TOS-bits are blanked and overwritten by this value.  <pre>    TOS set-tos Maximize-Throughput;
    TOS and-tos 7;
    TOS or-tos 1;
    TOS xor-tos 4;
    </pre> <p>Type &quot;iptables -j TOS -h&quot; for details.</p> </dd> 
<dt><b>TTL</b></dt> 
<dd>Modify the TTL header field.  <pre>    TTL ttl-set 16;
    TTL ttl-dec 1; # decrease by 1
    TTL ttl-inc 4; # increase by 4
    </pre> </dd> 
<dt><b>ULOG</b></dt> 
<dd>Log packets to a userspace program.  <pre>    ULOG ulog-nlgroup 5 ulog-prefix &quot;Look at this: &quot;;
    ULOG ulog-cprange 256;
    ULOG ulog-qthreshold 10;
    </pre> </dd>
</dl> <h2>OTHER DOMAINS</h2>
<p>Since version 2.0, <b>ferm</b> supports not only <i>ip</i> and <i>ip6</i>, but also <i>arp</i> (ARP tables) and <i>eb</i> (ethernet bridging tables). The concepts are similar to <i>iptables</i>.</p> <h3>arptables keywords</h3>
<dl> 
<dt><b>source-ip</b>, <b>destination-ip</b></dt> 
<dd>Matches the source or destination IPv4 address. Same as <b>saddr</b> and <b>daddr</b> in the <i>ip</i> domain.</dd> 
<dt><b>source-mac</b>, <b>destination-mac</b></dt> 
<dd>Matches the source or destination MAC address.</dd> 
<dt><b>interface</b>, <b>outerface</b></dt> 
<dd>Input and output interface.</dd> 
<dt><b>h-length</b></dt> 
<dd>Hardware length of the packet.  <pre>    chain INPUT h-length 64 ACCEPT;
    </pre> </dd> 
<dt><b>opcode</b></dt> 
<dd>Operation code, for details, see <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8).  <pre>    opcode 9 ACCEPT;
    </pre> </dd> 
<dt><b>h-type</b></dt> 
<dd>Hardware type.  <pre>    h-type 1 ACCEPT;
    </pre> </dd> 
<dt><b>proto-type</b></dt> 
<dd>Protocol type.  <pre>    proto-type 0x800 ACCEPT;
    </pre> </dd> 
<dt><b>Mangling</b></dt> 
<dd>The keywords <b>mangle-ip-s</b>, <b>mangle-ip-d</b>, <b>mangle-mac-s</b>, <b>mangle-mac-d</b>, <b>mangle-target</b> may be used for ARP mangling. See <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) for details.</dd>
</dl> <h3>ebtables keywords</h3>
<dl> 
<dt><b>proto</b></dt> 
<dd>Matches the protocol which created the frame, e.g. <i>IPv4</i> or <b>PPP</b>. For a list, see <i>/etc/ethertypes</i>.</dd> 
<dt><b>interface</b>, <b>outerface</b></dt> 
<dd>Physical input and output interface.</dd> 
<dt><b>logical-in</b>, <b>logical-out</b></dt> 
<dd>The logical bridge interface.</dd> 
<dt><b>saddr</b>, <b>daddr</b></dt> 
<dd>Matches source or destination MAC address.</dd> 
<dt><b>Match modules</b></dt> 
<dd>The following match modules are supported: 802.3, arp, ip, mark_m, pkttype, stp, vlan, log.</dd> 
<dt><b>Target extensions</b></dt> 
<dd>The following target extensions are supported: arpreply, dnat, mark, redirect, snat. <p>Please note that there is a conflict between <i>--mark</i> from the <i>mark_m</i> match module and <i>-j mark</i>. Since both would be implemented with the ferm keyword <b>mark</b>, we decided to solve this by writing the target's name in uppercase, like in the other domains. The following example rewrites mark 1 to 2:</p>  <pre>    mark 1 MARK 2;
    </pre> </dd>
</dl> <h2>ADVANCED FEATURES</h2> <h3>Variables</h3>
<p>In complex firewall files, it is helpful to use variables, e.g. to give a network interface a meaningful name.</p>
<p>To set variables, write:</p>

<pre>    @def $DEV_INTERNET = eth0;
    @def $PORTS = (http ftp);
    @def $MORE_PORTS = ($PORTS 8080);
</pre>
<p>In the real ferm code, variables are used like any other keyword parameter:</p>

<pre>    chain INPUT interface $DEV_INTERNET proto tcp dport $MORE_PORTS ACCEPT;
</pre>
<p>Note that variables can only be used in keyword parameters (&quot;192.168.1.1&quot;, &quot;http&quot;); they cannot contain ferm keywords like &quot;proto&quot; or &quot;interface&quot;.</p>
<p>Variables are only valid in the current block:</p>

<pre>    @def $DEV_INTERNET = eth1;
    chain INPUT {
        proto tcp {
            @def $DEV_INTERNET = ppp0;
            interface $DEV_INTERNET dport http ACCEPT;
        }
        interface $DEV_INTERNET DROP;
    }
</pre>
<p>will be expanded to:</p>

<pre>    chain INPUT {
        proto tcp {
            interface ppp0 dport http ACCEPT;
        }
        interface eth1 DROP;
    }
</pre>
<p>The &quot;def $DEV_INTERNET = ppp0&quot; is only valid in the &quot;proto tcp&quot; block; the parent block still knows &quot;set $DEV_INTERNET = eth1&quot;.</p>
<p>Include files are special - variables declared in an included file are still available in the calling block. This is useful when you include a file which only declares variables.</p> <h3>Automatic variables</h3>
<p>Some variables are set internally by ferm. Ferm scripts can use them just like any other variable.</p>
<dl> 
<dt><b>$FILENAME</b><b></b></dt> 
<dd>The name of the configuration file relative to the directory ferm was started in.</dd> 
<dt><b>$FILEBNAME</b><b></b></dt> 
<dd>The base name of the configuration file.</dd> 
<dt><b>$DIRNAME</b><b></b></dt> 
<dd>The directory of the configuration file.</dd> 
<dt><b>$DOMAIN</b><b></b></dt> 
<dd>The current domain. One of <i>ip</i>, <i>ip6</i>, <i>arp</i>, <i>eb</i>.</dd> 
<dt><b>$TABLE</b><b></b></dt> 
<dd>The current netfilter table.</dd> 
<dt><b>$CHAIN</b><b></b></dt> 
<dd>The current netfilter chain.</dd> 
<dt><b>$LINE</b><b></b></dt> 
<dd>The line of the current script. It can be used like this:  <pre>    @def &amp;log($msg) = {
             LOG log-prefix &quot;rule=$msg:$LINE &quot;;
    }
    .
    .
    .
    &amp;log(&quot;log message&quot;);
    </pre> </dd>
</dl> <h3>Functions</h3>
<p>Functions are similar to variables, except that they may have parameters, and they provide ferm commands, not values.</p>

<pre>    @def &amp;FOO() = proto (tcp udp) dport domain;
    &amp;FOO() ACCEPT;
    @def &amp;TCP_TUNNEL($port, $dest) = {
        table filter chain FORWARD interface ppp0 proto tcp dport $port daddr $dest outerface eth0 ACCEPT;
        table nat chain PREROUTING interface ppp0 proto tcp dport $port daddr 1.2.3.4 DNAT to $dest;
    }
    &amp;TCP_TUNNEL(http, 192.168.1.33);
    &amp;TCP_TUNNEL(ftp, 192.168.1.30);
    &amp;TCP_TUNNEL((ssh smtp), 192.168.1.2);
</pre>
<p>A function call which contains a block (like '{...}') must be the last command in a ferm rule, i.e. it must be followed by ';'. The '&amp;<b>FOO()</b>' example does not contain a block, thus you may write 'ACCEPT' after the call. To circumvent this, you can reorder the keywords:</p>

<pre>    @def &amp;IPSEC() = { proto (esp ah); proto udp dport 500; }
    chain INPUT ACCEPT &amp;IPSEC();
</pre> <h3>Backticks</h3>
<p>With backticks, you may use the output of an external command:</p>

<pre>    @def $DNSSERVERS = `grep nameserver /etc/resolv.conf | awk '{print $2}'`;
    chain INPUT proto tcp saddr $DNSSERVERS ACCEPT;
</pre>
<p>The command is executed with the shell (<i>/bin/sh</i>), just like backticks in Perl. ferm does not do any variable expansion here.</p>
<p>The output is then tokenized and saved as a ferm list (array). Lines beginning with '#' are ignored; the other lines may contain any number of values, separated by whitespace.</p> <h3>Includes</h3>
<p>The <b>@include</b><b></b> keyword allows you to include external files:</p>

<pre>    @include 'vars.ferm';
</pre>
<p>The file name is relative to the calling file, e.g. when including from <i>/etc/ferm/ferm.conf</i>, the above statement includes <i>/etc/ferm/vars.ferm</i>. Variables and functions declared in an included file are still available in the calling file.</p>
<p><b>include</b> works within a block:</p>

<pre>    chain INPUT {
        @include 'input.ferm';
    }
</pre>
<p>If you specify a directory (with a trailing '/'), all files in this directory are included, sorted alphabetically:</p>

<pre>    @include 'ferm.d/';
</pre>
<p>The function @glob can be used to expand wildcards:</p>

<pre>    @include @glob('*.include');
</pre>
<p>With a trailing pipe symbol, <b>ferm</b> executes a shell command and parses its output:</p>

<pre>    @include &quot;/root/generate_ferm_rules.sh $HOSTNAME|&quot;
</pre>
<p><b>ferm</b> aborts, if return code is not 0.</p> <h3>Conditionals</h3>
<p>The keyword <b>@if</b><b></b> introduces a conditional expression:</p>

<pre>    @if $condition DROP;
</pre>
<p>A value is evaluated true just like in Perl: zero, empty list, empty string are false, everything else is true. Examples for true values:</p>

<pre>    (a b); 1; 'foo'; (0 0)
</pre>
<p>Examples for false values:</p>

<pre>    (); 0; '0'; ''
</pre>
<p>There is also <b>@else</b><b></b>:</p>

<pre>    @if $condition DROP; @else REJECT;
</pre>
<p>Note the semicolon before the <b>@else</b><b></b>.</p>
<p>It is possible to use curly braces after either <b>@if</b><b></b> or <b></b><b>@else</b><b></b>:</p>

<pre>    @if $condition {
        MARK set-mark 2;
        RETURN;
    } @else {
        MARK set-mark 3;
    }
</pre>
<p>Since the closing curly brace also finishes the command, there is no need for a semicolon.</p>
<p>There is no <b>@elsif</b><b></b>, use <b></b><b>@else</b><b> </b><b>@if</b><b></b> instead.</p>
<p>Example:</p>

<pre>    @def $have_ipv6 = `test -f /proc/net/ip6_tables_names &amp;&amp; echo 1 || echo`;
    @if $have_ipv6 {
        domain ip6 {
            # ....
        }
    }
</pre> <h3>Hooks</h3>
<p>To run custom commands, you may install hooks:</p>

<pre>    @hook pre &quot;echo 0 &gt;/proc/sys/net/ipv4/conf/eth0/forwarding&quot;;
    @hook post &quot;echo 1 &gt;/proc/sys/net/ipv4/conf/eth0/forwarding&quot;;
    @hook flush &quot;echo 0 &gt;/proc/sys/net/ipv4/conf/eth0/forwarding&quot;;
</pre>
<p>The specified command is executed using the shell. &quot;pre&quot; means run the command before applying the firewall rules, and &quot;post&quot; means run the command afterwards. &quot;flush&quot; hooks are run after ferm has flushed the firewall rules (option --flush). You may install any number of hooks.</p> <h2>BUILT-IN VARIABLES</h2> <h3>@def path_iptables, @path_iptables_save, ...</h3>
<p>If you define path_TOOL to point to an executable, ferm will override its automatism and use the executables you have pointed it to. If you don't set path_TOOL, ferm will search in the PATH for the respective tool.</p>
<p>During the transition from xtables (with a -legacy suffix) to nftables (with an -nft suffix), Debian uses its update-alternatives mechanism to define which stack to use. The default is nft, and previous version of ferm have unconditionally defaulted to using the -legacy tools if they were available.</p>
<p>This version of ferm will by default invoke the unsuffixed tools and thus use whatever the system's alternative mechanism is configured to use. You can override this by setting ferm's path_TOOL variables to the full path of the respective tool.</p>
<p>Older versions of ferm have defaulted to the -legacy tools because of issues that were present with using the -nft tools some years ago. Please file a bug report against the ferm package in Debian if you encounter issues with the -nft tools and give enough information that the issues can be reproduced.</p> <h2>BUILT-IN FUNCTIONS</h2>
<p>There are several built-in functions which you might find useful.</p> <h3>@defined($name), @defined(&amp;name)</h3>
<p>Tests if the variable or function is defined.</p>

<pre>    @def $a = 'foo';
    @if @defined($a) good;
    @if @not(@defined($a)) bad;
    @if @defined(&amp;funcname) good;
</pre> <h3>@eq(a,b)</h3>
<p>Tests two values for equality. Example:</p>

<pre>    @if @eq($DOMAIN, ip6) DROP;
</pre> <h3>@ne(a,b)</h3>
<p>Similar to @eq, this tests for non-equality.</p> <h3>@not(x)</h3>
<p>Negates a boolean value.</p> <h3>@resolve((hostname1 hostname2 ...), [type])</h3>
<p>Usually, hostnames are resolved by iptables. To let ferm resolve hostnames, use the function @resolve:</p>

<pre>    saddr @resolve(my.host.foo) proto tcp dport ssh ACCEPT;
    saddr @resolve((another.host.foo third.host.foo)) proto tcp dport openvpn ACCEPT;
    daddr @resolve(ipv6.google.com, AAAA) proto tcp dport http ACCEPT;
</pre>
<p>Note the double parentheses in the second line: the inner pair for creating a ferm list, and the outer pair as function parameter delimiters.</p>
<p>The second parameter is optional and specifies the DNS record type. The default is &quot;A&quot; for domain ip and &quot;AAAA&quot; for domain ip6.</p>
<p>Be careful with resolved hostnames in the firewall configuration. DNS requests may block the firewall configuration for a long time, leaving the machine vulnerable, or they may fail.</p> <h3>@cat(a, b, ...)</h3>
<p>Concatenate all parameters into one string.</p> <h3>@join(separator, a, b, ...)</h3>
<p>Join all parameters into one string, separated by the given separator string.</p> <h3>@substr(expression, offset, length)</h3>
<p>Extracts a substring out of expression and returns it. First character is at offset 0. If OFFSET is negative, starts that far from the end of the string.</p> <h3>@length(expression)</h3>
<p>Returns the length in characters of the value of EXPR.</p> <h3>@basename(path)</h3>
<p>Return the base name of the file for a given path (File::Spec::splitpath).</p> <h3>@dirname(path)</h3>
<p>Return the name of the last directory for a given path, assuming the last component is a file name (File::Spec::splitpath).</p> <h3>@glob(path)</h3>
<p>Expand shell wildcards in the given paths (assumed to be relative to the current script). Returns a list of matching files. This function is useful as a parameter of @include.</p> <h3>@ipfilter(list)</h3>
<p>Filters out the IP addresses that obviously do not match the current domain. That is useful to create common variables and rules for IPv4 and IPv6:</p>

<pre>    @def $TRUSTED_HOSTS = (192.168.0.40 2001:abcd:ef::40);
    domain (ip ip6) chain INPUT {
        saddr @ipfilter($TRUSTED_HOSTS) proto tcp dport ssh ACCEPT;
    }
</pre> <h2>RECIPES</h2>
<p>The <i>./examples/</i> directory contains numerous ferm configuration which can be used to begin a new firewall. This section contains more samples, recipes and tricks.</p> <h3>Easy port forwarding</h3>
<p>Ferm functions make routine tasks quick and easy:</p>

<pre>    @def &amp;FORWARD_TCP($proto, $port, $dest) = {
        table filter chain FORWARD interface $DEV_WORLD outerface $DEV_DMZ daddr $dest proto $proto dport $port ACCEPT;
        table nat chain PREROUTING interface $DEV_WORLD daddr $HOST_STATIC proto $proto dport $port DNAT to $dest;
    }
    &amp;FORWARD_TCP(tcp, http, 192.168.1.2);
    &amp;FORWARD_TCP(tcp, smtp, 192.168.1.3);
    &amp;FORWARD_TCP((tcp udp), domain, 192.168.1.4);
</pre> <h3>Remote <b>ferm</b></h3>
<p>If the target machine is not able to run <b>ferm</b> for some reason (maybe an embedded device without Perl), you can edit the <b>ferm</b> configuration file on another computer and let <b>ferm</b> generate a shell script there.</p>
<p>Example for OpenWRT:</p>

<pre>    ferm --remote --shell mywrt/ferm.conf &gt;mywrt/firewall.user
    chmod +x mywrt/firewall.user
    scp mywrt/firewall.user mywrt.local.net:/etc/
    ssh mywrt.local.net /etc/firewall.user
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--noexec</b></dt> 
<dd>Do not execute the <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) commands, but skip instead. This way you can parse your data, use <b>--lines</b> to view the output.</dd> 
<dt><b>--flush</b></dt> 
<dd>Clears the firewall rules and sets the policy of all chains to ACCEPT. <b>ferm</b> needs a configuration file for that to determine which domains and tables are affected.</dd> 
<dt><b>--lines</b></dt> 
<dd>Show the firewall lines that were generated from the rules. They will be shown just before they are executed, so if you get error messages from <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) etc., you can see which rule caused the error.</dd> 
<dt><b>--interactive</b></dt> 
<dd>Apply the firewall rules and ask the user for confirmation. Reverts to the previous ruleset if there is no valid user response within 30 seconds (see <b>--timeout</b>). This is useful for remote firewall administration: you can test the rules without fearing to lock yourself out.</dd> 
<dt><b>--timeout S</b></dt> 
<dd>If <b>--interactive</b> is used, then roll back if there is no valid user response after this number of seconds. The default is 30.</dd> 
<dt><b>--help</b></dt> 
<dd>Show a brief list of available command-line options.</dd> 
<dt><b>--version</b></dt> 
<dd>Shows the version number of the program.</dd> 
<dt><b>--fast</b></dt> 
<dd>Enable fast mode: ferm generates an <b><a href="/docs/linux/man/8-iptables-save/">iptables-save</a></b>(8) file and installs it with <b><a href="/docs/linux/man/8-iptables-restore/">iptables-restore</a></b>(8). This is much faster because ferm calls <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) once for every rule by default. <p>Fast mode is enabled by default since <b>ferm</b> 2.0, deprecating this option.</p> </dd> 
<dt><b>--slow</b></dt> 
<dd>Disable fast mode, i.e. run <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8) for every rule, and don't use <b><a href="/docs/linux/man/8-iptables-restore/">iptables-restore</a></b>(8).</dd> 
<dt><b>--shell</b></dt> 
<dd>Generate a shell script which calls <b><a href="/docs/linux/man/8-iptables-restore/">iptables-restore</a></b>(8) and prints it. Implies --fast --lines.</dd> 
<dt><b>--remote</b></dt> 
<dd>Generate rules for a remote machine. Implies <b>--noexec</b> and <b>--lines</b>. Can be combined with <b>--shell</b>.</dd> 
<dt><b>--domain {ip|ip6}</b></dt> 
<dd>Handle only the specified domain and choose it as default domain for rules where none is specified. <b>ferm</b> output may be empty if the domain is not configured in the input file.</dd> 
<dt><b>--def '$name=value'</b></dt> 
<dd>Override a variable defined in the configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)</p> <h2>REQUIREMENTS</h2> <h3>Operating system</h3>
<p>Linux 2.4 or newer, with netfilter support and all netfilter modules used by your firewall script</p> <h3>Software</h3>
<p>iptables and perl 5.6</p> <h2>BUGS</h2>
<p>Bugs? What bugs?</p>
<p>If you find a bug, please report it on GitHub: &lt;https://github.com/MaxKellermann/ferm/issues&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2021 Max Kellermann &lt;max.kellermann@gmail.com&gt;, Auke Kok &lt;sofar@foo-projects.org&gt; and various other contributors.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>AUTHOR</h2>
<p>Max Kellermann &lt;max.kellermann@gmail.com&gt;, Auke Kok &lt;sofar@foo-projects.org&gt;</p>
