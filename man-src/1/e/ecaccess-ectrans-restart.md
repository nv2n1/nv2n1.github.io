---
title: "ecaccess-ectrans-restart(1)"
name: "ecaccess-ectrans-restart"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-ectrans-restart/"
description: "ecaccess-ectrans-restart – Restart an existing ECtrans transfer"
---

<p>ecaccess-ectrans-restart – Restart an existing ECtrans transfer</p> <h2>SYNOPSIS</h2>
<p>ecaccess-ectrans-restart -version|-help|-manual</p><p>ecaccess-ectrans-restart [-debug] [-gateway name] [-remote location] [-target file-name] [-retryCount number] [-retryFrequency frequency] [-priority priority] [-lifeTime duration] [-mailTo email] [-onSuccess] [-onFailure] [-onRetry] [-keep] [-reject|-append|-resume|-overwrite] [-maximumDuration duration] [-minimumDuration duration] [-minimumRate rate] ectrans-id</p><h2>DESCRIPTION</h2>
<p>Allow restarting the ECtrans transfer with the <i>ectrans-id</i> identifier.</p>
<p>In order to get the list of ECtrans transfers and the corresponding <i>ectrans-id</i> please use the <b>ecaccess-ectrans-list</b> command. If you want to setup an ECtrans transfer then use the <b>ecaccess-ectrans-request</b> command which will give you an <i>ectrans-id</i> (this one can be kept for a later restart).</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ectrans-id</i></dt> 
<dd>The identifier of the ECtrans transfer to restart.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-gateway</b> <i>name</i></dt> 
<dd>Update the <i>name</i> of the ECaccess Gateway.</dd> 
<dt><b>-remote</b> <i>location</i></dt> 
<dd>Update the target <i>location</i> in the format <i>association-name</i><b>[</b><i>@protocol</i><i></i><b>]</b>.</dd> 
<dt><b>-target</b> <i>file-name</i></dt> 
<dd>Update the target <i>file-name</i>.</dd> 
<dt><b>-retryCount</b> <i>number</i></dt> 
<dd>Update the <i>number</i> of retries.</dd> 
<dt><b>-retryFrequency</b> <i>frequency</i></dt> 
<dd>Update the <i>frequency</i> of retries in seconds.</dd> 
<dt><b>-priority</b> <i>priority</i></dt> 
<dd>Update the transmission <i>priority</i> 0-99.</dd> 
<dt><b>-lifeTime</b> <i>duration</i></dt> 
<dd>Update the lifetime of the transfer request. The <i>duration</i> is specified in [w]eeks, [d]ays, [h]ours, [m]inutes or [s]econds (e.g. <i>1w</i> or <i>2d</i>).</dd> 
<dt><b>-mailTo</b> <i>email</i></dt> 
<dd>Update the target <i>email</i> address.</dd> 
<dt><b>-onSuccess</b></dt> 
<dd>Allow sending a mail when the transfer is successful.</dd> 
<dt><b>-onFailure</b></dt> 
<dd>Allow sending a mail when the transfer has failed.</dd> 
<dt><b>-onRetry</b></dt> 
<dd>Allow sending a mail when the transfer is retried.</dd> 
<dt><b>-keep</b></dt> 
<dd>Allow keeping the request in the spool until the duration specified in the <b>-lifeTime</b> option has passed. By default a successful transfer is removed from the spool.</dd> 
<dt><b>-reject</b></dt> 
<dd>Allow failing if there is an existing target file.</dd> 
<dt><b>-append</b></dt> 
<dd>Allow appending if there is an existing target file.</dd> 
<dt><b>-resume</b></dt> 
<dd>Allow resuming if there is an existing target file.</dd> 
<dt><b>-overwrite</b></dt> 
<dd>Allow overwriting if there is an existing target file.</dd> 
<dt><b>-maximumDuration</b> <i>duration</i></dt> 
<dd>Allow updating the maximum transfer <i>duration</i>. The <i>duration</i> is specified in [w]eeks, [d]ays, [h]ours, [m]inutes or [s]econds (e.g. <i>10m</i> or <i>1h</i>). A value &lt;=0 will deactivate the feature.</dd> 
<dt><b>-minimumDuration</b> <i>duration</i></dt> 
<dd>Allow updating the <i>duration</i> before to control a transmission (e.g. for the first 10 minutes ECtrans don't try to check the transfer rate, which allow not to enforce some minimum transfer rates for very small files). The <i>duration</i> is specified in [w]eeks, [d]ays, [h]ours, [m]inutes or [s]econds (e.g. <i>30s</i> or <i>10m</i>). A value &lt;=0 will deactivate the feature.</dd> 
<dt><b>-minimumRate</b> <i>rate</i></dt> 
<dd>Allow updating the minimum transfer <i>rate</i> for a transmission (expressed in bytes/s). This is an average value, not the transmission <i>rate</i> at one particular moment in time (e.g. if a big file is stuck for 5 minutes but then transmit much faster later on then it will not be interrupted as long as the overall transfer rate is above the minimum). A value &lt;=0 will deactivate the feature.</dd> 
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
<p><b>ecaccess-ectrans-restart</b> <i>124356</i></p>
<p>Restart the ECtrans transfer with the identifier <i>124356</i>.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-ectrans-delete</b>, <b>ecaccess-ectrans-list</b>, <b>ecaccess-ectrans-request</b> and <b>ecaccess</b>.</p>
