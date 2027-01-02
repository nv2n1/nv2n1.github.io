---
title: "Rex::Commands::Iptables(3)"
name: "rex-commands-iptables"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-iptables/"
description: "Rex::Commands::Iptables – Iptable Management Commands"
---

<p>Rex::Commands::Iptables – Iptable Management Commands</p> <h2>DESCRIPTION</h2>
<p>With this Module you can manage basic Iptables rules.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p>
<p>Only <i>open_port</i> and <i>close_port</i> are idempotent.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Iptables;
 task "firewall", sub {
   iptables_clear;
   open_port 22;
   open_port [22, 80] =&gt; {
     dev =&gt; "eth0",
   };
   close_port 22 =&gt; {
     dev =&gt; "eth0",
   };
   close_port "all";
   redirect_port 80 =&gt; 10080;
   redirect_port 80 =&gt; {
     dev =&gt; "eth0",
     to  =&gt; 10080,
   };
   default_state_rule;
   default_state_rule dev =&gt; "eth0";
   is_nat_gateway;
   iptables t =&gt; "nat",
         A =&gt; "POSTROUTING",
         o =&gt; "eth0",
         j =&gt; "MASQUERADE";
   # The 'iptables' function also accepts long options,
   # however, options with dashes need to be quoted
   iptables table =&gt; "nat",
         accept          =&gt; "POSTROUTING",
         "out-interface" =&gt; "eth0",
         jump            =&gt; "MASQUERADE";
   # Version of IP can be specified in the first argument
   # of any function: -4 or -6 (defaults to -4)
   iptables_clear -6;
   open_port -6, [22, 80];
   close_port -6, "all";
   redirect_port -6, 80 =&gt; 10080;
   default_state_rule -6;
   iptables -6, "flush";
   iptables -6,
         t     =&gt; "filter",
         A     =&gt; "INPUT",
         i     =&gt; "eth0",
         m     =&gt; "state",
         state =&gt; "RELATED,ESTABLISHED",
         j     =&gt; "ACCEPT";
 };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>open_port($port, $option)</h3>
<p>Open a port for inbound connections.</p>

<pre> task &quot;firewall&quot;, sub {
   open_port 22;
   open_port [22, 80];
   open_port [22, 80],
     dev =&gt; &quot;eth1&quot;;
 };
 task &quot;firewall&quot;, sub {
  open_port 22,
    dev    =&gt; &quot;eth1&quot;,
    only_if =&gt; &quot;test -f /etc/firewall.managed&quot;;
} ;
</pre> <h3>close_port($port, $option)</h3>
<p>Close a port for inbound connections.</p>

<pre> task &quot;firewall&quot;, sub {
   close_port 22;
   close_port [22, 80];
   close_port [22, 80],
     dev    =&gt; &quot;eth0&quot;,
     only_if =&gt; &quot;test -f /etc/firewall.managed&quot;;
 };
</pre> <h3>redirect_port($in_port, $option)</h3>
<p>Redirect $in_port to another local port.</p>

<pre> task &quot;redirects&quot;, sub {
   redirect_port 80 =&gt; 10080;
   redirect_port 80 =&gt; {
     to  =&gt; 10080,
     dev =&gt; &quot;eth0&quot;,
   };
 };
</pre> <h3>iptables(@params)</h3>
<p>Write standard iptable comands.</p>
<p>Note that there is a short form for the iptables &quot;--flush&quot; option; when you pass the option of &quot;-F|&quot;flush&quot;&quot; as the only argument, the command &quot;iptables -F&quot; is run on the connected host. With the two argument form of &quot;flush&quot; shown in the examples below, the second argument is table you want to flush.</p>

<pre> task &quot;firewall&quot;, sub {
   iptables t =&gt; &quot;nat&quot;, A =&gt; &quot;POSTROUTING&quot;, o =&gt; &quot;eth0&quot;, j =&gt; &quot;MASQUERADE&quot;;
   iptables t =&gt; &quot;filter&quot;, i =&gt; &quot;eth0&quot;, m =&gt; &quot;state&quot;, state =&gt; &quot;RELATED,ESTABLISHED&quot;, j =&gt; &quot;ACCEPT&quot;;
   # automatically flushes all tables; equivalent to 'iptables -F'
   iptables &quot;flush&quot;;
   iptables -F;
   # flush only the &quot;filter&quot; table
   iptables flush =&gt; &quot;filter&quot;;
   iptables -F =&gt; &quot;filter&quot;;
 };
 # Note: options with dashes &quot;-&quot; need to be quoted to escape them from Perl
 task &quot;long_form_firewall&quot;, sub {
   iptables table =&gt; &quot;nat&quot;,
        append          =&gt; &quot;POSTROUTING&quot;,
        &quot;out-interface&quot; =&gt; &quot;eth0&quot;,
        jump            =&gt; &quot;MASQUERADE&quot;;
   iptables table =&gt; &quot;filter&quot;,
        &quot;in-interface&quot; =&gt; &quot;eth0&quot;,
        match          =&gt; &quot;state&quot;,
        state          =&gt; &quot;RELATED,ESTABLISHED&quot;,
        jump           =&gt; &quot;ACCEPT&quot;;
 };
</pre> <h3>is_nat_gateway</h3>
<p>This function creates a NAT gateway for the device the default route points to.</p>

<pre> task &quot;make-gateway&quot;, sub {
   is_nat_gateway;
   is_nat_gateway -6;
 };
</pre> <h3>default_state_rule(%option)</h3>
<p>Set the default state rules for the given device.</p>

<pre> task &quot;firewall&quot;, sub {
   default_state_rule(dev =&gt; &quot;eth0&quot;);
 };
</pre> <h3>iptables_list</h3>
<p>List all iptables rules.</p>

<pre> task &quot;list-iptables&quot;, sub {
   print Dumper iptables_list;
   print Dumper iptables_list -6;
 };
</pre> <h3>iptables_clear</h3>
<p>Remove all iptables rules.</p>

<pre> task &quot;no-firewall&quot;, sub {
   iptables_clear;
 };
</pre>
