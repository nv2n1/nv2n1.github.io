---
title: "gdcmscu(1)"
name: "gdcmscu"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdcmscu/"
description: "gdcmscu – Tool to execute a DICOM Query/Retrieve operation"
---

<p>gdcmscu – Tool to execute a DICOM Query/Retrieve operation</p> <h2>SYNOPSIS</h2>
<pre><code>gdcmscu [OPTION]...[OPERATION]...HOSTNAME...[PORT]...
Execute a DICOM Q/R operation to HOSTNAME, using port PORT (104 when not specified)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdcmscu</b> command line program is the tool to execute DICOM Query/Retrieve operation. It supports:</p>

<p>•C-ECHO (SCU)</p>

<p>•C-FIND (SCU)</p>

<p>•C-STORE (SCU)</p>

<p>•C-MOVE (SCU/SCP) C-MOVE operation are executed using two different ports (one for the SCU and one for the SCP).</p>
  <h2>OPTIONS</h2> <h3>specific options</h3> <pre>  -H --hostname    %s  Hostname.
  -p --port        %d  Port number.
     --aetitle     %s  Set calling AE Title.
     --call        %s  Set called AE Title.</pre> <h3>mode options</h3> <pre>     --echo           C-ECHO (default when none).
     --store          C-STORE.
     --find           C-FIND.
     --move           C-MOVE.</pre> <h3>C-STORE options</h3> <pre>  -i --input       %s   DICOM filename
  -r --recursive        recursively process (sub-)directories
     --store-query %s   Store constructed query in file</pre> <h3>C-FIND/C-MOVE options</h3> <pre>     --patientroot       C-FIND Patient Root Model.
     --studyroot         C-FIND Study Root Model.
     --patient           C-FIND Query on Patient Info (cannot be used with --studyroot).
     --study             C-FIND Query on Study Info.
     --series            C-FIND Query on Series Info.
     --image             C-FIND Query on Image Info.
     --key   %d,%d[=%s]  0123,4567=VALUE for specifying search criteria (wildcard allowed)
                         With --key, leave blank (ie, --key 10,20=&quot;&quot; or --key 10,20) to retrieve values</pre> <h3>C-MOVE options</h3> <pre>  -o --output    %s      DICOM filename / directory
     --port-scp  %d      Port for incoming associations
     --key   %d,%d[=%s   0123,4567=VALUE for specifying search criteria (wildcard not allowed)
                         Note that C-MOVE supports the same queries as C-FIND, but no wildcards are allowed</pre> <h3>general options</h3> <pre>  -h   --help
         print this help text and exit
  -v   --version
         print version information and exit
  -V   --verbose
         verbose mode (warning+error).
  -W   --warning
         warning mode, print warning information
  -E   --error
         error mode, print error information
  -D   --debug
         debug mode, print debug information
  -L   --log-file
         specify a filename where to write logs
  --queryhelp
         print query help</pre> <h3>environment variable</h3> <pre>  GDCM_ROOT_UID Root UID</pre> <h2>C-ECHO USAGE</h2>
<p><b>gdcmscu</b> is a great tool to test if a DICOM server is up. For example to send a C-ECHO to server dicom.example.com using port 104, use:</p>
 <pre>$ gdcmscu dicom.example.com</pre> <p>or if you prefer being explicit:</p>
 <pre>$ gdcmscu --echo dicom.example.com 104</pre> <p>Using basic security your DICOM server might require that you set the appropriate called AE-TITLE</p>
 <pre>$ gdcmscu --echo dicom.example.com 11112 --call SERVSCP</pre> <p>If you want to specify your own AE-TITLE (default is GDCMSCU), simply use:</p>
 <pre>$ gdcmscu --echo dicom.example.com 11112 --call SERVSCP --aetitle MYSCU</pre> <p>For example you could test on the DICOM server provided by DICOMObject team:</p>
 <pre>$ gdcmscu www.dicomserver.co.uk 11112</pre> <h2>C-STORE USAGE</h2>
<p>C-STORE is the operation that allow sending a DICOM file to a remote DICOM server. For instance to send a file called myfile.dcm</p>
 <pre>$ gdcmscu --store dicom.example.com 104 myfile.dcm</pre> <p>or if you prefer being explicit:</p>
 <pre>$ gdcmscu --store dicom.example.com 104 -i myfile.dcm</pre> <p>You can even send multiple files using the same association:</p>
 <pre>$ gdcmscu --store dicom.example.com 104 myfile1.dcm myfile2.dcm myfile3.dcm ...</pre> <h2>C-FIND USAGE</h2>
<p><b>gdcmscu</b> also allow querying a DICOM server. This is the C-FIND operation, for example to find all DICOM Instance where PatientsName match a particular pattern, usage is simply:</p>
 <pre>$ gdcmscu --find --patient dicom.example.com 11112 --patientroot --key 10,10,&quot;A*&quot;</pre> <p>We also support a DCMTK compatible convention:</p>
 <pre>$ gdcmscu --find --patient dicom.example.com 11112 --patientroot --key 10,10=&quot;A*&quot;</pre> <p>When an attribute is set without a value it will be part of the output result:</p>
 <pre>$ gdcmscu --find --patient dicom.example.com 11112 --call MI2B2 --patientroot -k 10,10=&quot;A*&quot; -k 10,20</pre> <h2>C-MOVE USAGE</h2>
<p>C-MOVE is the operation to retrieve a DICOM instance from a remote DICOM server. Most of the time, it is a subsequent operation after a C-FIND query. To retrieve a DICOM instance where PatientID is ABCD1234, simply execute:</p>
 <pre>$ gdcmscu --move --patient --aetitle ACME1 --call ACME_STORE dicom.example.com 5678 --patientroot -k 10,20=&quot;ABCD1234&quot; --port-scp 1234</pre> <p>WARNING For this operation to work you need information from the DICOM server you are communicating with. Only the DICOM server you are sending a C-MOVE query will be responsible for sending back incoming associations (the actual C-STORE SCP). Therefore you need to make sure that you mapping of (AE-TITLE,PortNumber) is properly set on the DICOM server side as well as the port for incoming association (–port-scp).</p>
<p><b>gdcmscu</b> does not currently support external C-STORE association (C-STORE request sent to an external SCP application).</p> <h2>PATIENTROOT NOTES</h2>
<p>The flag –patientroot is just simply a wrapper around the syntax –key 8,52=PATIENT For instance one would write using DCMTK syntax:</p>
 <pre>$ findscu --patient dicom.example.com 11112 --key 8,52=PATIENT --key 10,10=&quot;F*&quot;</pre> <p>This would become using GDCM syntax:</p>
 <pre>$ gdcmscu --find --patient dicom.example.com 11112 --patientroot --key 10,10=&quot;F*&quot;</pre> <h2>DEBUGGING</h2>
<p>This is sometime difficult to investigate why a connection to a remote DICOM server cannot be done. Some recommendations follows:</p>
<p>Always try to do a simple C-ECHO at first. If you cannot get the C-ECHO to work none of the other operations will work</p>
<p>Before trying to a C-MOVE operation, make sure you can execute the C-FIND equivalent query first.</p>
<p>When doing a C-MOVE operation you really need to communicate with the PACS admin as the C-MOVE operation is different from the other lower level operation such as HTTP/GET. When doing a C-MOVE, the server will communicate back using another channel (could be different port) using it's internal database to map an AE-TITLE back to the destination IP.</p>
<p>Indeed the C-MOVE operation by design does not always use your incoming IP address to send back the resulting dataset. Instead it uses a mapping of AE-TITLE to IP address to send back any results. So pay particular attention to the spelling of your AE-TITLE and your incoming port (which may be different from the port to connect to the server).</p> <h2>PORT WARNING</h2>
<p>Watch out that port ranging [1-1024] are reserved for admin and not easily accessible unless granted special privileges. Therefore the default 104 DICOM port might not be accessible to all your users.</p> <h2>C-STORE WARNINGS</h2>
<p>When constructing a C-STORE operation, gdcmscu will always use the Media Storage SOP Class UID as found in the file to be sent. For encapsulated DICOM file (eg. RLE Lossless) the receiving SCP server might not support this compression and will legitimately refuse the C-STORE operation. In this case users have to manually convert to a non-compressed form this particular file:</p>
 <pre>$ gdcmconv --raw compressed.dcm non_compressed.dcm</pre> <h2>C-MOVE WARNINGS</h2>
<p>At the moment <b>gdcmscu</b> only supports non-compressed transfer syntax. It will always request DataSet using Implicit VR Little Endian Transfer Syntax during a C-MOVE operation (both incoming and outgoing associations). This make gdcmscu –move equivalent to DCMTK movescu syntax:</p>
 <pre>$ movescu -xi +xi ...</pre> <h2>C-FIND IMAGE LEVEL (COMPOSITE OBJECT INSTANCE)</h2>
<p>One should pay attention that gdcmscu –find and findscu are not completely equivalent. Using gdcmscu –find, all Unique Keys will be added automatically. One can therefore execute something like this:</p>
 <pre>$ gdcmscu --find --patientroot --image --key 8,18=1.2.3.4.5.6 dicom.example.com 11112</pre> <p>instead of the more explicit form</p>
 <pre>$ gdcmscu --find --patientroot --image --key 8,18=1.2.3.4.5.6 dicom.example.com 11112 --key 10,20 --key 20,d --key 20,e</pre> <p>This would also be equivalent to:</p>
 <pre>$ findscu --patient --key 8,52=IMAGE --key 8,18=1.2.3.4.5.6 dicom.example.com 11112 --key 10,20 --key 20,d --key 20,e</pre> <h2>STORING THE QUERY</h2>
<p>It is also possible to store the query:</p>
 <pre>gdcmscu --find --patient --patientroot dicom.example.com 11112 --key 10,20=&quot;*&quot; --key 10,10 --store-query query.dcm</pre> <p>One can then check the DataSet values send for the query:</p>
 <pre>$ gdcmdump query.dcm
# Dicom-File-Format
# Dicom-Meta-Information-Header
# Used TransferSyntax:
# Dicom-Data-Set
# Used TransferSyntax: 1.2.840.10008.1.2
(0008,0005) ?? (CS) [ISO_IR 192]                                  # 10,1-n Specific Character Set
(0008,0052) ?? (CS) [PATIENT ]                                    # 8,1 Query/Retrieve Level
(0010,0010) ?? (PN) (no value)                                    # 0,1 Patient's Name
(0010,0020) ?? (LO) [* ]                                          # 2,1 Patient ID</pre> <p>The Specific Character Set was set to “ISO_IR 192” as the locale encoding of the system was found automatically by gdcmscu to be UTF-8.</p>
<p>This means that the following command line will properly setup the Query with the appropriate Charset to be executed correctly:</p>
 <pre>$ gdcmscu --find --patient --patientroot dicom.example.com 11112 --key 10,10=&quot;*Jérôme*&quot;</pre> <p>The query is always executed on the server side (SCP), some implementations does not support string matching with different Character Set.</p> <h2>DICOM PUBLIC SERVERS</h2>
<p>An up to date list of DICOM Public Servers can be found at:</p>
<p><b>http://www.dclunie.com/medical-image-faq/html/part8.html#DICOMPublicServers</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdcmconv/">gdcmconv</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Mathieu Malaterre</b></p>
<p>Main developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2011 Mathieu Malaterre</p>
