---
title: "stafctl(1)"
name: "stafctl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stafctl/"
description: "stafctl – STorage Appliance Finder (STAF) utility program"
---

<p>stafctl – STorage Appliance Finder (STAF) utility program</p> <h2>SYNOPSIS</h2>
<pre><code>stafctl [OPTIONS...] {COMMAND} [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>stafctl</b> is a tool that can be used to communicate with the <b>stafd</b>(8) daemon to retrieve operational data.</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>tron</b></p>
<p>Trace ON. Enable code tracing, which is to say that lots of debug information will be printed to the syslog (e.g. systemd-journal).</p>
<p><b>troff</b></p>
<p>Trace OFF. Disable code tracing.</p>
<p><b>status</b></p>
<p>Show runtime status information.</p>
<p><b>ls</b></p>
<p>Show the list of discovery controllers. This will list all the controllers configured in <b>stafd.conf</b>(5) as well as those discovered with mDNS service discovery.</p>
<p><b>dlp</b></p>
<p>Show discovery log pages.</p>
<p><b>adlp</b></p>
<p>Show all discovery log pages.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print the help text and exit.</p>
<p><b>--version</b></p>
<p>Print the version string and exit.</p>
<p><b>-d</b>, <b>--detailed</b></p>
<p>Print additional details.</p>
<p><b>-tTRTYPE</b>, <b>--transport=TRTYPE</b></p>
<p>NVMe-over-Fabrics fabric type (default: &quot;tcp&quot;).</p>
<p><b>-aTRADDR</b>, <b>--traddr=TRADDR</b></p>
<p>Discovery controller's network address.</p>
<p><b>-sTRSVCID</b>, <b>--trsvcid=TRSVCID</b></p>
<p>Transport service id (for IP addressing, e.g. tcp, rdma, this field is the port number).</p>
<p><b>-wTRADDR</b>, <b>--host-traddr=TRADDR</b></p>
<p>Network source address used on the host to connect to the controller.</p>
<p><b>-fIFACE</b>, <b>--host-iface=IFACE</b></p>
<p>This field specifies the network interface used on the host to connect to the controller.</p>
<p><b>-nNQN</b>, <b>--nqn=NQN</b></p>
<p>This field specifies the Controller's NVMe Qualified Name.</p><p>This field is mandatory for I/O Controllers, but is optional for Discovery Controllers (DC). For the latter, the NQN will default to the well-known DC NQN: nqn.2014-08.org.nvmexpress.discovery if left undefined.</p> <h2>VALUES</h2>
<p><i>TRTYPE</i></p>
<p>rdma, fc, tcp, loop.</p>
<p><i>TRADDR</i></p>
<p>IP or Fibre Channel address. E.g. 10.10.0.100.</p>
<p><i>TRSVCID</i></p>
<p>E.g., 8009.</p>
<p><i>IFACE</i></p>
<p>Network interface name. E.g., eth1, enp0s8, wlp0s20f3.</p>
<p><i>NQN</i></p>
<p>NVMe Qualified Name.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned; otherwise, a non-zero failure code is returned.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. List all the discovery controllers</b></p>
 <pre>$ stafctl ls
[{'device':      'nvme0',
  'host-iface':  '',
  'host-traddr': '',
  'subsysnqn':   'nqn.2014-08.org.nvmexpress.discovery',
  'traddr':      '::1',
  'transport':   'tcp',
  'trsvcid':     '8009'}]</pre> <p><b>Example 2. Enable tracing</b></p>
 <pre>$ stafctl tron</pre> <p><b>Example 3.  Show discovery log pages from a specific discovery controller</b></p>
 <pre>$ stafctl dlp --transport tcp --traddr ::1 --trsvcid 8009
[{'adrfam':  'ipv6',
  'asqsz':   '32',
  'cntlid':  '65535',
  'portid':  '1',
  'subnqn':  'nqn.1988-11.com.dell:PowerSANxxx:01:20210225100113-454f73093ceb4847a7bdfc6e34ae8e28',
  'subtype': 'nvme',
  'traddr':  '::1',
  'treq':    'disable sqflow',
  'trsvcid': '8009',
  'trtype':  'tcp'},
 {'adrfam':  'ipv6',
  'asqsz':   '32',
  'cntlid':  '65535',
  'portid':  '1',
  'subnqn':  'nqn.1988-11.com.dell:PowerSANxxx:01:20210225100113-454f73093ceb4847a7bdfc6e34aedead',
  'subtype': 'nvme',
  'traddr':  '::1',
  'treq':    'disable sqflow',
  'trsvcid': '8009',
  'trtype':  'tcp'},
 {'adrfam':  'ipv6',
  'asqsz':   '32',
  'cntlid':  '65535',
  'portid':  '1',
  'subnqn':  'nqn.1988-11.com.dell:PowerSANxxx:01:20210225100113-454f73093ceb4847a7bdfc6e34aebeef',
  'subtype': 'nvme',
  'traddr':  '::1',
  'treq':    'disable sqflow',
  'trsvcid': '8009',
  'trtype':  'tcp'}]</pre> <h2>SEE ALSO</h2>
<p><b>stafd.conf</b>(5), <b>stafd</b>(8) ()</p>
