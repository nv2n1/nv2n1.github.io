---
title: "sane(7)"
name: "sane"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sane/"
description: "sane – Scanner Access Now Easy: API for accessing scanners"
---

<p>sane – Scanner Access Now Easy: API for accessing scanners</p>
 <h2>DESCRIPTION</h2>
<p><b>SANE</b> is an application programming interface (API) that provides standardized access to any raster image scanner hardware. The standardized interface makes it possible to write just one driver for each scanner device instead of one driver for each scanner and application.</p>
<p>While <b>SANE</b> is primarily targeted at a UNIX environment, the standard has been carefully designed to make it possible to implement the API on virtually any hardware or operating system.</p>
<p>This manual page provides a summary of the information available about <b>SANE</b>.</p>
<p>If you have trouble getting your scanner detected, read the PROBLEMS section.</p>
 <h2>TERMINOLOGY</h2>
<p>An application that uses the <b>SANE</b> interface is called a <b>SANE frontend.</b> A driver that implements the <b>SANE</b> interface is called a <b>SANE backend.</b> A <b>meta backend</b> provides some means to manage one or more other backends.</p>

 <h2>SOFTWARE PACKAGES</h2>
<p>The package <b>sane-backends</b> contains backends, documentation, networking support, and the command line frontend <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1). The frontends <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xcam/">xcam</a></b>(1), and <b><a href="/docs/linux/man/1-scanadf/">scanadf</a></b>(1) are included in the package <b>sane-frontends</b>. Both packages can be downloaded from the <b>SANE</b> homepage (<i>http://www.sane-project.org/</i>). Information about other frontends and backends can also be found on the <b>SANE</b> homepage.</p>
 <h2>GENERAL INFORMATION</h2>
<p>The following sections provide short descriptions and links to more information about several aspects of <b>SANE</b>. A name with a number in parenthesis (e.g. <b><a href="/docs/linux/man/5-sane-dll/">sane-dll</a></b>(5)) points to a manual page. In this case <i>man 5 sane-dll</i> will display the page. Entries like <i>/usr/share/doc/libsane/README</i> are references to text files that were copied to the <b>SANE</b> documentation directory (<i>/usr/share/doc/libsane/</i>) during installation. Everything else is a URL to a resource on the web.</p>

<dl> 
<dt><b>SANE homepage</b></dt> 
<dd>Information on all aspects of SANE including a tutorial and a link to the SANE FAQ can be found on the SANE homepage: <i>http://www.sane-project.org/</i>.</dd> 
<dt><b>SANE device lists</b></dt> 
<dd>The <b>SANE</b> device lists contain information about the status of <b>SANE</b> support for a specific device. If your scanner is not listed there (either supported or unsupported), please contact us. See section HOW CAN YOU HELP SANE for details. There are lists for specific releases of SANE, for the current development version and a search engine: <i>http://www.sane-project.org/sane-supported-devices.html</i>. The lists are also installed on your system at <i>/usr/share/doc/libsane/</i>.</dd> 
<dt><b>SANE mailing list</b></dt> 
<dd>There is a mailing list for the purpose of discussing the SANE standard and its implementations: sane-devel. Despite its name, the list is not only intended for developers, but also for users. There are also some more lists for special topics. However, for users, sane-devel is the right list. How to subscribe and unsubscribe: <i>http://www.sane-project.org/mailing-lists.html</i>.</dd> 
<dt><b>SANE IRC channel</b></dt> 
<dd>The IRC (Internet Relay Chat) channel #sane can be found on the Freenode network (irc.libera.chat). It's for discussing <b>SANE</b> problems, talking about development and general <b>SANE</b> related chatting. Before asking for help, please read the other documentation mentioned in this manual page. The channel's topic is also used for announcements of problems with SANE infrastructure (mailing lists, web server, etc.).</dd> 
<dt><b>Compiling and installing SANE</b></dt> 
<dd>Look at <i>/usr/share/doc/libsane/README</i> and the os-dependent README files for information about compiling and installing <b>SANE.</b></dd> 
<dt><b>SCSI configuration</b></dt> 
<dd>For information about various systems and SCSI controllers see <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5).</dd> 
<dt><b>USB configuration</b></dt> 
<dd>For information about USB configuration see <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5).  </dd>
</dl> <h2>FRONTENDS AND MISCELLANEOUS PROGRAMS</h2>
<dl> 
<dt><b>scanimage</b></dt> 
<dd>Command-line frontend. See <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1).</dd> 
<dt><b>saned</b></dt> 
<dd><b>SANE</b> network daemon that allows remote clients to access image acquisition devices available on the local host. See <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8).</dd> 
<dt><b>sane-find-scanner</b></dt> 
<dd>Command-line tool to find SCSI and USB scanners and determine their UNIX device files. See <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1).</dd>
</dl>
<p>Also, have a look at the <b>sane-frontends</b> package (which includes <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xcam/">xcam</a></b>(1), and <b><a href="/docs/linux/man/1-scanadf/">scanadf</a></b>(1)) and the frontend information page at <i>http://www.sane-project.org/sane-frontends.html</i>.</p>
 <h2>BACKENDS FOR SCANNERS</h2>
<dl> 
<dt><b>abaton</b></dt> 
<dd>Supports Abaton flatbed scanners such as the Scan 300/GS (8bit, 256 levels of gray) and the Scan 300/S (black and white, untested). See <b><a href="/docs/linux/man/5-sane-abaton/">sane-abaton</a></b>(5) for details.</dd> 
<dt><b>agfafocus</b></dt> 
<dd>Supports AGFA Focus scanners and the Siemens S9036 (untested). See <b><a href="/docs/linux/man/5-sane-agfafocus/">sane-agfafocus</a></b>(5) for details.</dd> 
<dt><b>apple</b></dt> 
<dd>Supports Apple flatbed scanners including the following scanners: AppleScanner, OneScanner and ColorOneScanner. See <b><a href="/docs/linux/man/5-sane-apple/">sane-apple</a></b>(5) for details.</dd> 
<dt><b>artec</b></dt> 
<dd>Supports several Artec/Ultima SCSI flatbed scanners as well as the BlackWidow BW4800SP and the Plustek 19200S. See <b><a href="/docs/linux/man/5-sane-artec/">sane-artec</a></b>(5) for details.</dd> 
<dt><b>artec_eplus48u</b></dt> 
<dd>Supports the Artec E+ 48U scanner and re-badged models like Tevion MD 9693, Medion MD 9693, Medion MD 9705 and Trust Easy Webscan 19200. See <b><a href="/docs/linux/man/5-sane-artec_eplus48u/">sane-artec_eplus48u</a></b>(5) for details.</dd> 
<dt><b>as6e</b></dt> 
<dd>Supports the Artec AS6E parallel port interface scanner. See <b><a href="/docs/linux/man/5-sane-as6e/">sane-as6e</a></b>(5) for details.</dd> 
<dt><b>avision</b></dt> 
<dd>Supports several Avision based scanners including the original Avision scanners (like AV 630, AV 620, ...) as well as the HP ScanJet 53xx and 74xx series, Fujitsu ScanPartner, some Mitsubishi and Minolta film-scanners. See <b><a href="/docs/linux/man/5-sane-avision/">sane-avision</a></b>(5) for details.</dd> 
<dt><b>bh</b></dt> 
<dd>Supports Bell+Howell Copiscan II series document scanners. See <b><a href="/docs/linux/man/5-sane-bh/">sane-bh</a></b>(5) for details.</dd> 
<dt><b>canon</b></dt> 
<dd>Supports the CanoScan 300, CanoScan 600, and CanoScan 2700F SCSI flatbed scanners. See <b><a href="/docs/linux/man/5-sane-canon/">sane-canon</a></b>(5) for details.</dd> 
<dt><b>canon630u</b></dt> 
<dd>Supports the CanoScan 630u and 636u USB scanners. See <b><a href="/docs/linux/man/5-sane-canon630u/">sane-canon630u</a></b>(5) for details.</dd> 
<dt><b>canon_dr</b></dt> 
<dd>Supports the Canon DR-Series ADF SCSI and USB scanners. See <b><a href="/docs/linux/man/5-sane-canon_dr/">sane-canon_dr</a></b>(5) for details.</dd> 
<dt><b>canon_lide70</b></dt> 
<dd>Supports the CanoScan LiDE 70 and 600 USB scanners. See <b><a href="/docs/linux/man/5-sane-canon_lide70/">sane-canon_lide70</a></b>(5) for details.</dd> 
<dt><b>canon_pp</b></dt> 
<dd>Supports the CanoScan FB330P, FB630P, N340P and N640P parallel port scanners. See <b><a href="/docs/linux/man/5-sane-canon_pp/">sane-canon_pp</a></b>(5) for details.</dd> 
<dt><b>cardscan</b></dt> 
<dd>Support for Corex Cardscan USB scanners. See <b><a href="/docs/linux/man/5-sane-cardscan/">sane-cardscan</a></b>(5) for details.</dd> 
<dt><b>coolscan coolscan2 coolscan3</b></dt> 
<dd>Supports Nikon Coolscan film-scanners. See <b><a href="/docs/linux/man/5-sane-coolscan/">sane-coolscan</a></b>(5), <b><a href="/docs/linux/man/5-sane-coolscan2/">sane-coolscan2</a></b>(5) and <b><a href="/docs/linux/man/5-sane-coolscan3/">sane-coolscan3</a></b>(5) for details.</dd> 
<dt><b>epjitsu</b></dt> 
<dd>Supports Epson-based Fujitsu USB scanners. See <b><a href="/docs/linux/man/5-sane-epjitsu/">sane-epjitsu</a></b>(5) for details.</dd> 
<dt><b>epson</b></dt> 
<dd>Old driver for Epson SCSI, parallel port and USB flatbed scanners. See <b><a href="/docs/linux/man/5-sane-epson/">sane-epson</a></b>(5) for details but try <b>epson2</b> first.</dd> 
<dt><b>epson2</b></dt> 
<dd>Newer driver for Epson SCSI, parallel port, network and USB flatbed scanners (try this before <b>epson</b> which is outdated). See <b><a href="/docs/linux/man/5-sane-epson2/">sane-epson2</a></b>(5) for details.</dd> 
<dt><b>escl</b></dt> 
<dd>Supports scanners through the eSCL protocol. See <b><a href="/docs/linux/man/5-sane-escl/">sane-escl</a></b>(5) for details.</dd> 
<dt><b>fujitsu</b></dt> 
<dd>Supports most Fujitsu SCSI and USB, flatbed and adf scanners. See <b><a href="/docs/linux/man/5-sane-fujitsu/">sane-fujitsu</a></b>(5) for details.</dd> 
<dt><b>genesys</b></dt> 
<dd>Supports several scanners based on the Genesys Logic GL646, GL841, GL843, GL847 and GL124 chips like the Medion 6471 and Hewlett-Packard 2300c. See <b><a href="/docs/linux/man/5-sane-genesys/">sane-genesys</a></b>(5) for details.</dd> 
<dt><b>gt68xx</b></dt> 
<dd>Supports scanners based on the Grandtech GT-6801 and GT-6816 chips like the Artec Ultima 2000 and several Mustek BearPaw CU and TA models. <br/> Some Genius, Lexmark, Medion, Packard Bell, Plustek, and Trust scanners are also supported. See <b><a href="/docs/linux/man/5-sane-gt68xx/">sane-gt68xx</a></b>(5) for details.</dd> 
<dt><b>hp</b></dt> 
<dd>Supports Hewlett-Packard ScanJet scanners which utilize SCL (Scanner Control Language by HP). See <b><a href="/docs/linux/man/5-sane-hp/">sane-hp</a></b>(5) for details.</dd> 
<dt><b>hpsj5s</b></dt> 
<dd>Supports the Hewlett-Packard ScanJet 5S scanner. See <b><a href="/docs/linux/man/5-sane-hpsj5s/">sane-hpsj5s</a></b>(5) for details.</dd> 
<dt><b>hp3500</b></dt> 
<dd>Supports the Hewlett-Packard ScanJet 3500 series. See <b><a href="/docs/linux/man/5-sane-hp3500/">sane-hp3500</a></b>(5) for details.</dd> 
<dt><b>hp3900</b></dt> 
<dd>Supports the Hewlett-Packard ScanJet 3900 series. See <b><a href="/docs/linux/man/5-sane-hp3900/">sane-hp3900</a></b>(5) for details.</dd> 
<dt><b>hp4200</b></dt> 
<dd>Supports the Hewlett-Packard ScanJet 4200 series. See <b><a href="/docs/linux/man/5-sane-hp4200/">sane-hp4200</a></b>(5) for details.</dd> 
<dt><b>hp5400</b></dt> 
<dd>Supports the Hewlett-Packard ScanJet 54XXC series. See <b><a href="/docs/linux/man/5-sane-hp5400/">sane-hp5400</a></b>(5) for details.</dd> 
<dt><b>hpljm1005</b></dt> 
<dd>Supports the Hewlett-Packard LaserJet M1005 scanner. See <b><a href="/docs/linux/man/5-sane-hpljm1005/">sane-hpljm1005</a></b>(5) for details.</dd> 
<dt><b>hs2p</b></dt> 
<dd>Supports the Ricoh IS450 family of SCSI scanners. See <b><a href="/docs/linux/man/5-sane-hs2p/">sane-hs2p</a></b>(5) for details.</dd> 
<dt><b>ibm</b></dt> 
<dd>Supports some IBM and Ricoh SCSI scanners. See <b><a href="/docs/linux/man/5-sane-ibm/">sane-ibm</a></b>(5) for details.</dd> 
<dt><b>kodak</b></dt> 
<dd>Supports some large Kodak scanners. See <b><a href="/docs/linux/man/5-sane-kodak/">sane-kodak</a></b>(5) for details.</dd> 
<dt><b>kodakaio</b></dt> 
<dd>Supports Kodak AiO printer/scanners. See <b><a href="/docs/linux/man/5-sane-kodakaio/">sane-kodakaio</a></b>(5) for details.</dd> 
<dt><b>kvs1025</b></dt> 
<dd>Supports Panasonic KV-S102xC scanners. See <b><a href="/docs/linux/man/5-sane-kvs1025/">sane-kvs1025</a></b>(5) for details.</dd> 
<dt><b>leo</b></dt> 
<dd>Supports the LEO S3 and the Across FS-1130, which is a re-badged LEO FS-1130 scanner. See <b><a href="/docs/linux/man/5-sane-leo/">sane-leo</a></b>(5) for details.</dd> 
<dt><b>lexmark</b></dt> 
<dd>Supports the Lexmark X1100 series of USB scanners. See <b><a href="/docs/linux/man/5-sane-lexmark/">sane-lexmark</a></b>(5) for details.</dd> 
<dt><b>lexmark_x2600</b></dt> 
<dd>Supports the Lexmark X2600 series of USB scanners. See <b>sane-lexmark_x2600</b>(5) for details.</dd> 
<dt><b>ma1509</b></dt> 
<dd>Supports the Mustek BearPaw 1200F USB flatbed scanner. See <b><a href="/docs/linux/man/5-sane-ma1509/">sane-ma1509</a></b>(5) for details.</dd> 
<dt><b>magicolor</b></dt> 
<dd>Supports the KONICA MINOLTA magicolor 1690MF multi-function printer/scanner/fax. See <b><a href="/docs/linux/man/5-sane-magicolor/">sane-magicolor</a></b>(5) for details.</dd> 
<dt><b>matsushita</b></dt> 
<dd>Supports some Panasonic KVSS high speed scanners. See <b><a href="/docs/linux/man/5-sane-matsushita/">sane-matsushita</a></b>(5) for details.</dd> 
<dt><b>microtek</b></dt> 
<dd>Supports &quot;second generation&quot; Microtek scanners with SCSI-1 command set. See <b><a href="/docs/linux/man/5-sane-microtek/">sane-microtek</a></b>(5) for details.</dd> 
<dt><b>microtek2</b></dt> 
<dd>Supports some Microtek scanners with a SCSI-2 command set. See <b><a href="/docs/linux/man/5-sane-microtek2/">sane-microtek2</a></b>(5) for details.</dd> 
<dt><b>mustek</b></dt> 
<dd>Supports most Mustek SCSI flatbed scanners including the Paragon and ScanExpress series and the 600 II N and 600 II EP (non-SCSI). Some Trust scanners are also supported. See <b><a href="/docs/linux/man/5-sane-mustek/">sane-mustek</a></b>(5) for details.</dd> 
<dt><b>mustek_pp</b></dt> 
<dd>Supports Mustek parallel port flatbed scanners. See <b><a href="/docs/linux/man/5-sane-mustek_pp/">sane-mustek_pp</a></b>(5) for details.</dd> 
<dt><b>mustek_usb</b></dt> 
<dd>Supports some Mustek ScanExpress USB flatbed scanners. See <b><a href="/docs/linux/man/5-sane-mustek_usb/">sane-mustek_usb</a></b>(5) for details.</dd> 
<dt><b>mustek_usb2</b></dt> 
<dd>Supports scanners using the SQ113 chipset like the Mustek BearPaw 2448 TA Pro USB flatbed scanner. See <b><a href="/docs/linux/man/5-sane-mustek_usb2/">sane-mustek_usb2</a></b>(5) for details.</dd> 
<dt><b>nec</b></dt> 
<dd>Supports the NEC PC-IN500/4C SCSI scanner. See <b><a href="/docs/linux/man/5-sane-nec/">sane-nec</a></b>(5) for details.</dd> 
<dt><b>niash</b></dt> 
<dd>Supports the Agfa Snapscan Touch and the HP ScanJet 3300c, 3400c, and 4300c USB flatbed scanners. See <b><a href="/docs/linux/man/5-sane-niash/">sane-niash</a></b>(5) for details.</dd> 
<dt><b>p5</b></dt> 
<dd>Supports the Primax PagePartner. See <b><a href="/docs/linux/man/5-sane-p5/">sane-p5</a></b>(5) for details.</dd> 
<dt><b>pie</b></dt> 
<dd>Supports Pacific Image Electronics (PIE) and Devcom SCSI flatbed scanners. See <b><a href="/docs/linux/man/5-sane-pie/">sane-pie</a></b>(5) for details.</dd> 
<dt><b>pixma</b></dt> 
<dd>Supports Canon PIXMA MP series (multi-function devices), Canon imageCLASS series (laser devices), Canon MAXIFY series and some Canon CanoScan series. See <b><a href="/docs/linux/man/5-sane-pixma/">sane-pixma</a></b>(5) for details.</dd> 
<dt><b>plustek</b></dt> 
<dd>Supports USB flatbed scanners that use the National Semiconductor LM983[1/2/3] chipset aka Merlin. Scanners using this LM983x chips include some models from Plustek, KYE/Genius, Hewlett-Packard, Mustek, Umax, Epson, and Canon. See <b><a href="/docs/linux/man/5-sane-plustek/">sane-plustek</a></b>(5) for details.</dd> 
<dt><b>plustek_pp</b></dt> 
<dd>Supports Plustek parallel port flatbed scanners using the Plustek ASIC P96001, P96003, P98001 and P98003, which includes some models from Plustek, KYE/Genius, Primax. See <b><a href="/docs/linux/man/5-sane-plustek_pp/">sane-plustek_pp</a></b>(5) for details.</dd> 
<dt><b>ricoh</b></dt> 
<dd>Supports the Ricoh flatbed scanners IS50 and IS60. See <b><a href="/docs/linux/man/5-sane-ricoh/">sane-ricoh</a></b>(5) for details.</dd> 
<dt><b>ricoh2</b></dt> 
<dd>Supports the Ricoh flatbed scanners: SG-3100SNw, SP-100SU, and SP-111SU. See <b><a href="/docs/linux/man/5-sane-ricoh2/">sane-ricoh2</a></b>(5) for details.</dd> 
<dt><b>s9036</b></dt> 
<dd>Supports Siemens 9036 flatbed scanners. See <b><a href="/docs/linux/man/5-sane-s9036/">sane-s9036</a></b>(5) for details.</dd> 
<dt><b>sceptre</b></dt> 
<dd>Supports the Sceptre S1200 flatbed scanner. See <b><a href="/docs/linux/man/5-sane-sceptre/">sane-sceptre</a></b>(5) for details.</dd> 
<dt><b>sharp</b></dt> 
<dd>Supports Sharp SCSI scanners. See <b><a href="/docs/linux/man/5-sane-sharp/">sane-sharp</a></b>(5) for details.</dd> 
<dt><b>sm3600</b></dt> 
<dd>Supports the Microtek ScanMaker 3600 USB scanner. See <b><a href="/docs/linux/man/5-sane-sm3600/">sane-sm3600</a></b>(5) for details.</dd> 
<dt><b>sm3840</b></dt> 
<dd>Supports the Microtek ScanMaker 3840 USB scanner. See <b><a href="/docs/linux/man/5-sane-sm3840/">sane-sm3840</a></b>(5) for details.</dd> 
<dt><b>snapscan</b></dt> 
<dd>Supports AGFA SnapScan flatbed scanners including some which are rebadged to other brands. See <b><a href="/docs/linux/man/5-sane-snapscan/">sane-snapscan</a></b>(5) for details.</dd> 
<dt><b>sp15c</b></dt> 
<dd>Supports the Fujitsu FCPA ScanPartner 15C flatbed scanner. See <b><a href="/docs/linux/man/5-sane-sp15c/">sane-sp15c</a></b>(5) for details.</dd> 
<dt><b>st400</b></dt> 
<dd>Supports the Siemens ST400 and ST800. See <b><a href="/docs/linux/man/5-sane-st400/">sane-st400</a></b>(5) for details.</dd> 
<dt><b>tamarack</b></dt> 
<dd>Supports Tamarack Artiscan flatbed scanners. See <b><a href="/docs/linux/man/5-sane-tamarack/">sane-tamarack</a></b>(5) for details.</dd> 
<dt><b>teco1 teco2 teco3</b></dt> 
<dd>Supports some TECO scanners, usually sold under the Relisys, Trust, Primax, Piotech, Dextra names. See <b><a href="/docs/linux/man/5-sane-teco1/">sane-teco1</a></b>(5), <b><a href="/docs/linux/man/5-sane-teco2/">sane-teco2</a></b>(5) and <b><a href="/docs/linux/man/5-sane-teco3/">sane-teco3</a></b>(5) for details.</dd> 
<dt><b>u12</b></dt> 
<dd>Supports USB flatbed scanners based on Plustek's ASIC 98003 (parallel-port ASIC) and a GeneSys Logics' USB-parport bridge chip like the Plustek OpticPro U(T)12. See <b><a href="/docs/linux/man/5-sane-u12/">sane-u12</a></b>(5) for details.</dd> 
<dt><b>umax</b></dt> 
<dd>Supports UMAX-SCSI-scanners and some Linotype Hell SCSI-scanners. See <b><a href="/docs/linux/man/5-sane-umax/">sane-umax</a></b>(5) for details.</dd> 
<dt><b>umax_pp</b></dt> 
<dd>Supports Umax parallel port flatbed scanners and the HP 3200C. See <b><a href="/docs/linux/man/5-sane-umax_pp/">sane-umax_pp</a></b>(5) for details.</dd> 
<dt><b>umax1200u</b></dt> 
<dd>Supports the UMAX Astra 1220U (USB) flatbed scanner (and also the UMAX Astra 2000U, sort of). See <b><a href="/docs/linux/man/5-sane-umax1220u/">sane-umax1220u</a></b>(5) for details.</dd> 
<dt><b>xerox_mfp</b></dt> 
<dd>Supports multiple Samsung-based Samsung, Xerox, and Dell scanners. See <b><a href="/docs/linux/man/5-sane-xerox_mfp/">sane-xerox_mfp</a></b>(5) for details.</dd>
</dl>
<p>Also, have a look at the backend information page at <i>http://www.sane-project.org/sane-supported-devices.html</i> and the list of projects in <i>/usr/share/doc/libsane/PROJECTS</i>.</p>
 <h2>BACKENDS FOR DIGITAL CAMERAS</h2>
<dl> 
<dt><b>dc210</b></dt> 
<dd>Supports the Kodak DC210 Digital Camera. See <b><a href="/docs/linux/man/5-sane-dc210/">sane-dc210</a></b>(5).</dd> 
<dt><b>dc240</b></dt> 
<dd>Supports the Kodak DC240 Digital Camera. See <b>dc240</b>(5).</dd> 
<dt><b>dc25</b></dt> 
<dd>Supports Kodak DC20/DC25 Digital Cameras. See <b>dc25</b>(5).</dd> 
<dt><b>dmc</b></dt> 
<dd>Supports the Polaroid Digital Microscope Camera. See <b>dmc</b>(5).</dd> 
<dt><b>gphoto2</b></dt> 
<dd>Supports digital cameras supported by the gphoto2 library package. (See <i>http://www.gphoto.org</i> for more information and a list of supported cameras.) Gphoto2 supports over 140 different camera models. However, please note that more development and testing is needed before all of these cameras will be supported by <b>SANE</b> backend. See <b>gphoto2</b>(5).</dd> 
<dt><b>qcam</b></dt> 
<dd>Supports Connectix QuickCam cameras. See <b>qcam</b>(5).</dd> 
<dt><b>stv680</b></dt> 
<dd>Supports webcams with a stv680 chip. See <b>stv680</b>(5) for details.</dd>
</dl>
<p>Also, have a look at the backend information page at <i>http://www.sane-project.org/sane-supported-devices.html</i> and the list of projects in <i>/usr/share/doc/libsane/PROJECTS</i>.</p>
 <h2>MISCELLANEOUS BACKENDS</h2>
<dl> 
<dt><b>dll</b></dt> 
<dd>Implements a <b>SANE</b> backend that provides access to an arbitrary number of other <b>SANE</b> backends by dynamic loading. See <b><a href="/docs/linux/man/5-sane-dll/">sane-dll</a></b>(5).</dd> 
<dt><b>net</b></dt> 
<dd>The <b>SANE</b> network daemon <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8) provides access to scanners located on different computers in connection with the <b><a href="/docs/linux/man/5-sane-net/">sane-net</a></b>(5) backend. See <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8).</dd> 
<dt><b>pnm</b></dt> 
<dd>PNM image reader pseudo-backend. The purpose of this backend is primarily to aid in debugging of <b>SANE</b> frontends. See <b><a href="/docs/linux/man/5-sane-pnm/">sane-pnm</a></b>(5).</dd> 
<dt><b>pint</b></dt> 
<dd>Supports scanners that use the <b>PINT</b> (Pint Is Not Twain) device driver. The <b>PINT</b> driver is being actively developed on the OpenBSD platform, and has been ported to a few other *NIX-like operating systems. See <b><a href="/docs/linux/man/5-sane-pint/">sane-pint</a></b>(5).</dd> 
<dt><b>test</b></dt> 
<dd>Tests frontends and the <b>SANE</b> installation. It provides test pictures and various test options. See <b><a href="/docs/linux/man/5-sane-test/">sane-test</a></b>(5).</dd> 
<dt><b>v4l</b></dt> 
<dd>Provides generic access to video cameras and similar equipment using the <b>V4L</b> (Video for Linux) API. See <b><a href="/docs/linux/man/5-sane-v4l/">sane-v4l</a></b>(5)<b>.</b></dd>
</dl>
<p>Also, have a look at the backend information page at <i>http://www.sane-project.org/sane-supported-devices.html</i> and the list of projects in <i>/usr/share/doc/libsane/PROJECTS</i>.</p>
 <h2>CHANGING THE TOP-LEVEL BACKEND</h2>
<p>By default, all <b>SANE</b> backends (drivers) are loaded dynamically by the <b>sane-dll</b> meta backend. If you have any questions about the dynamic loading, read <b><a href="/docs/linux/man/5-sane-dll/">sane-dll</a></b>(5). <b>SANE</b> frontends can also be linked to other backends directly by copying or linking a backend to <b>libsane.so</b> in <i>/usr/lib/x86_64-linux-gnu/sane</i>.</p> <h2>DEVELOPER'S DOCUMENTATION</h2>
<p>It's not hard to write a <b>SANE</b> backend. It can take some time, however. You should have basic knowledge of C and enough patience to work through the documentation and find out how your scanner works. Appended is a list of some documents that help to write backends and frontends.</p>
<p>The <b>SANE</b> standard defines the application programming interface (API) that is used to communicate between frontends and backends. It can be found at <i>http://sane-project.gitlab.io/standard/ .</i></p>
<p>There is some more information for programmers in <i>/usr/share/doc/libsane/backend-writing.txt</i>. Most of the internal <b>SANE</b> routines (<b>sanei</b>) are documented using doxygen: <i>http://www.sane-project.org/sanei/</i>. Before a new backend or frontend project is started, have a look at <i>/usr/share/doc/libsane/PROJECTS</i> for projects that are planned or not yet included into the <b>SANE</b> distribution and at our bug-tracking system: <i>http://www.http://www.sane-project.org/bugs.html</i>.</p>
<p>There are some links on how to find out about the protocol of a scanner: <i>http://www.meier-geinitz.de/sane/misc/develop.html</i>.</p>

<p>If you start writing a backend or frontend or any other part of <b>SANE,</b> please contact the sane-devel mailing list for coordination so that work is not duplicated.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/*.conf</i></dt> 
<dd>The backend configuration files.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-*.a</i></dt> 
<dd>The static libraries implementing the backends.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-*.so</i></dt> 
<dd>The shared libraries implementing the backends (present on systems that support dynamic loading).</dd> 
<dt><i>/usr/share/doc/libsane/*</i></dt> 
<dd><b>SANE</b> documentation: The READMEs, text files for backends etc.  </dd>
</dl> <h2>PROBLEMS</h2>
<p>If your device isn't found but you know that it is supported, make sure that it is detected by your operating system. For SCSI and USB scanners, use the <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1) utility. It prints one line for each scanner it has detected and some comments (#). If <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1) finds your scanner only as root but not as normal user, the permissions for the device files are not adjusted correctly. If the scanner isn't found at all, the operating system hasn't detected it and may need some help. Depending on the type of your scanner, read <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5) or <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5). If your scanner (or other device) is not connected over the SCSI bus or USB, read the backend's manual page for details on how to set it up.</p>
<p>Is your scanner detected by the operating system but not by <b>SANE</b>? Try <i>scanimage -L</i>. If the scanner is not found, check that the backend's name is mentioned in <i>/etc/sane.d/dll.conf</i>. Some backends are commented out by default. Remove the comment sign for your backend in this case. Also some backends aren't compiled at all if one of their prerequisites are missing. Examples include dc210, dc240, canon_pp, hpsj5s, gphoto2, pint, qcam, v4l, net, sm3600, snapscan, pnm. If you need one of these backends and it isn't available, read the build instructions in the <b>README</b> file and the individual manual pages of the backends.</p>
<p>Another reason for not being detected by <i>scanimage -L</i> may be a missing or incorrect configuration in the backend's configuration file. While <b>SANE</b> tries to automatically find most scanners, some can't be setup correctly without the intervention of the administrator. Also on some operating systems auto-detection may not work. Check the backend's manual page for details.</p>
<p>If your scanner is still not found, try setting the various environment variables that are available to assist in debugging. The environment variables are documented in the relevant manual pages. For example, to get the maximum amount of debug information when testing a Mustek SCSI scanner, set environment variables <b>SANE_DEBUG_DLL</b>, <b>SANE_DEBUG_MUSTEK</b>, and <b>SANE_DEBUG_SANEI_SCSI</b> to 128 and then invoke <i>scanimage -L</i>. The <b>SANE_DEBUG_DLL</b> messages tell if the <b><a href="/docs/linux/man/5-sane-mustek/">sane-mustek</a></b>(5) backend was found and loaded at all. The <b>SANE_DEBUG_MUSTEK</b> messages explain what the backend is doing while the <b>SANE_DEBUG_SCSI</b> debugging shows the low level handling. If you can't find out what's going on by checking the messages carefully, contact the sane-devel mailing list for help (see REPORTING BUGS below).</p>
<p>Now that your scanner is found by <i>scanimage -L</i>, try to do a scan: <i>scanimage &gt;image.pnm</i>. This command starts a scan for the default scanner with default settings. All the available options are listed by running <i>scanimage --help</i>. If scanning aborts with an error message, turn on debugging as mentioned above. Maybe the configuration file needs some tuning, e.g. to setup the path to a firmware that is needed by some scanners. See the backend's manual page for details. If you can't find out what's wrong, contact sane-devel.</p>
<p>To check that the <b>SANE</b> libraries are installed correctly you can use the test backend, even if you don't have a scanner or other <b>SANE</b> device:</p>
<dl> 
 
<dd>scanimage -d test -T</dd>
</dl>
<p>You should get a list of PASSed tests. You can do the same with your backend by changing &quot;test&quot; to your backend's name.</p>
<p>So now scanning with <b>scanimage (1)</b> works and you want to use one of the graphical frontends like <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1)<b>,</b> <b>xscanimage</b>(1)<b>, or</b> <b>quiteinsane</b>(1) but those frontends don't detect your scanner? One reason may be that you installed two versions of <b>SANE</b>. E.g. the version that was installed by your distribution in <i>/usr</i> and one you installed from source in <i>/usr/local/</i>. Make sure that only one version is installed. Another possible reason is, that your system's dynamic loader can't find the <b>SANE</b> libraries. For Linux, make sure that <i>/etc/ld.so.conf</i> contains <i>/usr/local/lib</i> and does <b>not</b> contain <i>/usr/local/lib/sane</i>. See also the documentation of the frontends.</p> <h2>HOW CAN YOU HELP SANE</h2>
<p>We appreciate any help we can get. Please have a look at our web page about contributing to <b>SANE</b>: <i>http://www.sane-project.org/contrib.html</i></p> <h2>CONTACT</h2>
<p>For reporting bugs or requesting new features, please use our bug-tracking system: <i>http://www.sane-project.org/bugs.html</i>. You can also contact the author of your backend directly. Usually the email address can be found in the <i>/usr/share/doc/libsane/AUTHORS</i> file or the backend's manpage. For general discussion about SANE, please use the <b>SANE</b> mailing list sane-devel (see <i>http://www.sane-project.org/mailing-lists.html</i> for details).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-saned/">saned</a></b>(8), <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b><a href="/docs/linux/man/5-sane-abaton/">sane-abaton</a></b>(5), <b><a href="/docs/linux/man/5-sane-agfafocus/">sane-agfafocus</a></b>(5), <b><a href="/docs/linux/man/5-sane-apple/">sane-apple</a></b>(5), <b><a href="/docs/linux/man/5-sane-artec/">sane-artec</a></b>(5), <b><a href="/docs/linux/man/5-sane-artec_eplus48u/">sane-artec_eplus48u</a></b>(5), <b><a href="/docs/linux/man/5-sane-as6e/">sane-as6e</a></b>(5), <b><a href="/docs/linux/man/5-sane-avision/">sane-avision</a></b>(5), <b><a href="/docs/linux/man/5-sane-bh/">sane-bh</a></b>(5), <b><a href="/docs/linux/man/5-sane-canon/">sane-canon</a></b>(5), <b><a href="/docs/linux/man/5-sane-canon630u/">sane-canon630u</a></b>(5), <b><a href="/docs/linux/man/5-sane-canon_dr/">sane-canon_dr</a></b>(5), <b><a href="/docs/linux/man/5-sane-canon_pp/">sane-canon_pp</a></b>(5), <b><a href="/docs/linux/man/5-sane-cardscan/">sane-cardscan</a></b>(5), <b><a href="/docs/linux/man/5-sane-coolscan/">sane-coolscan</a></b>(5), <b><a href="/docs/linux/man/5-sane-coolscan2/">sane-coolscan2</a></b>(5), <b><a href="/docs/linux/man/5-sane-coolscan3/">sane-coolscan3</a></b>(5), <b><a href="/docs/linux/man/5-sane-dc210/">sane-dc210</a></b>(5), <b><a href="/docs/linux/man/5-sane-dc240/">sane-dc240</a></b>(5), <b><a href="/docs/linux/man/5-sane-dc25/">sane-dc25</a></b>(5), <b><a href="/docs/linux/man/5-sane-dll/">sane-dll</a></b>(5), <b><a href="/docs/linux/man/5-sane-dmc/">sane-dmc</a></b>(5), <b><a href="/docs/linux/man/5-sane-epson/">sane-epson</a></b>(5), <b><a href="/docs/linux/man/5-sane-epson2/">sane-epson2</a></b>(5), <b><a href="/docs/linux/man/5-sane-escl/">sane-escl</a></b>(5), <b><a href="/docs/linux/man/5-sane-fujitsu/">sane-fujitsu</a></b>(5), <b><a href="/docs/linux/man/5-sane-genesys/">sane-genesys</a></b>(5), <b><a href="/docs/linux/man/5-sane-gphoto2/">sane-gphoto2</a></b>(5), <b><a href="/docs/linux/man/5-sane-gt68xx/">sane-gt68xx</a></b>(5), <b><a href="/docs/linux/man/5-sane-hp/">sane-hp</a></b>(5), <b><a href="/docs/linux/man/5-sane-hpsj5s/">sane-hpsj5s</a></b>(5), <b><a href="/docs/linux/man/5-sane-hp3500/">sane-hp3500</a></b>(5), <b><a href="/docs/linux/man/5-sane-hp3900/">sane-hp3900</a></b>(5), <b><a href="/docs/linux/man/5-sane-hp4200/">sane-hp4200</a></b>(5), <b><a href="/docs/linux/man/5-sane-hp5400/">sane-hp5400</a></b>(5), <b><a href="/docs/linux/man/5-sane-hpljm1005/">sane-hpljm1005</a></b>(5), <b><a href="/docs/linux/man/5-sane-ibm/">sane-ibm</a></b>(5), <b><a href="/docs/linux/man/5-sane-kodak/">sane-kodak</a></b>(5), <b><a href="/docs/linux/man/5-sane-leo/">sane-leo</a></b>(5), <b><a href="/docs/linux/man/5-sane-lexmark/">sane-lexmark</a></b>(5), <b>sane-lexmark_x2600</b>(5), <b><a href="/docs/linux/man/5-sane-ma1509/">sane-ma1509</a></b>(5), <b><a href="/docs/linux/man/5-sane-matsushita/">sane-matsushita</a></b>(5), <b><a href="/docs/linux/man/5-sane-microtek2/">sane-microtek2</a></b>(5), <b><a href="/docs/linux/man/5-sane-microtek/">sane-microtek</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek/">sane-mustek</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek_pp/">sane-mustek_pp</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek_usb/">sane-mustek_usb</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek_usb2/">sane-mustek_usb2</a></b>(5), <b><a href="/docs/linux/man/5-sane-nec/">sane-nec</a></b>(5), <b><a href="/docs/linux/man/5-sane-net/">sane-net</a></b>(5), <b><a href="/docs/linux/man/5-sane-niash/">sane-niash</a></b>(5), <b><a href="/docs/linux/man/5-sane-pie/">sane-pie</a></b>(5), <b><a href="/docs/linux/man/5-sane-pint/">sane-pint</a></b>(5), <b><a href="/docs/linux/man/5-sane-plustek/">sane-plustek</a></b>(5), <b><a href="/docs/linux/man/5-sane-plustek_pp/">sane-plustek_pp</a></b>(5), <b><a href="/docs/linux/man/5-sane-pnm/">sane-pnm</a></b>(5), <b><a href="/docs/linux/man/5-sane-qcam/">sane-qcam</a></b>(5), <b><a href="/docs/linux/man/5-sane-ricoh/">sane-ricoh</a></b>(5), <b><a href="/docs/linux/man/5-sane-ricoh2/">sane-ricoh2</a></b>(5), <b><a href="/docs/linux/man/5-sane-s9036/">sane-s9036</a></b>(5), <b><a href="/docs/linux/man/5-sane-sceptre/">sane-sceptre</a></b>(5), <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5), <b><a href="/docs/linux/man/5-sane-sharp/">sane-sharp</a></b>(5), <b><a href="/docs/linux/man/5-sane-sm3600/">sane-sm3600</a></b>(5), <b><a href="/docs/linux/man/5-sane-sm3840/">sane-sm3840</a></b>(5), <b><a href="/docs/linux/man/5-sane-snapscan/">sane-snapscan</a></b>(5), <b><a href="/docs/linux/man/5-sane-sp15c/">sane-sp15c</a></b>(5), <b><a href="/docs/linux/man/5-sane-st400/">sane-st400</a></b>(5), <b><a href="/docs/linux/man/5-sane-stv680/">sane-stv680</a></b>(5), <b><a href="/docs/linux/man/5-sane-tamarack/">sane-tamarack</a></b>(5), <b><a href="/docs/linux/man/5-sane-teco1/">sane-teco1</a></b>(5), <b><a href="/docs/linux/man/5-sane-teco2/">sane-teco2</a></b>(5), <b><a href="/docs/linux/man/5-sane-teco3/">sane-teco3</a></b>(5), <b><a href="/docs/linux/man/5-sane-test/">sane-test</a></b>(5), <b><a href="/docs/linux/man/5-sane-u12/">sane-u12</a></b>(5), <b><a href="/docs/linux/man/5-sane-umax1220u/">sane-umax1220u</a></b>(5), <b><a href="/docs/linux/man/5-sane-umax/">sane-umax</a></b>(5), <b><a href="/docs/linux/man/5-sane-umax_pp/">sane-umax_pp</a></b>(5), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/5-sane-v4l/">sane-v4l</a></b>(5), <b><a href="/docs/linux/man/5-sane-xerox_mfp/">sane-xerox_mfp</a></b>(5)</p>
 <h2>AUTHOR</h2>
<p>David Mosberger-Tang and many many more (see <i>/usr/share/doc/libsane/AUTHORS</i> for details). This man page was written by Henning Meier-Geinitz. Quite a lot of text was taken from the <b>SANE</b> standard, several man pages, and README files.</p>
