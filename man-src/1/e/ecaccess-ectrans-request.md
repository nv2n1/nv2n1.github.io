---
title: "ecaccess-ectrans-request(1)"
name: "ecaccess-ectrans-request"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-ectrans-request/"
description: "ecaccess-ectrans-request – Request a new ECtrans transfer"
---

<p>ecaccess-ectrans-request – Request a new ECtrans transfer</p> <h2>SYNOPSIS</h2>
<p>ecaccess-ectrans-request -version|-help|-manual</p><p>ecaccess-ectrans-request [-debug] [-gateway name] [-target file-name] [-retryCount number] [-retryFrequency frequency] [-priority priority] [-lifeTime duration] [-mailTo email] [-onSuccess] [-onFailure] [-onRetry] [-deleteSource] [-keep] [-reject|-append|-resume|-overwrite] [-maximumDuration duration] [-minimumDuration duration] [-minimumRate rate] association-name[@protocol] source</p><h2>DESCRIPTION</h2>
<p>Allow Member State users to initiate file transfers between ECMWF and Member State servers. The ECaccess Server will spool the ECMWF file specified by the <i>source</i> parameter in the user's ECtrans transfer queue: if the connection between the ECMWF and Member State gateways is down or if any error occurs, the file will be kept in the spool area at ECMWF and you can resume the transfer through the web interface or with the <b>ecaccess-ectrans-restart</b> command. If required the transfer can be retried automatically (see the <b>-retryCount</b> and <b>-retryFrequency</b> options to tailor the retry mechanism).</p>
<p>The <b>-reject</b>, <b>-append</b>, <b>-resume</b> and <b>-overwrite</b> options are mutually exclusive and determine what to do if there is an existing target file. The <b>-mailTo</b> option specifies an <i>email</i> address to be notified in case of a successful (option <b>-onSuccess</b>) and/or a failed transfer (option <b>-onFailure</b>).</p>
<p>When a request has been spooled successfully, an <i>ectrans-id</i> is returned immediately. The <i>ectrans-id</i> can be used to reference the transfer, using the web interface or with the <b>ecaccess-ectrans-delete</b>, <b>ecaccess-ectrans-list</b> or <b>ecaccess-ectrans-restart</b> commands.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>association-name</i><b>[</b><i>@protocol</i><i></i><b>]</b></dt> 
<dd>The ECtrans Association with optionaly the name of the protocol to use.</dd> 
<dt><i>source</i></dt> 
<dd>Name of the file at ECMWF to spool in ECtrans.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-gateway</b> <i>name</i></dt> 
<dd>This is the <i>name</i> of the ECaccess Gateway where the ECtrans Association <i>association-name</i> is defined. It is by default the Gateway you are connected to. In order to get the name of your current Gateway you can use the <b>ecaccess-gateway-name</b> command. When using the commands at ECMWF the default Gateway is always &quot;boaccess.ecmwf.int&quot;.</dd> 
<dt><b>-target</b> <i>file-name</i></dt> 
<dd>Defines the target <i>file-name</i> (default: same as <i>source</i>).</dd> 
<dt><b>-retryCount</b> <i>number</i></dt> 
<dd>Defines the <i>number</i> of retries (default: 144).</dd> 
<dt><b>-retryFrequency</b> <i>frequency</i></dt> 
<dd>Defines the <i>frequency</i> of retries in seconds (default: 600 seconds).</dd> 
<dt><b>-priority</b> <i>priority</i></dt> 
<dd>Defines the transmission <i>priority</i> 0-99 (default: 99).</dd> 
<dt><b>-lifeTime</b> <i>duration</i></dt> 
<dd>Defines the lifetime of the request (default: 7 days). The <i>duration</i> is specified in [w]eeks, [d]ays, [h]ours, [m]inutes or [s]econds (e.g. <i>1w</i> or <i>2d</i>).</dd> 
<dt><b>-mailTo</b> <i>email</i></dt> 
<dd>Defines the target <i>email</i> address (default: &lt;user-id&gt;@ecmwf.int).</dd> 
<dt><b>-onSuccess</b></dt> 
<dd>Allow sending a mail when the transfer is successful.</dd> 
<dt><b>-onFailure</b></dt> 
<dd>Allow sending a mail when the transfer has failed.</dd> 
<dt><b>-onRetry</b></dt> 
<dd>Allow sending a mail when the transfer is retried.</dd> 
<dt><b>-deleteSource</b></dt> 
<dd>Allow deleting the original <i>source</i> file once it is safe in the spool.</dd> 
<dt><b>-keep</b></dt> 
<dd>Allow keeping the request in the spool until the duration specified in the <b>-lifeTime</b> option has passed. By default a successful transfer is removed from the spool.</dd> 
<dt><b>-reject</b></dt> 
<dd>Allow failing if there is an existing target file (default).</dd> 
<dt><b>-append</b></dt> 
<dd>Allow appending if there is an existing target file.</dd> 
<dt><b>-resume</b></dt> 
<dd>Allow resuming if there is an existing target file.</dd> 
<dt><b>-overwrite</b></dt> 
<dd>Allow overwriting if there is an existing target file.</dd> 
<dt><b>-maximumDuration</b> <i>duration</i></dt> 
<dd>Define the maximum transfer <i>duration</i>. The <i>duration</i> is specified in [w]eeks, [d]ays, [h]ours, [m]inutes or [s]econds (e.g. <i>10m</i> or <i>1h</i>). A value &lt;=0 will deactivate the feature (default: 12h).</dd> 
<dt><b>-minimumDuration</b> <i>duration</i></dt> 
<dd>Allow setting the <i>duration</i> before to control a transmission (e.g. for the first 10 minutes ECtrans don't try to check the transfer rate, which allow not to enforce some minimum transfer rates for very small files). The <i>duration</i> is specified in [w]eeks, [d]ays, [h]ours, [m]inutes or [s]econds (e.g. <i>30s</i> or <i>10m</i>). A value &lt;=0 will deactivate the feature (default: 10m).</dd> 
<dt><b>-minimumRate</b> <i>rate</i></dt> 
<dd>Allow setting a minimum transfer <i>rate</i> for a transmission (expressed in bytes/s). This is an average value, not the transmission <i>rate</i> at one particular moment in time (e.g. if a big file is stuck for 5 minutes but then transmit much faster later on then it will not be interrupted as long as the overall transfer rate is above the minimum). A value &lt;=0 will deactivate the feature (default: 10240).</dd> 
<dt><b>-version</b></dt> 
<dd>Display version number and exits.</dd> 
<dt><b>-help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>-manual</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>-retry</b> <i>count</i></dt> 
<dd>Number of SSL connection retries per 5s to ECMWF. This parameter only apply to the initial SSL connection initiated by the command to the ECMWF server. It does not apply to all the subsequent requests made afteward as it is mainly targeting errors that can happen from time to time during the SSL handshake. Default is no retry.</dd> 
<dt><b>-debug</b></dt> 
<dd>Display the SOAP and SSL messages exchanged.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>ecaccess-ectrans-request -lifeTime</b> <i>2d</i> <b>-overwrite -onFailure -onRetry</b> <i>test@genericFtp</i> <i>ec:test.txt</i></p>
<p>Request a file transfer of the <i>ec:test.txt</i> file to the default gateway with the association <i>test</i> and the protocol <i>genericFtp</i>. If the target file already exists then the original file is deleted. If the transfer is retried or fail then an email is sent to the default email address (&lt;user-id&gt;@ecmwf.int). After 2 days the file is removed from the spool (whatever the status of the transmission is).</p>
<p><b>ecaccess-ectrans-request -minimumDuration</b> <i>10m</i> <b>-maximumDuration</b> <i>35m</i> <b>-minimumRate</b> <i>8192</i> <i>test@genericFtp</i> <i>ec:test.txt</i></p>
<p>After 10 minutes ECtrans will start to control the transfer rate. If after 35 minutes the file is still not transmitted or if at a certain point in time the average transmission rate is less than 8Kbytes/s then the transmission will be canceled. If canceled, the transmission will be retried 144 times (with a 10 minutes interval).</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-ectrans-delete</b>, <b>ecaccess-ectrans-list</b>, <b>ecaccess-ectrans-restart</b> and <b>ecaccess</b>.</p>
