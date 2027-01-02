---
title: "bladeRF-cli(1)"
name: "bladerf-cli"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bladerf-cli/"
description: "bladeRF-cli – command line interface and test utility"
---

<p>bladeRF-cli – command line interface and test utility</p> <h2>SYNOPSIS</h2>
<pre><code>bladeRF-cli &lt;options&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>bladeRF-cli</b> utility is used to flash firmware files, load FPGA bitstreams, and perform other tasks on the nuand bladeRF software-defined radio system.</p>
<p>For more information on obtaining or building firmware files and FPGA bitstreams, please visit http://nuand.com/.</p>
<p>bladeRF command line interface and test utility (1.10.0-0.2025.10-2)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--device</b> &lt;device&gt;</dt> 
<dd>Use the specified bladeRF device.</dd> 
<dt><b>-f</b>, <b>--flash-firmware</b> &lt;file&gt;</dt> 
<dd>Write the provided FX3 firmware file to flash.</dd> 
<dt><b>-l</b>, <b>--load-fpga</b> &lt;file&gt;</dt> 
<dd>Load the provided FPGA bitstream.</dd> 
<dt><b>-L</b>, <b>--flash-fpga</b> &lt;file&gt;</dt> 
<dd>Write the provided FPGA image to flash for autoloading. Use <b>-L</b> X or <b>--flash-fpga</b> X to disable FPGA autoloading.</dd> 
<dt><b>-p</b>, <b>--probe</b></dt> 
<dd>Probe for devices, print results, then exit. A non-zero return status will be returned if no devices are available.</dd> 
<dt><b>-e</b>, <b>--exec</b> &lt;command&gt;</dt> 
<dd>Execute the specified interactive mode command. Multiple <b>-e</b> flags may be specified. The commands will be executed in the provided order.</dd> 
<dt><b>-s</b>, <b>--script</b> &lt;file&gt;</dt> 
<dd>Run provided script.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Enter interactive mode.</dd> 
<dt><b>--lib-version</b></dt> 
<dd>Print libbladeRF version and exit.</dd> 
<dt><b>-v</b>, <b>--verbosity</b> &lt;level&gt;</dt> 
<dd>Set the libbladeRF verbosity level. Levels, listed in increasing verbosity, are:</dd> 
<dt>critical, error, warning,</dt> 
<dd>info, debug, verbose</dd> 
<dt><b>--version</b></dt> 
<dd>Print CLI version and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help text.</dd> 
<dt><b>--help-interactive</b></dt> 
<dd>Print help information for all interactive commands.</dd>
</dl> <h3>Notes:</h3>
<dl> 
 
<dd>The <b>-d</b> option takes a device specifier string. See the bladerf_open() documentation for more information about the format of this string.</dd> 
 
<dd>If the <b>-d</b> parameter is not provided, the first available device will be used for the provided command, or will be opened prior to entering interactive mode.</dd> 
 
<dd>Commands are executed in the following order:</dd> 
 
<dd>Command line options, <b>-e</b> &lt;command&gt;, script commands, interactive mode commands.</dd> 
 
<dd>When running 'rx/tx start' from a script or via <b>-e</b>, ensure these commands are later followed by 'rx/tx wait [timeout]' to ensure the program will not attempt to exit before reception/transmission is complete.</dd>
</dl> <h2>INTERACTIVE COMMANDS</h2>
<p>bladeRF-cli supports a scriptable interactive mode. Run <b>bladeRF-cli --interactive</b> to enter this mode. Type &quot;<b>help</b>&quot; for a listing of all commands, or &quot;<b>help &lt;command&gt;</b>&quot; for more information about &lt;command&gt;.</p> <h3>calibrate</h3>
<p>Usage: calibrate &lt;operation&gt; [options]</p>
<p>Perform the specified transceiver calibration operation.</p>
<p>Available operations:</p>
<dl> 
<dt>•</dt> 
<dd>LMS internal DC offset auto-calibrations</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>calibrate lms [show]</dd> 
<dt>•</dt> 
<dd>calibrate lms tuning [value]</dd> 
<dt>•</dt> 
<dd>calibrate lms txlpf [&lt;I filter&gt; &lt;Q filter&gt;]</dd> 
<dt>•</dt> 
<dd>calibrate lms rxlpf [&lt;I filter&gt; &lt;Q filter&gt;]</dd> 
<dt>•</dt> 
<dd>calibrate lms rxvga2 [&lt;DC ref&gt; &lt;I1&gt; &lt;Q1&gt; &lt;I2&gt; &lt;Q2&gt;]</dd>
</dl>
<p>Perform the specified auto-calibration, or all of them if none are provided. When values are provided, these are used instead of the results of the auto-calibration procedure. Use lms show to read and print the current LMS calibration values.</p>
<p>For rxvga2, I1 and Q1 are the Stage 1 I and Q components respectively, and I2 and Q2 are the Stage 2 I and Q components.</p> <dl> 
<dt>•</dt> 
<dd>RX and TX I/Q DC offset correction parameter calibration</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>calibrate dc &lt;rx|tx&gt; [&lt;I&gt; &lt;Q&gt;]</dd> 
<dt>•</dt> 
<dd>calibrate dc &lt;rxtx&gt;</dd>
</dl>
<p>Calibrate the DC offset correction parameters for the current frequency and gain settings. If a I/Q values are provided, they are applied directly. cal rxtx is shorthand for cal rx followed by cal tx.</p> <dl> 
<dt>•</dt> 
<dd>RX and TX I/Q balance correction parameter calibration</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>calibrate iq &lt;rx|tx&gt; &lt;gain|phase&gt; &lt;value&gt;</dd>
</dl>
<p>Set the specified IQ gain or phase balance parameters.</p> <dl> 
<dt>•</dt> 
<dd>Generate RX or TX I/Q DC correction parameter tables</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>calibrate table dc &lt;rx|tx&gt; [&lt;f_min&gt; &lt;f_max&gt; [f_inc]]</dd>
</dl>
<p>Generate and write an I/Q correction parameter table to the current working directory, in a file named &lt;serial&gt;_dc_&lt;rx|tx&gt;.tbl. f_min and f_max are min and max frequencies to include in the table. f_inc is the frequency increment.</p>
<p>By default, tables are generated over the entire frequency range, in 10 MHz steps.</p> <dl> 
<dt>•</dt> 
<dd>Generate RX or TX I/Q DC correction parameter tables for AGC Look Up Table</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>calibrate table agc &lt;rx|tx&gt; [&lt;f_min&gt; &lt;f_max&gt; [f_inc]]</dd>
</dl>
<p>Similar usage as calibrate table dc except the call will set gains to the AGC's base gain value before running calibrate table dc.</p> <h3>clear</h3>
<p>Usage: clear</p>
<p>Clears the screen.</p> <h3>echo</h3>
<p>Usage: echo [arg 1] [arg 2] ... [arg n]</p>
<p>Echo each argument on a new line.</p> <h3>erase</h3>
<p>Usage: erase &lt;offset&gt; &lt;count&gt;</p>
<p>Erase specified erase blocks SPI flash.</p>
<dl> 
<dt>•</dt> 
<dd>&lt;offset&gt; - Erase block offset</dd> 
<dt>•</dt> 
<dd>&lt;count&gt; - Number of erase blocks to erase</dd>
</dl> <h3>flash_backup</h3>
<p>Usage: flash_backup &lt;file&gt; (&lt;type&gt; | &lt;address&gt; &lt;length&gt;)</p>
<p>Back up flash data to the specified file. This command takes either two or four arguments. The two-argument invocation is generally recommended for non-development use.</p>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>&lt;type&gt; - Type of backup.</dd>
</dl> <p>This selects the appropriate address and length values based upon the selected type.</p>
<p>Valid options are:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Option</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">cal</td> <td>Calibration data</td> </tr> <tr> <td style="text-align: right;">fw</td> <td>Firmware</td> </tr> <tr> <td style="text-align: right;">fpga40</td> <td>Metadata and bitstream for 40 kLE FPGA</td> </tr> <tr> <td style="text-align: right;">fpga115</td> <td>Metadata and bitstream for 115 kLE FPGA</td> </tr> <tr> <td style="text-align: right;">fpgaA4</td> <td>Metadata and bitstream for 49 kLE (A4) FPGA</td> </tr> <tr> <td style="text-align: right;">fpgaA5</td> <td>Metadata and bitstream for 77 kLE (A5) FPGA</td> </tr> <tr> <td style="text-align: right;">fpgaA9</td> <td>Metadata and bitstream for 301 kLE (A9) FPGA</td> </tr>
</table> <dl> 
<dt>•</dt> 
<dd>&lt;address&gt; - Address of data to back up. Must be erase block-aligned.</dd> 
<dt>•</dt> 
<dd>&lt;len&gt; - Length of region to back up. Must be erase block-aligned.</dd>
</dl>
<p>Note: When an address and length are provided, the image type will default to raw.</p>
<p>Examples:</p>
<dl> 
<dt>•</dt> 
<dd>flash_backup cal.bin cal</dd>
</dl> <p>Backs up the calibration data region.</p> <dl> 
<dt>•</dt> 
<dd>flash_backup cal_raw.bin 0x30000 0x10000</dd>
</dl> <p>Backs up the calibration region as a raw data image.</p> <h3>flash_image</h3>
<p>Usage: flash_image &lt;image&gt; [output options]</p>
<p>Print a flash image's metadata or create a new flash image. When provided with the name of a flash image file as the only argument, this command will print the metadata contents of the image.</p>
<p>The following options may be used to create a new flash image.</p>
<dl> 
<dt>•</dt> 
<dd>data=&lt;file&gt;</dd>
</dl> <p>File to containing data to store in the image.</p> <dl> 
<dt>•</dt> 
<dd>address=&lt;addr&gt;</dd>
</dl> <p>Flash address. The default depends upon type parameter.</p> <dl> 
<dt>•</dt> 
<dd>type=&lt;type&gt;</dd>
</dl> <p>Type of flash image. Defaults to raw.</p>
<p>Valid options are:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Option</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">cal</td> <td>Calibration data</td> </tr> <tr> <td style="text-align: right;">fw</td> <td>Firmware</td> </tr> <tr> <td style="text-align: right;">fpga40</td> <td>Metadata and bitstream for 40 kLE FPGA</td> </tr> <tr> <td style="text-align: right;">fpga115</td> <td>Metadata and bitstream for 115 kLE FPGA</td> </tr> <tr> <td style="text-align: right;">fpgaA4</td> <td>Metadata and bitstream for 49 kLE (A4) FPGA</td> </tr> <tr> <td style="text-align: right;">fpgaA5</td> <td>Metadata and bitstream for 77 kLE (A5) FPGA</td> </tr> <tr> <td style="text-align: right;">fpgaA9</td> <td>Metadata and bitstream for 301 kLE (A9) FPGA</td> </tr> <tr> <td style="text-align: right;">raw</td> <td>Raw data. The address and length parameters must be provided if this type is selected.</td> </tr>
</table> <dl> 
<dt>•</dt> 
<dd>serial=&lt;serial&gt;</dd>
</dl> <p>Serial # to store in image. Defaults to zeros.</p> <h3>flash_init_cal</h3>
<p>Usage: flash_init_cal &lt;fpga_size&gt; &lt;vctcxo_trim&gt; [&lt;output_file&gt;]</p>
<p>Create and write a new calibration data region to the currently opened device, or to a file. Be sure to back up calibration data prior to running this command. (See the flash_backup command.)</p>
<dl> 
<dt>•</dt> 
<dd>&lt;fpga_size&gt;</dd>
</dl> <p>Either 40 or 115, depending on the device model.</p> <dl> 
<dt>•</dt> 
<dd>&lt;vctcxo_trim&gt;</dd>
</dl> <p>VCTCXO/DAC trim value (0x0-0xffff)</p> <dl> 
<dt>•</dt> 
<dd>&lt;output_file&gt;</dd>
</dl> <p>File to write calibration data to. When this argument is provided, no data will be written to the device's flash.</p> <h3>flash_restore</h3>
<p>Usage: flash_restore &lt;file&gt; [&lt;address&gt; &lt;length&gt;]</p>
<p>Restore flash data from a file, optionally overriding values in the image metadata.</p>
<dl> 
<dt>•</dt> 
<dd>&lt;address&gt;</dd>
</dl> <p>Defaults to the address specified in the provided flash image file.</p> <dl> 
<dt>•</dt> 
<dd>&lt;length&gt;</dd>
</dl> <p>Defaults to length of the data in the provided image file.</p> <h3>fw_log</h3>
<p>Usage: fw_log [filename]</p>
<p>Read the contents of the device's firmware log and write it to the specified file. If no filename is specified, the log content is written to stdout.</p> <h3>help</h3>
<p>Usage: help [&lt;command&gt;]</p>
<p>Provides extended help, like this, on any command.</p> <h3>info</h3>
<p>Usage: info</p>
<p>Prints the following information about an opened device:</p>
<dl> 
<dt>•</dt> 
<dd>Serial number</dd> 
<dt>•</dt> 
<dd>VCTCXO DAC calibration value</dd> 
<dt>•</dt> 
<dd>FPGA size</dd> 
<dt>•</dt> 
<dd>Whether or not the FPGA is loaded</dd> 
<dt>•</dt> 
<dd>USB bus, address, and speed</dd> 
<dt>•</dt> 
<dd>Backend (Denotes which device interface code is being used.)</dd> 
<dt>•</dt> 
<dd>Instance number</dd>
</dl> <h3>jump_to_boot</h3>
<p>Usage: jump_to_boot</p>
<p>Clear out a FW signature word in flash and jump to FX3 bootloader.</p>
<p>The device will continue to boot into the FX3 bootloader across power cycles until new firmware is written to the device.</p> <h3>load</h3>
<p>Usage: load &lt;fpga|fx3&gt; &lt;filename&gt;</p>
<p>Load an FPGA bitstream or program the FX3's SPI flash.</p> <h3>xb</h3>
<p>Usage: xb &lt;board_model&gt; &lt;subcommand&gt; [parameters]</p>
<p>Enable or configure an expansion board.</p>
<p>Valid values for board_model:</p>
<dl> 
<dt>•</dt> 
<dd>100</dd>
</dl> <p>XB-100 GPIO expansion board</p> <dl> 
<dt>•</dt> 
<dd>200</dd>
</dl> <p>XB-200 LF/MF/HF/VHF transverter expansion board</p> <dl> 
<dt>•</dt> 
<dd>300</dd>
</dl> <p>XB-300 amplifier board</p> <p>Common subcommands:</p>
<dl> 
<dt>•</dt> 
<dd>enable</dd>
</dl> <p>Enable the XB-100, XB-200, or XB-300 expansion board.</p> <p>XB-200 subcommands:</p>
<dl> 
<dt>•</dt> 
<dd>filter [rx|tx] [50|144|222|custom|auto_1db|auto_3db]</dd>
</dl> <p>Selects the specified RX or TX filter on the XB-200 board. Below are descriptions of each of the filter options.</p>
<dl> 
<dt>•</dt> 
<dd>50</dd>
<dd> <pre>Select the 50-54 MHz (6 meter band) filter.
</pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>144</dd>
<dd> <pre>Select the 144-148 MHz (2 meter band) filter.
</pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>222</dd>
<dd> <pre>Select the 222-225 MHz (1.25 meter band) filter. Realistically,
this filter option is actually slightly wider, covering
206 MHz - 235 MHz.
</pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>custom</dd>
<dd> <pre>Selects the custom filter path. The user should connect a filter
along the corresponding FILT and FILT-ANT connections when using
this option.  Alternatively one may jumper the FILT and FILT-ANT
connections to achieve &quot;no filter&quot; for reception. (However, this is
_highly_ discouraged for transmissions.)
</pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>auto_1db</dd>
<dd> <pre>Automatically selects one of the above choices based upon frequency
and the filters' 1dB points. The custom path is used for cases
that are not associated with the on-board filters.
</pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>auto_3db</dd>
<dd> <pre>Automatically selects one of the above choices based upon frequency
and the filters' 3dB points. The custom path is used for cases
that are not associated with the on-board filters.
</pre> </dd></dl> <p>XB-300 subcommands:</p>
<dl> 
<dt>•</dt> 
<dd>&lt;pa|lna|aux&gt; [on|off]</dd>
</dl> <p>Enable or disable the power amplifier (PA), low-noise amplifier (lna) or auxiliary LNA (aux). The current state if the specified device is printed if [on|off] is not specified.</p>
<p>Note: The auxiliary path on the XB-300 is not populated with components by default; the aux control will have no effect upon the RX signal. This option is available for users to modify their board with custom hardware.</p> <dl> 
<dt>•</dt> 
<dd>&lt;pwr&gt;</dd>
</dl> <p>Read the current Power Detect (PDET) voltage and compute the output power.</p> <dl> 
<dt>•</dt> 
<dd>trx &lt;rx|tx&gt;</dd>
</dl> <p>The default XB-300 hardware configuration includes separate RX and TX paths. However, users wishing to use only a single antenna for TRX can do so via a modification to resistor population options on the XB-300 and use this command to switch between RX an TX operation. (See R8, R10, and R23 on the schematic.)</p> <p>Examples:</p>
<dl> 
<dt>•</dt> 
<dd>xb 200 enable</dd>
</dl> <p>Enables and configures the XB-200 transverter expansion board.</p> <dl> 
<dt>•</dt> 
<dd>xb 200 filter rx 144</dd>
</dl> <p>Selects the 144-148 MHz receive filter on the XB-200 transverter expansion board.</p> <dl> 
<dt>•</dt> 
<dd>xb 300 enable</dd>
</dl> <p>Enables and configures the use of GPIOs to interact with the XB-300. The PA and LNA will disabled by default.</p> <dl> 
<dt>•</dt> 
<dd>xb 300 lna on</dd>
</dl> <p>Enables the RX LNA on the XB-300. LED D1 (green) is illuminated when the LNA is enabled, and off when it is disabled.</p> <dl> 
<dt>•</dt> 
<dd>xb 300 pa off</dd>
</dl> <p>Disables the TX PA on the XB-300. LED D2 (blue) is illuminated when the PA is enabled, and off when it is disabled.</p> <h3>mimo</h3>
<p>Usage: mimo [master | slave]</p>
<p>Modify device MIMO operation.</p>
<p>IMPORTANT: This command is deprecated and has been superseded by &quot;print/set smb_mode&quot;. For usage text, run: &quot;set smb_mode&quot;</p> <h3>open</h3>
<p>Usage: open [device identifiers]</p>
<p>Open the specified device for use with successive commands. Any previously opened device will be closed.</p>
<p>The general form of the device identifier string is:</p>
<p>&lt;backend&gt;:[device=&lt;bus&gt;:&lt;addr&gt;] [instance=&lt;n&gt;] [serial=&lt;serial&gt;]</p>
<p>See the bladerf_open() documentation in libbladeRF for the complete device specifier format.</p> <h3>peek</h3>
<p>Usage: peek &lt;rfic|pll|dac|lms|si&gt; &lt;address&gt; [num_addresses]</p>
<p>The peek command can read any of the devices hanging off the FPGA. This includes the:</p>
<dl> 
<dt>•</dt> 
<dd>bladeRF 1: LMS6002D transceiver, VCTCXO trim DAC, Si5338 clock generator</dd> 
<dt>•</dt> 
<dd>bladeRF 2: AD9361 transceiver, VCTCXO trim DAC, ADF4002 frequency synthesizer</dd>
</dl>
<p>If num_addresses is supplied, the address is incremented by 1 and another peek is performed for that many addresses.</p>
<p>Valid Address Ranges:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Device</td> <td>Address Range</td> </tr> <tr> <td style="text-align: right;">rfic</td> <td>0 to 0x3F7 (1015)</td> </tr> <tr> <td style="text-align: right;">pll</td> <td>0 to 3</td> </tr> <tr> <td style="text-align: right;">dac</td> <td>0 to 255</td> </tr> <tr> <td style="text-align: right;">lms</td> <td>0 to 127</td> </tr> <tr> <td style="text-align: right;">si</td> <td>0 to 255</td> </tr>
</table>
<p>Example:</p>
<dl> 
<dt>•</dt> 
<dd>peek si ...</dd>
</dl> <h3>poke</h3>
<p>Usage: poke &lt;rfic|pll|dac|lms|si&gt; &lt;address&gt; &lt;data&gt;</p>
<p>The poke command can write any of the devices hanging off the FPGA. This includes the:</p>
<dl> 
<dt>•</dt> 
<dd>bladeRF 1: LMS6002D transceiver, VCTCXO trim DAC, Si5338 clock generator</dd> 
<dt>•</dt> 
<dd>bladeRF 2: AD9361 transceiver, VCTCXO trim DAC, ADF4002 frequency synthesizer</dd>
</dl>
<p>Valid Address Ranges:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Device</td> <td>Address Range</td> </tr> <tr> <td style="text-align: right;">rfic</td> <td>0 to 0x3F7 (1015)</td> </tr> <tr> <td style="text-align: right;">pll</td> <td>0 to 3</td> </tr> <tr> <td style="text-align: right;">dac</td> <td>0 to 255</td> </tr> <tr> <td style="text-align: right;">lms</td> <td>0 to 127</td> </tr> <tr> <td style="text-align: right;">si</td> <td>0 to 255</td> </tr>
</table>
<p>Example:</p>
<dl> 
<dt>•</dt> 
<dd>poke lms ...</dd>
</dl> <h3>print</h3>
<p>Usage: print [parameter]</p>
<p>The print command takes a parameter to print. Available parameters are listed below. If no parameter is specified, all parameters are printed.</p>
<p>Common parameters:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Parameter</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">bandwidth</td> <td>Bandwidth settings</td> </tr> <tr> <td style="text-align: right;">frequency</td> <td>Frequency settings</td> </tr> <tr> <td style="text-align: right;">agc</td> <td>Automatic gain control</td> </tr> <tr> <td style="text-align: right;">loopback</td> <td>Loopback settings</td> </tr> <tr> <td style="text-align: right;">rx_mux</td> <td>FPGA RX FIFO input mux setting</td> </tr> <tr> <td style="text-align: right;">gain</td> <td>Gain settings</td> </tr> <tr> <td style="text-align: right;">samplerate</td> <td>Samplerate settings</td> </tr> <tr> <td style="text-align: right;">trimdac</td> <td>VCTCXO Trim DAC settings</td> </tr> <tr> <td style="text-align: right;">tuning_mode</td> <td>Tuning mode settings</td> </tr> <tr> <td style="text-align: right;">hardware</td> <td>Low-level hardware status</td> </tr>
</table>
<p>BladeRF1-only parameters:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Parameter</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">gpio</td> <td>FX3 &lt;-&gt; FPGA GPIO state</td> </tr> <tr> <td style="text-align: right;">lnagain</td> <td>RX LNA gain, in dB (deprecated)</td> </tr> <tr> <td style="text-align: right;">rxvga1</td> <td>RXVGA1 gain, in dB (deprecated)</td> </tr> <tr> <td style="text-align: right;">rxvga2</td> <td>RXVGA2 gain, in dB (deprecated)</td> </tr> <tr> <td style="text-align: right;">txvga1</td> <td>TXVGA1 gain, in dB (deprecated)</td> </tr> <tr> <td style="text-align: right;">txvga2</td> <td>TXVGA2 gain, in dB (deprecated)</td> </tr> <tr> <td style="text-align: right;">sampling</td> <td>External or internal sampling mode</td> </tr> <tr> <td style="text-align: right;">smb_mode</td> <td>SMB clock port mode of operation</td> </tr> <tr> <td style="text-align: right;">vctcxo_tamer</td> <td>Current VCTCXO tamer mode</td> </tr> <tr> <td style="text-align: right;">xb_gpio</td> <td>Expansion board GPIO values</td> </tr> <tr> <td style="text-align: right;">xb_gpio_dir</td> <td>Expansion board GPIO direction (1=output, 0=input)</td> </tr>
</table>
<p>BladeRF2-only parameters:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Parameter</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">clock_sel</td> <td>System clock selection</td> </tr> <tr> <td style="text-align: right;">clock_out</td> <td>Clock output selection</td> </tr> <tr> <td style="text-align: right;">rssi</td> <td>Received signal strength indication</td> </tr> <tr> <td style="text-align: right;">clock_ref</td> <td>ADF4002 chip status</td> </tr> <tr> <td style="text-align: right;">refin_freq</td> <td>ADF4002 reference clock frequency</td> </tr> <tr> <td style="text-align: right;">biastee</td> <td>Current bias-tee status</td> </tr> <tr> <td style="text-align: right;">filter</td> <td>RFIC FIR filter selection</td> </tr>
</table> <h3>probe</h3>
<p>Usage: probe [strict]</p>
<p>Search for attached bladeRF device and print a list of results.</p>
<p>Without specifying strict, the lack of any available devices is not considered an error.</p>
<p>When provided the optional strict argument, this command will treat the situation where no devices are found as an error, causing scripts or lists of commands provided via the -e command line argument to terminate immediately.</p> <h3>quit</h3>
<p>Usage: quit</p>
<p>Exit the CLI.</p> <h3>recover</h3>
<p>Usage: recover [&lt;bus&gt; &lt;address&gt; &lt;firmware file&gt;]</p>
<p>Load firmware onto a device running in bootloader mode, or list all devices currently in bootloader mode.</p>
<p>With no arguments, this command lists the USB bus and address for FX3-based devices running in bootloader mode.</p>
<p>When provided a bus, address, and path to a firmware file, the specified device will be loaded with and begin executing the provided firmware.</p>
<p>In most cases, after successfully loading firmware into the device's RAM, users should open the device with the &quot;open&quot; command, and write the firmware to flash via &quot;load fx3 &lt;firmware file&gt;&quot;</p> <h3>run</h3>
<p>Usage: run &lt;script&gt;</p>
<p>Run the provided script.</p> <h3>rx</h3>
<p>Usage: rx &lt;start | stop | wait | config [param=val [param=val [...]]&gt;</p>
<p>Receive IQ samples and write them to the specified file. Reception is controlled and configured by one of the following:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Command</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">start</td> <td>Start receiving samples</td> </tr> <tr> <td style="text-align: right;">stop</td> <td>Stop receiving samples</td> </tr> <tr> <td style="text-align: right;">wait</td> <td>Wait for sample transmission to complete, or until a specified amount of time elapses</td> </tr> <tr> <td style="text-align: right;">config</td> <td>Configure sample reception. If no parameters are provided, the current parameters are printed.</td> </tr>
</table>
<p>Running rx without any additional commands is valid shorthand for rx config.</p>
<p>The wait command takes an optional timeout parameter. This parameter defaults to units of milliseconds (ms). The timeout unit may be specified using the ms or s suffixes. If this parameter is not provided, the command will wait until the reception completes or Ctrl-C is pressed.</p>
<p>Configuration parameters take the form param=value, and may be specified in a single or multiple rx config invocations. Below is a list of available parameters.</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Parameter</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">n</td> <td>Number of samples to receive. 0 = inf.</td> </tr> <tr> <td style="text-align: right;">file</td> <td>Filename to write received samples to</td> </tr> <tr> <td style="text-align: right;">format</td> <td>Output file format. One of the following:</td> </tr> <tr> <td style="text-align: right;"></td> <td>csv: CSV of SC16 Q11 samples</td> </tr> <tr> <td style="text-align: right;"></td> <td>bin: Raw SC16 Q11 DAC samples</td> </tr> <tr> <td style="text-align: right;">samples</td> <td>Number of samples per buffer to use in the asynchronous stream. Must be divisible by 1024 and &gt;= 1024.</td> </tr> <tr> <td style="text-align: right;">buffers</td> <td>Number of sample buffers to use in the asynchronous stream. The min value is 4.</td> </tr> <tr> <td style="text-align: right;">xfers</td> <td>Number of simultaneous transfers to allow the asynchronous stream to use. This should be less than the buffers parameter.</td> </tr> <tr> <td style="text-align: right;">timeout</td> <td>Data stream timeout. With no suffix, the default unit is ms. The default value is 1000 ms (1 s). Valid suffixes are ms and s.</td> </tr> <tr> <td style="text-align: right;">channel</td> <td>Comma-delimited list of physical RF channels to use</td> </tr>
</table>
<p>Example:</p>
<dl> 
<dt>•</dt> 
<dd>rx config file=/tmp/data.bin format=bin n=10K</dd>
</dl> <p>Receive (10240 = 10 * 1024) samples, writing them to /tmp/data.bin in the binary DAC format.</p> <dl> 
<dt>•</dt> 
<dd>rx config file=mimo.csv format=csv n=32768 channel=1,2</dd>
</dl> <p>Receive 32768 samples from RX1 and RX2, outputting them to a file named mimo.csv, with four columns (RX1 I, RX1 Q, RX2 I, RX2 Q).</p> <p>Notes:</p>
<dl> 
<dt>•</dt> 
<dd>The n, samples, buffers, and xfers parameters support the suffixes K, M, and G, which are multiples of 1024.</dd> 
<dt>•</dt> 
<dd>An rx stop followed by an rx start will result in the samples file being truncated. If this is not desired, be sure to run rx config to set another file before restarting the rx stream.</dd> 
<dt>•</dt> 
<dd>For higher sample rates, it is advised that the binary output format be used, and the output file be written to RAM (e.g. /tmp, /dev/shm), if space allows. For larger captures at higher sample rates, consider using an SSD instead of a HDD.</dd> 
<dt>•</dt> 
<dd>The CSV format produces two columns per channel, with the first two columns corresponding to the I,Q pair for the first channel configured with the channel parameter; the next two columns corresponding to the I,Q of the second channel, and so on.</dd>
</dl> <h3>trigger</h3>
<p>Usage: trigger [&lt;trigger&gt; &lt;tx | rx&gt; [&lt;off slave master fire&gt;]]</p>
<p>If used without parameters, this command prints the state of all triggers. When and and supplied, the specified trigger is printed.</p>
<p>Below are the available options for :</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Trigger</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">J71-4</td> <td>Trigger signal is on mini_exp1 (bladeRF x40/x115, J71, pin 4).</td> </tr> <tr> <td style="text-align: right;">J51-1</td> <td>Trigger signal is on mini_exp1 (bladeRF xA4/xA5/xA9, J51, pin 1).</td> </tr> <tr> <td style="text-align: right;">Miniexp-1</td> <td>Trigger signal is on mini_exp1, hardware-independent</td> </tr>
</table>
<p>Note that all three of the above options map to the same logical port on all devices (mini_exp[1]). Multiple options are provided for reverse compatibility and clarity.</p>
<p>The trigger is controlled and configured by providing the last argument, which may be one of the following:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Command</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">off</td> <td>Clears fire request and disables trigger functionality.</td> </tr> <tr> <td style="text-align: right;">slave</td> <td>Configures trigger as slave, clears fire request, and arms the device.</td> </tr> <tr> <td style="text-align: right;">master</td> <td>Configures trigger as master, clears fire request, and arms the device.</td> </tr> <tr> <td style="text-align: right;">fire</td> <td>Sets fire request. Only applicable to the master.</td> </tr>
</table>
<p>A trigger chain consists of a single or multiple bladeRF units and may contain TX and RX modules. If multiple bladeRF units are used they need to be connected via the signal specified by and a common ground.</p>
<p>The following sequence of commands should be used to ensure proper synchronization. It is assumed that all triggers are off initially.</p>
<dl> 
<dt>1.</dt> 
<dd>Configure designated trigger master</dd>
</dl> <p><b>IMPORTANT</b></p>
<dl> 
 
<dd> <pre>Never configure two devices as trigger masters on a single chain.
Contention on the same signal could damage the devices.
</pre> </dd>
</dl> <dl> 
<dt>2.</dt> 
<dd>Configure all other devices as trigger slaves</dd> 
<dt>3.</dt> 
<dd>Configure and start transmit or receive streams.</dd>
<dd> <pre>The operation will stall until the triggers fire. As such, sufficiently
large timeouts should be used to allow the trigger signal to be emitted
by the master and received by the slaves prior to libbladeRF returning
BLADERF_ERR_TIMEOUT.
</pre> </dd></dl> <dl> 
<dt>4.</dt> 
<dd>Set fire-request on master trigger</dd>
<dd> <pre>All devices will synchronously start transmitting or receiving data.
</pre> </dd></dl> <dl> 
<dt>5.</dt> 
<dd>Finish the transmit and receive tasks as usual</dd> 
<dt>6.</dt> 
<dd>Re-configure the master and slaves to clear fire requests and re-arm.</dd>
<dd> <pre>Steps 1 through 5 may be repeated as necessary.
</pre> </dd></dl> <dl> 
<dt>7.</dt> 
<dd>Disable triggering on all slaves</dd> 
<dt>8.</dt> 
<dd>Disable triggering on master</dd>
</dl>
<p>Notes:</p>
<dl> 
<dt>•</dt> 
<dd>Synchronizing transmitters and receivers on a single chain will cause an offset of 11 samples between TX and RX; these samples should be discarded. This is caused by different processing pipeline lengths of TX and RX. This value might change if the FPGA code is updated in the future.</dd>
</dl> <h3>tx</h3>
<p>Usage: tx &lt;start | stop | wait | config [parameters]&gt;</p>
<p>Read IQ samples from the specified file and transmit them. Transmission is controlled and configured by one of the following:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Command</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">start</td> <td>Start transmitting samples</td> </tr> <tr> <td style="text-align: right;">stop</td> <td>Stop transmitting samples</td> </tr> <tr> <td style="text-align: right;">wait</td> <td>Wait for sample transmission to complete, or until a specified amount of time elapses</td> </tr> <tr> <td style="text-align: right;">config</td> <td>Configure sample transmission. If no parameters are provided, the current parameters are printed.</td> </tr>
</table>
<p>Running tx without any additional commands is valid shorthand for tx config.</p>
<p>The wait command takes an optional timeout parameter. This parameter defaults to units of milliseconds (ms). The timeout unit may be specified using the ms or s suffixes. If this parameter is not provided, the command will wait until the transmission completes or Ctrl-C is pressed.</p>
<p>Configuration parameters take the form param=value, and may be specified in a single or multiple tx config invocations. Below is a list of available parameters.</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Parameter</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">file</td> <td>Filename to read samples from</td> </tr> <tr> <td style="text-align: right;">format</td> <td>Input file format. One of the following:</td> </tr> <tr> <td style="text-align: right;"></td> <td>csv: CSV of SC16 Q11 samples ([-2048, 2047])</td> </tr> <tr> <td style="text-align: right;"></td> <td>bin: Raw SC16 Q11 DAC samples ([-2048, 2047])</td> </tr> <tr> <td style="text-align: right;">repeat</td> <td>The number of times the file contents should be transmitted. 0 implies repeat until stopped.</td> </tr> <tr> <td style="text-align: right;">delay</td> <td>The number of microseconds to delay between retransmitting file contents. 0 implies no delay.</td> </tr> <tr> <td style="text-align: right;">samples</td> <td>Number of samples per buffer to use in the asynchronous stream. Must be divisible by 1024 and &gt;= 1024.</td> </tr> <tr> <td style="text-align: right;">buffers</td> <td>Number of sample buffers to use in the asynchronous stream. The min value is 4.</td> </tr> <tr> <td style="text-align: right;">xfers</td> <td>Number of simultaneous transfers to allow the asynchronous stream to use. This should be &lt; the buffers parameter.</td> </tr> <tr> <td style="text-align: right;">timeout</td> <td>Data stream timeout. With no suffix, the default unit is ms. The default value is 1000 ms (1 s). Valid suffixes are 'ms' and 's'.</td> </tr> <tr> <td style="text-align: right;">channel</td> <td>Comma-delimited list of physical RF channels to use</td> </tr>
</table>
<p>Example:</p>
<dl> 
<dt>•</dt> 
<dd>tx config file=data.bin format=bin repeat=2 delay=250000</dd>
</dl> <p>Transmitting the contents of data.bin two times, with a ~250ms delay between transmissions.</p> <dl> 
<dt>•</dt> 
<dd>tx config file=mimo.csv format=csv repeat=0 channel=1,2</dd>
</dl> <p>Transmitting the contents of mimo.csv repeatedly, with the first channel in the file mapped to channel TX1 and the second channel mapped to TX2.</p> <p>Notes:</p>
<dl> 
<dt>•</dt> 
<dd>The n, samples, buffers, and xfers parameters support the suffixes K, M, and G, which are multiples of 1024.</dd> 
<dt>•</dt> 
<dd>For higher sample rates, it is advised that the input file be stored in RAM (e.g. /tmp, /dev/shm) or on an SSD, rather than a HDD.</dd> 
<dt>•</dt> 
<dd>The CSV format expects two columns per channel, with the first two columns corresponding to the I,Q pair for the first channel configured with the channel parameter; the next two columns corresponding to the I,Q of the second channel, and so on. For example, in the mimo.csv example above, -128,128,-256,256 would transmit (-128,128) on TX1 and (-256,256) on TX2.</dd> 
<dt>•</dt> 
<dd>When providing CSV data, this command will first convert it to a binary format, stored in a file in the current working directory. During this process, out-of-range values will be clamped.</dd> 
<dt>•</dt> 
<dd>When using a binary format, the user is responsible for ensuring that the provided data values are within the allowed range. This prerequisite alleviates the need for this program to perform range checks in time-sensitive callbacks.</dd>
</dl> <h3>set</h3>
<p>Usage: set &lt;parameter&gt; &lt;arguments&gt;</p>
<p>The set command takes a parameter and an arbitrary number of arguments for that particular parameter. In general, set &lt;parameter&gt; will display more help for that parameter.</p>
<p>Common parameters:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Parameter</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">bandwidth</td> <td>Bandwidth settings</td> </tr> <tr> <td style="text-align: right;">frequency</td> <td>Frequency settings</td> </tr> <tr> <td style="text-align: right;">agc</td> <td>Automatic gain control</td> </tr> <tr> <td style="text-align: right;">loopback</td> <td>Loopback settings</td> </tr> <tr> <td style="text-align: right;">rx_mux</td> <td>FPGA RX FIFO input mux mode</td> </tr> <tr> <td style="text-align: right;">gain</td> <td>Gain settings</td> </tr> <tr> <td style="text-align: right;">samplerate</td> <td>Samplerate settings</td> </tr> <tr> <td style="text-align: right;">trimdac</td> <td>VCTCXO Trim DAC settings</td> </tr> <tr> <td style="text-align: right;">tuning_mode</td> <td>Tuning mode settings</td> </tr>
</table>
<p>BladeRF1-only parameters:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Parameter</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">gpio</td> <td>FX3 &lt;-&gt; FPGA GPIO state</td> </tr> <tr> <td style="text-align: right;">lnagain</td> <td>RX LNA gain, in dB. Values: 0, 3, 6 (deprecated)</td> </tr> <tr> <td style="text-align: right;">rxvga1</td> <td>RXVGA1 gain, in dB. Range: [5, 30] (deprecated)</td> </tr> <tr> <td style="text-align: right;">rxvga2</td> <td>RXVGA2 gain, in dB. Range: [0, 30] (deprecated)</td> </tr> <tr> <td style="text-align: right;">txvga1</td> <td>TXVGA1 gain, in dB. Range: [-35, -4] (deprecated)</td> </tr> <tr> <td style="text-align: right;">txvga2</td> <td>TXVGA2 gain, in dB. Range: [0, 25] (deprecated)</td> </tr> <tr> <td style="text-align: right;">sampling</td> <td>External or internal sampling mode</td> </tr> <tr> <td style="text-align: right;">smb_mode</td> <td>SMB clock port mode of operation</td> </tr> <tr> <td style="text-align: right;">vctcxo_tamer</td> <td>VCTCXO tamer mode. Options: Disabled, 1PPS, 10MHz</td> </tr> <tr> <td style="text-align: right;">xb_gpio</td> <td>Expansion board GPIO values</td> </tr> <tr> <td style="text-align: right;">xb_gpio_dir</td> <td>Expansion board GPIO direction (1=output, 0=input)</td> </tr>
</table>
<p>BladeRF2-only parameters:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">Parameter</td> <td>Description</td> </tr> <tr> <td style="text-align: right;">clock_sel</td> <td>System clock selection</td> </tr> <tr> <td style="text-align: right;">clock_out</td> <td>Clock output selection</td> </tr> <tr> <td style="text-align: right;">rssi</td> <td>Received signal strength indication</td> </tr> <tr> <td style="text-align: right;">clock_ref</td> <td>Enables (1) or disables (0) the ADF4002 chip</td> </tr> <tr> <td style="text-align: right;">refin_freq</td> <td>ADF4002 reference clock frequency</td> </tr> <tr> <td style="text-align: right;">biastee</td> <td>Enables or disables the bias tee on a given channel</td> </tr> <tr> <td style="text-align: right;">filter</td> <td>RFIC FIR filter selection</td> </tr>
</table> <h3>version</h3>
<p>Usage: version</p>
<p>Prints version information for host software and the current device.</p> <h2>EXAMPLES</h2>
<p>$ bladeRF-cli -l hostedx40.rbf</p>
<dl> 
 
<dd>Loads an FPGA image named hostedx40.rbf onto the bladeRF's FPGA. <p><b>Note</b>: The FPGA image loaded with --load-fpga will be lost on power-off.</p>  </dd>
</dl>
<p>$ bladeRF-cli -f firmware.img</p>
<dl> 
 
<dd>Flashes firmware.img onto the bladeRF's firmware.  </dd>
</dl>
<p>$ bladeRF-cli -L hostedx40.rbf</p>
<dl> 
 
<dd>Flashes the FPGA image named hostedx40.rbf onto the bladeRF, where it will be automatically loaded on power-up.</dd>
</dl> <h2>AUTHOR</h2>
<p>This utility was written by the contributors to the bladeRF Project. See the CONTRIBUTORS file for more information.</p> <h2>REPORTING BUGS</h2>
<p>Bugs may be reported via the issue tracker at https://github.com/nuand/bladerf.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2015 Nuand LLC.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>SEE ALSO</h2>
<p>More documentation is available at http://nuand.com/ and https://github.com/nuand/bladerf.</p>
