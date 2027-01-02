---
title: "plc(1)"
name: "plc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plc/"
description: "plc – Qualcomm Atheros Powerline Toolkit: tools to manage and control HomePlug 1.0 and HomePlug AV devices"
---

<p>plc – Qualcomm Atheros Powerline Toolkit: tools to manage and control HomePlug 1.0 and HomePlug AV devices</p>
 <h2>SYNOPSIS</h2>
<pre><code>A summary of Qualcomm Atheros Powerline Toolkit commands.</code></pre><h2>DESCRIPTION</h2>
<p><b>HomePlug 1.0</b> and <b>HomePlug AV</b> are industry standard protocols for powerline communications. Qualcomm Atheros manufactures a family of chipsets that conform to these standards and have various USB, PCI, Ethernet, MII, SPI and UART host interfaces.</p>

<p>The <b>HomePlug 1.0</b> protocol is based on IEEE-802.3, has ethertype 0x887B and uses special message formats.</p>

<p>The <b>HomePlug AV</b> protocol is based on IEEE-802.3, has ethertype 0x88E1 and special message formats. A subset of those message formats are left unspecified so that chipset vendors can define message formats for their own products. QCA vendor specific management message formats are described in the QCA HomePlugAV Firmware Technical Reference Manual. This toolkit uses these messages to communicate with QCA powerline devices. Customers may use the toolkit to send these messages, explore device behavior and develop their own applications.</p>

<p>Each program in the toolkit deals with a narrow aspect of QCA powerline device management but they can be called from shell scripts to perform complex tasks. With them, one can identify chipset hardware and firmware version, reset devices, flash devices, identify other QCA network devices, validate *.pib and *.nvm files, sniff HomePlug AV Ethernet frames, send generic Ethernet frames and so on.</p>

<p>The source code is designed to demonstrate and educate and may be modified without obligation to Qualcomm Atheros. The QCA Application Engineering Team would appreciate feedback concerning changes that improve the usability, reliability or efficiency. Keep in mind that these tools are supposed to be small and simple.</p>
 <h2>TOOLS</h2>
<p>There are many independent programs in this package. Significant ones are listed below. See <b>html/overview.html</b> for more information about the Atheros Powerline Toolkit.</p>

<dl> 
<dt><b>ampboot</b></dt> 
<dd>A command line utility to start, and optionally flash, newer Atheros Powerline Devices. It is an alternative to program <b>int6kboot</b> that may have additional options specific to the <b>AR7400</b>.  </dd> 
<dt><b>amphost</b></dt> 
<dd>A example embedded host emulator that responds to VS_HST_ACTION messages sent from a flash-less device to a local host processor. It can be used to investigate and verify device-to-host interaction. The Atheros embedded API can perform similar functionality in a production environment.  </dd> 
<dt><b>ampsnif</b></dt> 
<dd>A command line utility to enable or disable sniffer mode on an Atheros Powerline Device.  </dd> 
<dt><b>amptest</b></dt> 
<dd>A command line utility to download and execute a sequence of test applets to the local powerline device. It is not for general use because there are no interlocks to prevent loading images designed for other platforms or loading images in illogical order. It is an alternative to, and replacement for, program <b>int6ktest</b>.  </dd> 
<dt><b>amptool</b></dt> 
<dd>A basic device manager used to inspect and control Atheros powerline devices connected to the local host. It is similar to <b>int6k</b> but is specific to the <b>AR7400</b> chipsets.  </dd> 
<dt><b>ampwait</b></dt> 
<dd>A command line utility used to pause shell scripts at critical points where a device must be in a known state before proceeding. Typical cases involve waiting for device power off or reset, power on or restart and network device association.  </dd> 
<dt><b>ar8236mdioblock</b></dt> 
<dd>Produce an MDIO block from Atheros AR8236 special register instructions. The output is suitable for downloading to INT6x00 and AR7x00 powerline devices.  </dd> 
<dt><b>ar8236regedit</b></dt> 
<dd>Insert values into Atheros AR8236 special registers.  </dd> 
<dt><b>chknvm</b></dt> 
<dd>A command line utility that validates NVM files based on internal header information, filesize, checksums and other general characteristics. Optionally, it can be used to display all image headers within an NVM file or the firmware revision contained in the file.  </dd> 
<dt><b>chkpib</b></dt> 
<dd>A command line utility that validates PIB files based on internal header information, filesize, checksum, and other general characteristics. It can also be used to produce a text catalog of PIB files contained in a directory.  </dd> 
<dt><b>coqos_add</b></dt> 
<dd>CoQoS stream utility. No description.  </dd> 
<dt><b>coqos_info</b></dt> 
<dd>CoQoS stream utility. No description.  </dd> 
<dt><b>coqos_man</b></dt> 
<dd>CoQoS stream utility. No description.  </dd> 
<dt><b>coqos_mod</b></dt> 
<dd>CoQoS stream utility. No description.  </dd> 
<dt><b>coqos_rel</b></dt> 
<dd>CoQoS stream utility. No description.  </dd> 
<dt><b>efsu</b></dt> 
<dd>A utility to send freeform Ethernet frames. Frames are defined as text files containing hexadecimal byte codes having optional comments and whitespace. Comments and white space are stripped from the input file and the hexadecimal byte codes are transmitted as Ethernet frames.  </dd> 
<dt><b>ethcat</b></dt> 
<dd>Send on or more files to a remote UART-enabled powerline device using IEEE 802.2 Ethernet frames. Transmitted frames are assembled into a serial data stream and forwarded to the local host by the remote device.  </dd> 
<dt><b>fp</b></dt> 
<dd>A command line utility that prints the SHA256 digest for one or more files based on their content. Output can be used to compare files or identify files based solely on their content despite any filename changes.  </dd> 
<dt><b>getpib</b></dt> 
<dd>A command line utility for extracting data from a valid PIB file based on data offset, length and format. It is a companion to program <b>setpib</b>. Both programs are intended for use in shell scripts. Users must have some knowledge about the data they are extracting.  </dd> 
<dt><b>hpav</b></dt> 
<dd>An basic packet sniffer that displays incoming HomePlug AV protocol frames addressed to the host as they arrive. The program may be run in the background as a daemon.  </dd> 
<dt><b>hpavkey</b></dt> 
<dd>A HomePlug AV key generator. HomePlug AV devices use has keys for various purposes. This program converts one or more pass phrases, entered on the command line, to either DAKs, NMKs or NIDs. It is similar to <b>hpavkeys</b> but converts a limited number of pass phrases at one time.  </dd> 
<dt><b>hpavkeys</b></dt> 
<dd>A HomePlug AV key generator. This program is similar to <b>hpavkey</b> but converts large number of pass phrases, read from stdin, and converts them to either DAKs, NMKs or NIDs.  </dd> 
<dt><b>int6k</b></dt> 
<dd>A basic device manager used to inspect and control Atheros INT6x00 devices connected to the local host. It is similar to <b>amptool</b> and <b>plctool</b> but is implemented for <b>INT6000</b>, <b>INT6300</b> and <b>INT6400</b> devices only. Some options work on newer chipsets but others do not.  </dd> 
<dt><b>int6kbaud</b></dt> 
<dd>A command line utility to configure UART settings on a UART-enabled Atheros powerline device using the <b>ATBR</b> serial line command.  </dd> 
<dt><b>int6kboot</b></dt> 
<dd>A command line utility used to bootstrap powerline devices having no flash memory, blank flash memory or corrupted memory. It interacts with the Atheros BootLoader to configure SDRAM then download runtime firmware and PIB and start firmware execution. It can also be used to <b>force flash</b> blank or corrupted flash memory.  </dd> 
<dt><b>int6keth</b></dt> 
<dd>A command line utility to read and write device Ethernet PHY settings.  </dd> 
<dt><b>int6kf</b></dt> 
<dd>A basic flash utility used to initialize INT6300 devices having no flash memory, blank flash memory or corrupted memory. It interacts with the Atheros Boot Loader to download SDRAM configuration, runtime firmware and PIB. It can also be used to <b>force flash</b> blank or corrupted flash memory.  </dd> 
<dt><b>int6khost</b></dt> 
<dd>A example embedded host emulator that responds to VS_HST_ACTION messages sent from a flash-less device to a local host processor. It can be used to investigate and verify device-to-host interaction. The Atheros embedded API can perform similar functionality in a production environment.  </dd> 
<dt><b>int6khost64</b></dt> 
<dd>An updated version of <b>int6khost</b> that omits the needed for an external SDRAM configuration file. It takes advantage of the <b>memctl</b> applet included in the newer *.nvm files.  </dd> 
<dt><b>int6kid</b></dt> 
<dd>A command line utility to print the DAK or NMK read from one or more devices. It can be used in shell scripts to dynamically obtain device key values and insert them on the command line of other programs.  </dd> 
<dt><b>int6km</b></dt> 
<dd>A basic memory read utility used to inspect INT6x000 accessible SDRAM memory locations and mapped registers. Not all locations or registers are accessible.  </dd> 
<dt><b>int6kmdio</b></dt> 
<dd>Insert values into MDIO PHY address registers using an VS_MDIO_COMMAND message.  </dd> 
<dt><b>int6kmod</b></dt> 
<dd>A command line utility that downloads raw modules using a sequence of VS_MODULE_OPERATION messages.  </dd> 
<dt><b>int6kprobe</b></dt> 
<dd>A command line utility that detects and reports neighbor networks using the VS_DIAG_PROBE message.  </dd> 
<dt><b>int6krate</b></dt> 
<dd>A command line utility that reports computed PHY rates for a single device or all devices on a logical network. Output is designed for import into a spread sheet.  </dd> 
<dt><b>int6krule</b></dt> 
<dd>A command line utility used to format and send classification rules to a device. Classification rules are specified using symbolic names for actions, options, conditions and frame fields.  </dd> 
<dt><b>int6kstat</b></dt> 
<dd>A command line utility that prints device link statistics on stdout in a relatively undecorated format. Output is designed for easy interpretation by other programs.  </dd> 
<dt><b>int6ktest</b></dt> 
<dd>A command line utility to download and execute a series of test applets to the local powerline device. It is not for general use because there are no interlocks to prevent loading images designed for other platforms or loading images in illogical order.  </dd> 
<dt><b>int6kuart</b></dt> 
<dd>A command line utility to send serial line commands to a UART-enabled Atheros Powerline device. This program eliminates the need for terminal emulation software and can be used to download PIB and firmware files to a device over the serial line interface.  </dd> 
<dt><b>int6kwait</b></dt> 
<dd>A command line utility used to pause shell scripts at critical points where a device must be in a known state before proceeding. Typical cases involve waiting for device power off or reset, power on or restart and network device association.  </dd> 
<dt><b>mac2pw</b></dt> 
<dd>A device password generator that prints a range of MAC addresses and user passwords on stdout. It is an alternative to the Atheros Production Test System (PTS) DBBuilder Utility.  </dd> 
<dt><b>mac2pwd</b></dt> 
<dd>A device password generator that reads MAC addresses from one or more input files and prints addresses and passwords on stdout. It is an alternative to the Atheros Production Test System (PTS) DBBuilder utility.  </dd> 
<dt><b>mdioblock</b></dt> 
<dd>Produce an MDIO block from generic MDIO register instructions. The output is suitable for downloading to INT6x00 and AR7x00 powerline devices.  </dd> 
<dt><b>mdiodump</b></dt> 
<dd>Display a binary MDIO program file in human readable form.  </dd> 
<dt><b>mdiogen</b></dt> 
<dd>Generate a binary MDIO program file from a series of instruction macros. This program is for folks who know what they are doing. It has no man page or instructions for use.  </dd> 
<dt><b>mdustats</b></dt> 
<dd>Collect and display various MDU traffic statistics using the VS_MDU_TRAFFIC_STATS message.  </dd> 
<dt><b>modpib</b></dt> 
<dd>A basic command line PIB editor used to change the MAC, DAK and/or NMK of an existing PIB file. It can also be used to change the manufacturer string, network name and username strings.  </dd> 
<dt><b>mrgpib</b></dt> 
<dd>A command line utility to copy PIB settings from one PIB file to another where the PIB files have different PIB versions.  </dd> 
<dt><b>nvmmerge</b></dt> 
<dd>A command line utility to merge multiple applets or NVM files into a single NVM file.  </dd> 
<dt><b>nvmsplit</b></dt> 
<dd>A command line utility to split an NVM file into multiple NVM files each containing one image. The original NVM file is preserved.  </dd> 
<dt><b>odc</b></dt> 
<dd>An offset-driven hex compare utility for analyzing the difference between two files having a fixed structure. An offset definition file is required for proper use. This program has been superseded by program <b>pibcomp</b>.  </dd> 
<dt><b>odd</b></dt> 
<dd>An offset-driven hex dump utility for analyzing any binary file that has a fixed structured, such as an INT6000 PIB file or an INT5500 CFG file. An offset definition file is required for proper use. This program has been superseded by program <b>pibdump</b>.  </dd> 
<dt><b>odx</b></dt> 
<dd>An offset-driven XML generator used to convert an offset definition file, used by programs odc and odd, to an XML edit definition file used by program pxe.  </dd> 
<dt><b>pibdump</b></dt> 
<dd>Read a Qualcomm Atheros powerline parameter file and print an object driven dump on stdout. This program requires an object definition file.  </dd> 
<dt><b>pibcomp</b></dt> 
<dd>Read and compare two Qualcomm Atheros powerline parameter files and print an object driver dump for only those object that are different. This program requires and object definition file.  </dd> 
<dt><b>pibruin</b></dt> 
<dd>A classifier rule input utility used to insert multiple classifier rules into a pib file. Use program <b>pibrump</b> to read rules from another PIB file or create a rule file manually with any text editor. This program is an alternative to program <b>int6krule</b>.  </dd> 
<dt><b>pibrump</b></dt> 
<dd>A classifier rule dump utility used to read rules from a PIB file and print them in a format similar to the input for program <b>int6krule</b>. The output can be read directly by program <b>pibruin</b>.  </dd> 
<dt><b>plcboot</b></dt> 
<dd>A command line utility to start, and optionally flash, Qualcomm Atheros Powerline Devices. It is a newer version of program <b>ampboot</b> having options specific to the QCA6410, QCA7000 and AR7420 chipsets.  </dd> 
<dt><b>plchost</b></dt> 
<dd>A example embedded host emulator that responds to VS_HST_ACTION messages sent from a flash-less device to a local host processor. It can be used to investigate and verify device-to-host interaction. The Atheros embedded API can perform similar functionality in a production environment.  </dd> 
<dt><b>plcmod</b></dt> 
<dd>A command line utility that downloads raw modules using a sequence of VS_MODULE_OPERATION messages. This version can handle multiple module writes and modules exceeding 1400 bytes.  </dd> 
<dt><b>plcnets</b></dt> 
<dd>A powerline network enumerator that searches all host network interfaces for powerline devices and their neighbors.  </dd> 
<dt><b>plctool</b></dt> 
 
<dt><b>plctest</b></dt> 
<dd>A command line utility to download and execute a sequence of test applets to the local powerline device. It is not for general use because there are no interlocks to prevent loading images designed for other platforms or loading images in illogical order. It is a newer version of program <b>amptest</b>.  </dd> 
<dt><b>pskey</b></dt> 
<dd>Print the SHA256 digest for the amplitude make stored in a PIB file. The digest can be used as a fingerprint or signature for the prescaler set.  </dd> 
<dt><b>psin</b></dt> 
<dd>Read a prescaler file from stdin and replace the amplitude map stored in a PIB file.  </dd> 
<dt><b>psout</b></dt> 
<dd>Read a PIB file and print a prescaler file suitable for input using <b>psin</b> or the Windows Device Manager.  </dd> 
<dt><b>rkey</b></dt> 
<dd>A command line utility to generate distinct HomePlug AV compliant keys from a user defined keyfile that seeds the hash algorithm. It can be used to dynamically generate distinct keys inside shell scripts or create long lists of unique keys for use by other programs.  </dd> 
<dt><b>setnvm</b></dt> 
<dd>A command line utility to modify selected header parameters for all image within a given NVM file. This program can be used to translate legacy NVM files to contemporary NVM file and vice verse.  </dd> 
<dt><b>setpib</b></dt> 
<dd>A command line utility to insert arbitrary values into a PIB file based on data offset, length and format then compute a new PIB checksum. This program is a general purpose program intended for use in shell scripts but it requires detailed knowledge of PIB structure.  </dd> 
<dt><b>ttycat</b></dt> 
<dd>A command line utility to write one or more files to a serial device. This program is a convenient tool for testing Atheros UART-enabled powerline devices.  </dd> 
<dt><b>weeder</b></dt> 
<dd>A command line utility to set the programmable attenuators build into the Atheros Production Test System (PTS).  </dd>
</dl>
<p>There may be other programs added, from time to time, that are not listed here.</p>
 <h2>SEE ALSO</h2>
<p><b>amphost</b>(<b>1</b>), <b>ampinit</b>(<b>1</b>), <b>plcmod</b>(<b>1</b>), <b>amptest</b>(<b>1</b>), <b>amptool</b>(<b>1</b>), <b>ar8236regedit</b>(<b>1</b>), <b>chkpib</b>(<b>1</b>), <b>chknvm</b>(<b>1</b>), <b>coqos_add</b>(<b>1</b>), <b>coqos_info</b>(<b>1</b>), <b>coqos_man</b>(<b>1</b>), <b>coqos_mod</b>(<b>1</b>), <b>coqos_rel</b>(<b>1</b>), <b>efsu</b>(<b>1</b>), <b>efbu</b>(<b>1</b>), <b>getpib</b>(<b>1</b>), <b>hpav</b>(<b>1</b>), <b>hpavkey</b>(<b>1</b>), <b>hpavkeys</b>(<b>1</b>), <b>int6k</b>(<b>1</b>), <b>int6kbaud</b>(<b>1</b>), <b>int6kboot</b>(<b>1</b>), <b>int6keth</b>(<b>1</b>), <b>int6kf</b>(<b>1</b>), <b>int6khost</b>(<b>1</b>), <b>int6khost64</b>(<b>1</b>), <b>int6kid</b>(<b>1</b>), <b>int6km</b>(<b>1</b>), <b>int6kmdio</b>(<b>1</b>), <b>int6kmod</b>(<b>1</b>), <b>int6kprobe</b>(<b>1</b>), <b>int6krate</b>(<b>1</b>), <b>int6krule</b>(<b>1</b>), <b>int6kstat</b>(<b>1</b>), <b>int6ktest</b>(<b>1</b>), <b>int6kuart</b>(<b>1</b>), <b>int6kwait</b>(<b>1</b>), <b>mac2pw</b>(<b>1</b>), <b>mac2pwd</b>(<b>1</b>), <b>mdiodump</b>(<b>1</b>), <b>modpib</b>(<b>1</b>), <b>mrgpib</b>(<b>1</b>), <b>nvmmerge</b>(<b>1</b>), <b>nvmsplit</b>(<b>1</b>), <b>odc</b>(<b>1</b>), <b>odd</b>(<b>1</b>), <b>odx</b>(<b>1</b>), <b>pibdump</b>(<b>1</b>), <b>pibcomp</b>(<b>1</b>), <b>pibruin</b>(<b>1</b>), <b>pibrump</b>(<b>1</b>), <b>plcboot</b>(<b>1</b>), <b>plchost</b>(<b>1</b>), <b>plcmod</b>(<b>1</b>), <b>plcinit</b>(<b>1</b>), <b>plctest</b>(<b>1</b>), <b>plctool</b>(<b>1</b>), <b>plcrate</b>(<b>1</b>), <b>plcrate</b>(<b>1</b>), <b>plcwait</b>(<b>1</b>), <b>psin</b>(<b>1</b>), <b>pskey</b>(<b>1</b>), <b>psout</b>(<b>1</b>), <b>rkey</b>(<b>1</b>), <b>setnvm</b>(<b>1</b>), <b>setpib</b>(<b>1</b>), <b>ttycat</b>(<b>1</b>), <b>ttyrecv</b>(<b>1</b>), <b>ttysend</b>(<b>1</b>), <b>weeder</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Alex Vasquez <br/> Andy Barnes <br/> Bill Wike <br/> Charles Maier <br/> John Byron <br/> Mathieu Olivari <br/> Nathaniel Houghton <br/> Marc Bertola</p>
