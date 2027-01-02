---
title: "Text::DHCPLeases::Object(3)"
name: "text-dhcpleases-object"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-dhcpleases-object/"
description: "Text::DHCPLeases::Object – Leases Object Class"
---

<p>Text::DHCPLeases::Object – Leases Object Class</p> <h2>SYNOPSIS</h2>
<pre><code>my $obj = Text::DHCPLeases::Object-&gt;parse($string);</code></pre><p>or</p><pre><code>my $obj = Text::DHCPLeases::Object-&gt;new(%lease_data);
print $obj-&gt;name; print $obj-&gt;type; print $obj-&gt;binding_state;</code></pre><h2>DESCRIPTION</h2>
<p>DHCPLeases object class. Lease objects can be one of the following types:</p>

<pre>    lease
    host
    group
    subgroup
    failover-state
</pre> <h2>CLASS METHODS</h2> <h3>new - Constructor</h3>
<pre>  Arguments:
    type                       one of (lease|host|group|subgroup|failover-state)
    name                       identification string (address, host name, group name, etc)
    ip_address
    fixed_address
    starts                     
    ends
    tstp
    tsfp
    atsfp
    cltt
    next_binding_state
    binding_state
    uid
    client_hostname
    abandoned                 (flag)
    deleted                   (flag)
    dynamic_bootp             (flag)
    dynamic                   (flag)
    option_agent_circuit_id
    option_agent_remote_id
    hardware_type
    mac_address
    set                       (hash)
    on                        (hash)
    bootp                     (flag)
    reserved                  (flag)
    my_state
    my_state_date
    partner_state
    partner_state_date
    mclt
    dns_rev_name
    ddns_fwd_name
    ddns_txt
  Returns:
    New Text::DHCPLeases::Object object
  Examples:
    my $lease = Text::DHCPLeases::Object-&gt;new(type       =&gt; 'lease',
                                              ip_address =&gt; '192.168.1.10',
                                              starts     =&gt; '3 2007/08/15 11:34:58',
                                              ends       =&gt; '3 2007/08/15 11:44:58');
</pre> <h3>parse - Parse object declaration</h3>
<p>Arguments: <br/> Array ref with declaration lines Returns: <br/> Hash reference. <br/> Examples:</p>

<pre>    my $text = '
lease 192.168.254.55 {
  starts 3 2007/08/15 11:34:58;
  ends 3 2007/08/15 11:44:58;
  tstp 3 2007/08/15 11:49:58;
  tsfp 2 2007/08/14 21:24:19;
  cltt 3 2007/08/15 11:34:58;
  binding state active;
  next binding state expired;
  hardware ethernet 00:11:85:5d:4e:11;
  uid &quot;\001\000\021\205]Nh&quot;;
  client-hostname &quot;blah&quot;;
}';
</pre>
<p>my $lease_data = Text::DHCPLeases::Lease-&gt;parse($text);</p> <h2>INSTANCE METHODS</h2> <h3>print - Print formatted string with lease contents</h3>
<pre>  Arguments:
    None
  Returns:
    Formatted String
  Examples:
    print $obj-&gt;print;
</pre> <h2>AUTHOR</h2>
<p>Carlos Vicente &lt;cvicente@cpan.org&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2012, Carlos Vicente &lt;cvicente@cpan.org&gt;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
