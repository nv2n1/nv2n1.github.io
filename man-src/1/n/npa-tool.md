---
title: "npa-tool(1)"
name: "npa-tool"
section: "1"
letter: "n"
url: "/docs/linux/man/1-npa-tool/"
description: "npa-tool – displays information of an ID card or ePassport."
---

<p>npa-tool – displays information of an ID card or ePassport.</p> <h2>SYNOPSIS</h2>
<pre><code>npa-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>npa-tool</b> utility is used to display information stored on an ID card or on a passport and to perform some write and verification operations.</p>
<p>Extended Access Control version 2 is performed according to ICAO Doc 9303 or BSI TR-03110 so that an ICAO compliant machine readable travel document (MRTD) as well as EAC compliant ID cards, for example the German ID card (neuer Personalausweis, nPA), may be read.</p> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<p>Print help and exit.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Print version and exit.</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Causes <b>npa-tool</b> to be more verbose. Specify this flag several times to be more verbose.</p> <h3>Password Authenticated Connection Establishment (PACE)</h3>
<p><b>--pin</b> [<i>STRING</i>], <b>-p</b> [<i>STRING</i>]</p>
<p>Run PACE with (transport) eID-PIN.</p>
<p><b>--puk</b> [<i>STRING</i>], <b>-u</b> [<i>STRING</i>]</p>
<p>Run PACE with PUK.</p>
<p><b>--can</b> [<i>STRING</i>], <b>-c</b> [<i>STRING</i>]</p>
<p>Run PACE with Card Access Number (CAN).</p>
<p><b>--mrz</b> [<i>STRING</i>], <b>-m</b> [<i>STRING</i>]</p>
<p>Run PACE with Machine Readable Zone (MRZ). Enter the MRZ without newlines.</p>
<p><b>--env</b></p>
<p>Specify whether to use environment variables <b>PIN</b>, <b>PUK</b>, <b>CAN</b>, <b>MRZ</b>, and <b>NEWPIN</b>. You may want to clean your environment before enabling this. (default=off)</p> <h3>PIN management</h3>
<p><b>--new-pin</b> [<i>STRING</i>], <b>-N</b> [<i>STRING</i>]</p>
<p>Install a new PIN.</p>
<p><b>--resume</b>, <b>-R</b></p>
<p>Resume eID-PIN (uses CAN to activate last retry). (default=off)</p>
<p><b>--unblock</b>, <b>-U</b></p>
<p>Unblock PIN (uses PUK to activate three more retries). (default=off)</p> <h3>Terminal Authentication (TA) and Chip Authentication (CA)</h3>
<p><b>--cv-certificate</b> <i>FILENAME</i>, <b>-C</b> <i>FILENAME</i></p>
<p>Specify Card Verifiable (CV) certificate to create a certificate chain. The option can be given multiple times, in which case the order is important.</p>
<p><b>--cert-desc</b> <i>HEX_STRING</i></p>
<p>Certificate description to show for Terminal Authentication.</p>
<p><b>--chat</b> <i>HEX_STRING</i></p>
<p>Specify the Card Holder Authorization Template (CHAT) to use. If not given, it defaults to the terminal's CHAT. Use 7F4C0E060904007F000703010203530103 to trigger EAC on the CAT-C (Komfortleser).</p>
<p><b>--auxiliary-data</b> <i>HEX_STRING</i>, <b>-A</b> <i>HEX_STRING</i></p>
<p>Specify the terminal's auxiliary data. If not given, the default is determined by verification of validity, age and community ID.</p>
<p><b>--private-key</b> <i>FILENAME</i>, <b>-P</b> <i>FILENAME</i></p>
<p>Specify the terminal's private key.</p>
<p><b>--cvc-dir</b> <i>DIRECTORY</i></p>
<p>Specify where to look for the certificate of the Country Verifying Certification Authority (CVCA). If not given, it defaults to /home/fm/.local/etc/eac/cvc.</p>
<p><b>--x509-dir</b> <i>DIRECTORY</i></p>
<p>Specify where to look for the X.509 certificate. If not given, it defaults to /home/fm/.local/etc/eac/x509.</p>
<p><b>--disable-ta-checks</b></p>
<p>Disable checking the validity period of CV certificates. (default=off)</p>
<p><b>--disable-ca-checks</b></p>
<p>Disable passive authentication. (default=off)</p> <h3>Card application</h3>
<p><b>--application</b> <i>app</i></p>
<p>What application to select on the card, use eID for the electronic identification application and eMRTD for the ePassport application. (default=eID)</p> <h3>Read and write data groups</h3>
<p><b>--read-all-dgs</b></p>
<p>Read all available data groups.</p>
<p><b>--read-dg1</b></p>
<p>Read data group 1.</p>
<p><b>--read-dg2</b></p>
<p>Read data group 2.</p>
<p><b>--read-dg3</b></p>
<p>Read data group 3.</p>
<p><b>--read-dg4</b></p>
<p>Read data group 4.</p>
<p><b>--read-dg5</b></p>
<p>Read data group 5.</p>
<p><b>--read-dg6</b></p>
<p>Read data group 6.</p>
<p><b>--read-dg7</b></p>
<p>Read data group 7.</p>
<p><b>--read-dg8</b></p>
<p>Read data group 8.</p>
<p><b>--read-dg9</b></p>
<p>Read data group 9.</p>
<p><b>--read-dg10</b></p>
<p>Read data group 10.</p>
<p><b>--read-dg11</b></p>
<p>Read data group 11.</p>
<p><b>--read-dg12</b></p>
<p>Read data group 12.</p>
<p><b>--read-dg13</b></p>
<p>Read data group 13.</p>
<p><b>--read-dg14</b></p>
<p>Read data group 14.</p>
<p><b>--read-dg15</b></p>
<p>Read data group 15.</p>
<p><b>--read-dg16</b></p>
<p>Read data group 16.</p>
<p><b>--read-dg17</b></p>
<p>Read data group 17.</p>
<p><b>--read-dg18</b></p>
<p>Read data group 18.</p>
<p><b>--read-dg19</b></p>
<p>Read data group 19.</p>
<p><b>--read-dg20</b></p>
<p>Read data group 20.</p>
<p><b>--read-dg21</b></p>
<p>Read data group 21.</p>
<p><b>--write-dg17</b> <i>HEX_STRING</i></p>
<p>Write data group 17.</p>
<p><b>--write-dg18</b> <i>HEX_STRING</i></p>
<p>Write data group 18.</p>
<p><b>--write-dg19</b> <i>HEX_STRING</i></p>
<p>Write data group 19.</p>
<p><b>--write-dg20</b> <i>HEX_STRING</i></p>
<p>Write data group 20.</p>
<p><b>--write-dg21</b> <i>HEX_STRING</i></p>
<p>Write data group 21.</p> <h3>Verification of validity, age and community ID</h3>
<p><b>--verify-validity</b> <i>YYYYMMDD</i></p>
<p>Verify chip's validity with a reference date.</p>
<p><b>--older-than</b> <i>YYYYMMDD</i></p>
<p>Verify age with a reference date.</p>
<p><b>--verify-community</b> <i>HEX_STRING</i></p>
<p>Verify community ID with a reference ID.</p> <h3>Special options, not always useful</h3>
<p><b>--break</b>, <b>-b</b></p>
<p>Brute force PIN, CAN or PUK. Use together with options <b>-p</b>, <b>-a</b>, or <b>-u</b>. (default=off)</p>
<p><b>--translate</b> <i>FILENAME</i>, <b>-t</b> <i>FILENAME</i></p>
<p>Specify the file with APDUs of HEX_STRINGs to send through the secure channel. (default=`stdin')</p>
<p><b>--tr-03110v201</b></p>
<p>Force compliance to BSI TR-03110 version 2.01. (default=off)</p>
<p><b>--disable-all-checks</b></p>
<p>Disable all checking of fly-by-data. (default=off)</p> <h2>AUTHORS</h2>
<p><b>npa-tool</b> was written by Frank Morgner &lt;frankmorgner@gmail.com&gt;.</p>
