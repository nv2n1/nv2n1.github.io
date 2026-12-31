---
title: "tqsl(5)"
name: "tqsl"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tqsl/"
description: "TQSL – digitally sign amateur radio contact logs"
---

<p>TQSL – digitally sign amateur radio contact logs</p> <h2>SYNOPSIS</h2>
<p>tqsl -i [certificate-file]... tqsl -s [stationlocation]...</p><p>tqsl [OPTIONS] [log-file]...</p><h2>DESCRIPTION</h2>
<p><b>TrustedQSL</b> is a file format and set of procedures that is used to send digitally signed QSL information (logs of contacts between amateur radio operators). One notable service that makes use of TrustedQSL is ARRL's <i>Logbook of the World.</i></p>
<p>The <b>tqsl</b> program is used to digitally sign contact log files using a digital certificate. It is also used to generate requests for digital certificates and to store the resulting received digital certificates. (Certificates used to be handled by a separate program, <b>tqslcert</b>, but all functions are now handled by tqsl).</p>
<p>This manual page briefly documents the <b>tqsl</b> program. Complete documentation is also available:</p>
<p> <br/> <b>tqsl</b>: file:///usr/share/TrustedQSL/help/tqslapp/main.htm</p> <h2>OPTIONS</h2>
<p><b>tqsl</b> accepts these command line options:</p>

<dl> 
<dt><b>-a, --action= <i>action</i> [<b>abort</b>, <b>all</b>, <b>compliant</b>, or <b>ask</b> ]</b></dt> 
<dd>Specify a default dialog action when non-compliant QSOs are detected (these are cases with invalid callsigns, QSOs already uploaded, for examples. The option value <i>abort</i> causes TQSL to abort signing when an invalid QSO is processed. <i>all</i> causes all QSOs to be signed, ignoring errors. <i>compliant</i> indicates that invalid QSOs should be skipped, and <i>ask</i> asks the user how to proceed.  </dd> 
<dt><b>-b, --begindate= <i>begin_date</i> and -e, --enddate= <i>end_date</i></b></dt> 
<dd>Supply a start date and end date for QSOs to be signed. If present, any QSOs before the begin date will be ignored, and any after the end date will be ignored. If either begin or end are omitted, then the corresponding limit is ignored. You should specify <i>-d</i> with this option to suppress the normal date range dialog as these options will override the user-specified dates if given.  </dd> 
<dt><b>-c, --callsign= <i>callsign</i></b></dt> 
<dd>Specify the default callsign for log signing.  </dd> 
<dt><b>-d, --nodate</b></dt> 
<dd>Suppress date-range dialog. If present, the QSO date-range dialog will not be shown for files that follow this option on the command line.  </dd> 
<dt><b>-f,--verify=<i>option</i> [<b>ignore</b>, <b>reportl</b>, or <b>update</b> ]</b></dt> 
<dd>Specify QSO verification action for QTH details. This option controls how location information in an ADIF file is handled. Using <i>ignore</i> indicates that TQSL should ignore location data. Using <i>report</i> causes TQSL to report any discrepancies between the currently selected <i>Station Location</i> and the ADIF location information. Using <i>updaate</i> causes the new location details from the ADIF file to be used, overriding the <i>Station Location</i> details.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Displays command line usage summary.  </dd> 
<dt><b>-i, --import= filename</b></dt> 
<dd>Import a certificate - either a signed response (.tq6) or a certificate stored with a private key in PKCS#12 format (.p12).  </dd> 
<dt><b>-l, --location= <i>location_name</i></b></dt> 
<dd>Selects an existing station location. This location will be used for the commands that follow. If the station location doesn't exist, <b>tqsl</b> will just exit.  </dd> 
<dt><b>-n, --updates</b></dt> 
<dd>Check for updates to TQSL, the configuration file, and for certificate expiration.  </dd> 
<dt><b>-o, --outut= <i>output_file</i></b></dt> 
<dd>Writes the resulting signed log file to <i>output_file</i> instead of a default name based on the input <i>log-file</i> name.  </dd> 
<dt><b>-p, --password= <i>password</i></b></dt> 
<dd>Specify the pasphrase for the callsign certificate being used to sign a log.  </dd> 
<dt><b>-s, --editlocation location-name</b></dt> 
<dd>Add or edit station location. If there is a preceding -l option the specified location will be edited. If there is no preceding -l option, a new station location is being added.  </dd> 
<dt><b>-t, --diagnose= filename</b></dt> 
<dd>Open a diagnostic trace file at startup. This file will log internal TQSL function calls for debugging purposes.  </dd> 
<dt><b>-u, --upload</b></dt> 
<dd>Upload log file. If this argument is used, the input files will be signed then automatically uploaded to the Logbook of the World web site for processing.  </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display the version number of <b>tqsl</b> and exit.  </dd> 
<dt><b>-w, --wipe</b></dt> 
<dd>Delete the contact upload database. This should be used only for cases where that database has become corrupted, typically due to Oracle BerkeleyDB misbehavior.  </dd> 
<dt><b>-x,</b>--batch<b> (or) </b>-q,<b>--quiet</b></dt> 
<dd>Exit <b>tqsl</b>. If this argument is used it should be the last one on the command line. If this argument is not present, <b>tqsl</b> will begin normal operation after successfully processing all command-line arguments.  </dd> 
<dt><b>log-files</b></dt> 
<dd>Any command-line parameter that is not an option or an option's argument will be treated as the name of a log file (ADIF or Cabrillo) to be signed. The resulting signed file (.tq8) will be placed in the same directory as the log file, overwriting any existing .tq8 file of the same name. (Note: If this option is not preceded by a -l option that selects the station location to be used for signing, the Select Station Location for Signing dialog will be presented.) File names that contain spaces or other shell-special characters should be quoted in a manner suitable for the operating system and shell that's being used. If -u is used, the signed log is not saved to disk but is instead uploaded and submitted to Logbook of the World. <p>N.B.: If the private key needed to sign a log is protected by a password, the user will be prompted to supply that password for each file being signed.</p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>trustedqsl was written by &quot;American Radio Relay League, Inc.&quot; and the TrustedQSL authors. Please see the AUTHORS.txt file in the source distribution for a list of contributors.</p>
<p>This manual page was originally prepared by Kamal Mostafa &lt;kamal@whence.com&gt;, for the Debian project (and may be used by others).</p>
