---
title: "smc_run(8)"
name: "smc_run"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smc_run/"
description: "smc_run – start a TCP socket program with the capability to use SMC as networking protocol"
---

<p>smc_run – start a TCP socket program with the capability to use SMC as networking protocol</p>
 <h2>SYNOPSIS</h2>
<pre><code>smc_run [-dhrtv][-r SIZE] [-t SIZE] program parameters</code></pre><h2>DESCRIPTION</h2>
<p><b>smc_run</b> starts a <i>program</i> specified as argument with its <i>parameters</i>, allowing to use the SMC protocol for program-used TCP socket connections. <br/> The script specifies libsmc-preload.so as a preload shared library for the Linux program loader, and may adjust transmit and receive buffer sizes to <i>SIZE</i> by setting socket options SO_RCVBUF and SO_SNDBUF respectively. <i>SIZE</i> can be specified in Bytes or using metric prefixes k and m, e.g. 8k...1024k/1m. <br/> The preload library libsmc-preload.so intercepts a few TCP socket calls and triggers the equivalent execution through SMC. <br/> Note: If it is not possible to use <i>smc_run</i>, the libsmc-preload.so may be installed as apreload library via environment variable LD_PRELOAD. Use environment variables SMC_SNDBUF and SMC_RCVBUF to request specific transmit and receive buffer sizes respectively. Supports metric prefixes k and m.</p>
<p>The following options can be specified:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Display additional diagnostic messages during the program execution.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a brief usage information.</dd> 
<dt><b>-r </b><i>SIZE</i></dt> 
<dd>Request receive buffer size <i>SIZE</i>. <br/> <b>Notes</b>:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>May be overridden by the application.</dd> 
<dt>•</dt> 
<dd>Increases net.core.rmem_max if necessary.</dd>
</dl> <dl> 
<dt><b>-t </b><i>SIZE</i></dt> 
<dd>Request transmit buffer size <i>SIZE</i>. <br/> <b>Notes</b>:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>May be overridden by the application.</dd> 
<dt>•</dt> 
<dd>Increases net.core.wmem_max if necessary.</dd>
</dl> <dl> 
<dt><b>-v</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>RETURN CODES</h2>
<p>On success, the <i>smc_run</i> command returns 0. If an error occurs <i>smc_run</i> writes a message to stdout and completes with a return code other than 0.</p>

<dl> 
<dt><b>1</b></dt> 
<dd>An invalid option was specified.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>Run program foo using SMC, requesting a receive buffer size of 512KB</b></p> <p>$ smc_run -r 512k ./foo</p> <h2>SEE ALSO</h2>
<p><b>af_smc</b>(7), <b>smc_chk</b>(8) <b>smc_pnet</b>(8), <b>smc_rnics</b>(8), <b>smcd</b>(8), <b>smcr</b>(8), <b>smcss</b>(8), <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7)</p>
