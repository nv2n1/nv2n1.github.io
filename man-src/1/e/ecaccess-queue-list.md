---
title: "ecaccess-queue-list(1)"
name: "ecaccess-queue-list"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-queue-list/"
description: "ecaccess-queue-list – List available queues"
---

<p>ecaccess-queue-list – List available queues</p> <h2>SYNOPSIS</h2>
<p>ecaccess-queue-list -version|-help|-manual</p><p>ecaccess-queue-list [-debug] [queue-name]</p><h2>DESCRIPTION</h2>
<p>Two different types of queues are in use with ECaccess:</p>
<p><b>1</b> - The ECaccess batch queues, which correspond to one system at ECMWF with its specific batch environment, e.g. ecgate will be the ECaccess queue, which will redirect jobs to ecgate at ECMWF, running LoadLeveler. This ECaccess queue will be given as argument when submitting a batch job.</p>
<p><b>2</b> - The batch queues (or classes) on the systems at ECMWF will be given in the batch job with #@ class = for LoadLeveler.</p>
<p>The names of the ECaccess queues and associated batch queues at ECMWF can be seen with this command. When an ECaccess <i>queue-name</i> is specified then the details for this queue are displayed (including the list of classes).</p>
<p>The first ECaccess batch queue in the list is the default queue when submitting a batch job with the <b>ecaccess-job-submit</b> command.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>queue-name</i> (optional)</dt> 
<dd>The name of the ECaccess queue to retrieve the details.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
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
<p><b>ecaccess-queue-list</b></p>
<p>List all the ECaccess batch queues (or systems supporting job submission at ECMWF).</p>
<p><b>ecaccess-queue-list</b> <i>ecgate</i></p>
<p>List all the batch queues (or classes) on the ECMWF system <i>ecgate</i>.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess</b>.</p>
