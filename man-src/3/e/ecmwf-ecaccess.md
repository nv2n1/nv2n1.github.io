---
title: "ECMWF::ECaccess(3)"
name: "ecmwf-ecaccess"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ecmwf-ecaccess/"
description: "ECMWF::ECaccess – Perl extension to access the ECMWF ECaccess Web Services (or ECaccess API)"
---

<p>ECMWF::ECaccess – Perl extension to access the ECMWF ECaccess Web Services (or ECaccess API)</p> <h2>SYNOPSIS</h2>
<pre><code>  What are the ECaccess Web Services?
  How to use it?
    ECaccess Authentication
    ECaccess Token
    Control Channel
    Data Channel
    Upload/Download FILEs
    Release Token
    ECaccess File System
  Where can I find examples?
  See Also</code></pre><h2>DESCRIPTION</h2>
<p>ECMWF::ECaccess is a Perl module which provides access to the ECMWF ECaccess Web Services (or ECaccess API).</p> <h2>WHAT ARE THE ECACCESS WEB SERVICES?</h2>
<p>The SOAP ECaccess API was created for developers and researchers interested in using ECMWF facilities in their applications. Developers write software programs that connect remotely to the SOAP ECaccess Service. Communication is performed via SOAP, an XML-based mechanism for exchanging typed information.</p>
<p>Developers can issue requests to the following SOAP ECaccess Methods:</p> <h3>Gateways Requests</h3>
<pre>  String getGatewayName();
  Boolean gatewayIsConnected();
  GatewayResponse getGateway(String token, String gateway);
  GatewayResponse[] getGatewayList(String token);
</pre> <h3>Certificates and Tokens Requests</h3>
<pre>  byte[] createCertificate(String ecuser, String passcode);
  String getTokenFromCertificate(byte[] certificate);
  String getTokenFromUserPasscode(String ecuser, String passcode);
  OperationResponse[] getOperationList(String token);
  OperationResponse getOperation(String token, String operationName);
  Boolean releaseToken(String token);
</pre> <h3>FILEs Requests</h3>
<pre>  Boolean changeFileMode(String token, Integer mode, String path);
  Boolean deleteFile(String token, String source, Boolean force);
  Boolean makeDirectory(String token, String dir);
  Boolean removeDirectory(String token, String dir);
  String getFileLastModified(String token, String source);
  Long getFileSize(String token, String source);
  Boolean copyFile(String token, String source, String target, Boolean erase);
  Boolean moveFile(String token, String source, String target);
  DirResponse[] getDirList(String token, String path, Boolean dir);
  String getInputFileHandle(String token, String source, Long offset);
  String getOutputFileHandle(String token, String target, Long offset, Integer umask);
  String getTemporaryFile(String token);
</pre> <h3>JOBs Requests</h3>
<pre>  String getJobOutputHandle(String token, String jobid);
  String getJobInputHandle(String token, String jobid);
  String getJobErrorHandle(String token, String jobid);
  JobResponse getJob(String token, String jobid);
  JobResponse[] getJobList(String token);
  Boolean deleteJob(String token, String jobid);
  String submitJob(String token, JobRequest request);
  String restartJob(String token, String jobId);
  QueueResponse[] getQueueList(String token);
  QueueDetailResponse[] getQueueDetail(String token, String queueName);
</pre> <h3>Events Requests</h3>
<pre>  EventResponse[] getEventList(String token);
  EventResponse getEvent(String token, String eventId);
  Integer sendEvent(String token, EventRequest request);
</pre> <h3>ECtrans Associations Requests</h3>
<pre>  AssociationResponse[] getAssociationList(String token,String gateway);
  AssociationResponse getAssociation(String token, String gateway, String name, Boolean template);
  Boolean putAssociation(String token, String gateway, AssociationRequest association);
  Boolean deleteAssociation(String token, String gateway, String name);
</pre> <h3>ECtrans Transfers Requests</h3>
<pre>  TransferResponse[] getTransferList(String token);
  TransferResponse getTransfer(String token, String transferId);
  Boolean deleteTransfer(String token, String transferId);
  String requestTransfer(String token, TransferRequest request);
  Boolean restartTransfer(String token, TransferRequest request, String transferId);
</pre> <h3>IOs Requests (on FILEs and JOBs transfers)</h3>
<pre>  Boolean writeStringHandle(String handle, String string);
  Boolean writeBytesHandle(String handle, byte[] bytes);
  String readStringHandle(String handle, Integer size);
  byte[] readBytesHandle(String handle, Integer size);
  Boolean closeHandle(String handle);
</pre> <h3>CosInfo Request</h3>
<pre>  String getCosInfo(String token);
</pre>
<p>The following link provides the WSDL file you can use to generate code if your environment supports it:</p>

<pre>  http://boaccess.ecmwf.int/axis2/services/ECaccessService?wsdl
</pre> <h2>HOW TO USE IT?</h2> <h3>ECaccess Authentication</h3>
<p>Using the ECMWF::ECaccess Module requires a valid certificate. Certificates can be created with the &quot;ecaccess-certificate-create&quot; command from an ECMWF user identifier and a PASSCODE (using a security token), it generates a certificate in &quot;.eccert.crt&quot; in the user's home directory.</p>
<p>You need to ensure the following environment parameters are set with the correct values:</p>

<pre>  http_ecaccess=gateway.meteo.ms:9080
  https_ecaccess=gateway.meteo.ms:9443
</pre>
<p>(e.g. if your local ECaccess Gateways name is &quot;gateway.meteo.ms&quot; and you are using the default ECaccess http/s ports 9080/9443)</p>
<p>The default values are pointing to the boaccess.ecmwf.int server.</p>
<p>If you access your ECaccess Gateway through a proxy then you should also set the following:</p>

<pre>  http_proxy=http://proxy.meteo.ms:port
  https_proxy=https://proxy.meteo.ms:port
</pre> <h3>ECaccess Token</h3>
<p>You should generally request a token for the majority of methods available. For example, if your application requires submitting a new job, you should usually request a token from your certificate which grants access to the jobs management methods (e.g. submitJob, getJobList, deleteJob or getJobResult).</p>
<p>When you obtain an ECacces Token for a user, you must use that ECaccess Token for all future interactions with the API on behalf of the user.</p>
<p>In order to obtain an ECaccess Token you must use the following code:</p>

<pre>  use ECMWF::ECaccess;
  my $ecaccess = ECMWF::ECaccess-&gt;new(); # Create the ECaccess Controler
  my $token = $ecaccess-&gt;getToken(); # Get an ECaccess Token
</pre> <h3>Control Channel</h3>
<p>Once you have an ECaccess Token you must request a Control Channel to access the API:</p>

<pre>  my $controlChannel = $ecaccess-&gt;getControlChannel(); # Get the Control Channel
</pre>
<p>This Control Channel will allow you to call any method of the API. For example, let's move a FILE from ECfs to the super-computer:</p>

<pre>  controlChannel-&gt;moveFile($token,'ec:test/a.out','c2a:/c2a/tmp/systems/syi/a.out');
</pre>
<p>Or let's get the CosInfo from ECMWF:</p>

<pre>  print $controlChannel-&gt;getCosInfo($token)-&gt;result.&quot;\n&quot;;
</pre> <h3>Data Channel</h3>
<p>In order to Download/Upload Data to/from ECMWF you are required to use a Data Channel:</p>

<pre>  my $dataChannel = $ecaccess-&gt;getDataChannel(); # Get the Data Channel
</pre>
<p>The methods available on the Data Channel are the following:</p>

<pre>  Boolean writeStringHandle(String handle, String string);
  Boolean writeBytesHandle(String handle, byte[] bytes);
  String readStringHandle(String handle, Integer size);
  byte[] readBytesHandle(String handle, Integer size);
</pre> <h3>Upload/Download FILEs</h3>
<p>Suppose you want to Upload a text FILE you would do the following:</p>

<pre>  $handle = $controlChannel-&gt;getOutputFileHandle($token,'home:/test.txt',0,600)-&gt;result;
  open FILE, 'test.txt' or die $!;
  while (read(FILE, $data, 524288) &gt; 0) {
    $dataChannel-&gt;writeStringHandle($handle,$data);
  }
  $controlChannel-&gt;closeHandle($handle);
  close FILE;
</pre>
<p>In order to Download a binary FILE you would do the following:</p>

<pre>  $handle = $controlChannel-&gt;getInputFileHandle($token,'home:/a.out',0)-&gt;result;
  open FILE, &quot;&gt;&quot;, $target or die $!;
  binmode FILE;
  while (length($data = decode_base64($dataChannel-&gt;readBytesHandle($handle, 524288)-&gt;result)) &gt; 0) {
    print FILE $data;
  }
  $controlChannel-&gt;closeHandle($handle);
  close FILE;
</pre>
<p>In both cases you get a FILE Handle through the Control Channel and then you access the Data through the Data Channel. Once the Download/Upload is completed you close the Handle with the 'closeHandle' method.</p> <h3>Release Token</h3>
<p>Once you have finished with your session you must release your token using the following code:</p>

<pre>  $ecaccess-&gt;releaseToken($token); # Logout
</pre>
<p>Please note that you can also use the Control Channel to Download/Upload Data if you require a secure connection for Data Transfers (https vs. http).</p> <h3>ECaccess File System</h3>
<p>When accessing FILEs at ECMWF the following domains are available to the user logged-in:</p>

<pre>  HOME: the $HOME directory (home:)
  SCRATCH: the $SCRATCH directory (scratch:)
  ECFS: the ECFS directory (ec:)
  ECTMP: the ECTMP directory (ectmp:)
  HOST: any server at ECMWF ({host-name}:)
</pre>
<p>The format of the path is the following: [domain:][/user-id/]path</p>
<p>If no user-id is specified then the current user-id is selected by default. The user-id parameter is not valid with the HOST domain.</p>
<p>If no domain is specified then an absolute path will translate to an absolute path on the ecgate server and a relative path will translate to a path in the HOME directory of the current user.</p>
<p>A few examples:</p>

<pre>  &quot;bin/a.out&quot;                           a.out file in the $HOME/bin directory of the current user
  &quot;home:bin/a.out&quot;                      a.out file in the $HOME/bin directory of the current user
  &quot;/tmp/a.out&quot;                          a.out file in the /tmp directory on ecgate
  &quot;home:/syi/bin/a.out&quot;                 a.out file in the $HOME/bin directory of user syi
  &quot;ec:bin/a.out&quot;                        a.out file in the ECFS bin directory of the current user
  &quot;ec:/syi/bin/a.out&quot;                   a.out file in the ECFS bin directory of user syi
  &quot;c2a:/c2a/tmp/systems/syi/a.out&quot;      a.out file in the /c2a/tmp/systems/syi/ directory of c2a
</pre> <h2>WHERE CAN I FIND EXAMPLES?</h2>
<p>The scripts which are provided along with this Module are good examples of what can be achieved with the ECMWF::ECacces Module. They use all the methods available through the ECaccess API and show the options available as well as the format of the messages which are return by the server.</p> <h2>SEE ALSO</h2>
<p>The ECMWF::ECaccess Module is based on the SOAP-Lite Module and therefore you might be interested in looking at the documentation related to this Module:</p>

<pre>  http://www.soaplite.com/
</pre>
<p>The Server Side is based on Apache Axis2 (part of the ECaccess Gateway). Documentation is also available at the following place:</p>

<pre>  http://ws.apache.org/axis2/
</pre>
<p>If you have questions please contact: ecaccess@ecmwf.int</p>
<p>To download the latest ECMWF::ECaccess Perl Module please go to:</p>

<pre>  http://www.ecmwf.int/services/ecaccess/download/
</pre> <h2>AUTHOR</h2>
<p>Laurent Gougeon, &lt;Laurent.Gougeon@ecmwf.int&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by ECMWF (Laurent.Gougeon@ecmwf.int)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
