---

title: "ifdata(1)"
name: "ifdata"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ifdata/"
description: "ifdata – get network interface info without parsing ifconfig output"
---

<p>ifdata – get network interface info without parsing ifconfig output</p> <h2>SYNOPSIS</h2>
<pre><code>ifdata [options] {iface}</code></pre><h2>DESCRIPTION</h2>
<p><b>ifdata</b> can be used to check for the existence of a network interface, or to get information about the interface, such as its IP address. Unlike <b>ifconfig</b> or <b>ip</b>, <b>ifdata</b> has simple to parse output that is designed to be easily used by a shell script.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Print out a help summary.</p>
<p><b>-e</b></p>
<p>Test to see if the interface exists, exit nonzero if it does not.</p>
<p><b>-p</b></p>
<p>Prints out the whole configuration of the interface.</p>
<p><b>-pe</b></p>
<p>Prints &quot;yes&quot; or &quot;no&quot; if the interface exists or not.</p>
<p><b>-pa</b></p>
<p>Prints the IPv4 address of the interface.</p>
<p><b>-pn</b></p>
<p>Prints the netmask of the interface.</p>
<p><b>-pN</b></p>
<p>Prints the network address of the interface.</p>
<p><b>-pb</b></p>
<p>Prints the broadcast address of the interface.</p>
<p><b>-pm</b></p>
<p>Prints the MTU of the interface.</p>
<p>Following options are Linux only.</p>
<p><b>-ph</b></p>
<p>Prints the hardware address of the interface. Exit with a failure exit code if there is not hardware address for the given network interface.</p>
<p><b>-pf</b></p>
<p>Prints the flags of the interface.</p>
<p><b>-si</b></p>
<p>Prints out all the input statistics of the interface.</p>
<p><b>-sip</b></p>
<p>Prints the number of input packets.</p>
<p><b>-sib</b></p>
<p>Prints the number of input bytes.</p>
<p><b>-sie</b></p>
<p>Prints the number of input errors.</p>
<p><b>-sid</b></p>
<p>Prints the number of dropped input packets.</p>
<p><b>-sif</b></p>
<p>Prints the number of input fifo overruns.</p>
<p><b>-sic</b></p>
<p>Print the number of compressed input packets.</p>
<p><b>-sim</b></p>
<p>Prints the number of input multicast packets.</p>
<p><b>-so</b></p>
<p>Prints out all the output statistics of the interface.</p>
<p><b>-sop</b></p>
<p>Prints the number of output packets.</p>
<p><b>-sob</b></p>
<p>Prints the number of output bytes.</p>
<p><b>-soe</b></p>
<p>Prints the number of output errors.</p>
<p><b>-sod</b></p>
<p>Prints the number of dropped output packets.</p>
<p><b>-sof</b></p>
<p>Prints the number of output fifo overruns.</p>
<p><b>-sox</b></p>
<p>Print the number of output collisions.</p>
<p><b>-soc</b></p>
<p>Prints the number of output carrier losses.</p>
<p><b>-som</b></p>
<p>Prints the number of output multicast packets.</p>
<p><b>-bips</b></p>
<p>Prints the number of bytes of incoming traffic measured in one second.</p>
<p><b>-bops</b></p>
<p>Prints the number of bytes of outgoing traffic measured in one second.</p> <h2>AUTHOR</h2>
<p>Benjamin BAYART</p>
