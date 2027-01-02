---
title: "pigs(1)"
name: "pigs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pigs/"
description: "pigs – command line socket access to the pigpio daemon."
---

<p>pigs – command line socket access to the pigpio daemon.</p>
<p>/dev/pigpio - command line pipe access to the pigpio daemon.</p>
 <h2>SYNOPSIS</h2>
<p>sudo pigpiod</p><p>then</p><p>pigs {command}+</p><p>or</p><p>echo {command}+ &gt;/dev/pigpio</p><h2>DESCRIPTION</h2>
<p>The socket and pipe interfaces allow control of the Pi's GPIO by passing messages to the running pigpio library.</p>
<p>The normal way to start the pigpio library would be as a daemon during boot.</p>

<pre>sudo pigpiod
</pre>
 <h3>Features</h3>
<p>o hardware timed PWM on any of GPIO 0-31</p>
<p>o hardware timed servo pulses on any of GPIO 0-31</p>
<p>o reading/writing all of the GPIO in a bank as one operation</p>
<p>o individually setting GPIO modes, reading and writing</p>
<p>o notifications when any of GPIO 0-31 change state</p>
<p>o the construction of output waveforms with microsecond timing</p>
<p>o I2C, SPI, and serial link wrappers</p>
<p>o creating and running scripts on the pigpio daemon</p>
 <h3>GPIO</h3>
<p>ALL GPIO are identified by their Broadcom number.</p>
 <h3>Usage</h3>
<p>pigs is a program and internally uses the socket interface to pigpio whereas /dev/pigpio uses the pipe interface.</p>
<p>pigs and the pipe interface share the same commands and are invoked in a similar fashion from the command line.</p>
<p>The pigpio library must be running, either by running a program linked with the library or starting the pigpio daemon (sudo pigpiod).</p>
<p>pigs {command}+</p>
<p>echo &quot;{command}+&quot; &gt;/dev/pigpio</p>
<p>pigs will show the result of the command on screen.</p>
<p>The pigs process returns an exit status (which can be displayed with the command echo $?).</p>

<pre>PIGS_OK            0
PIGS_CONNECT_ERR 255
PIGS_OPTION_ERR  254
PIGS_SCRIPT_ERR  253
</pre>
<p>The results of /dev/pigpio commands need to be read from /dev/pigout, e.g. cat /dev/pigout (try cat /dev/pigout&amp; so that all subsequent results are shown on screen).</p>
<p>In both cases if an error was detected a message will have been written to /dev/pigerr (try cat /dev/pigerr&amp;). This is likely to be more informative than the message returned by pigs or the error code returned by the pipe interface.</p>
<p>Several commands may be entered on a line. If present PROC and PARSE must be the last command on a line.</p>
<p>E.g.</p>

<pre>pigs w 22 1 mils 1000 w 22 0
</pre>
<p>is equivalent to</p>

<pre>pigs w 22 1
pigs mils 1000
pigs w 22 0
</pre>
<p>and</p>

<pre>echo &quot;m 4 w w 4 0 mils 250 m 4 r r 4&quot; &gt;/dev/pigpio
</pre>
<p>is equivalent to</p>

<pre>echo &quot;m 4 w&quot;    &gt;/dev/pigpio
echo &quot;w 4 0&quot;    &gt;/dev/pigpio
echo &quot;mils 250&quot; &gt;/dev/pigpio
echo &quot;m 4 r&quot;    &gt;/dev/pigpio
echo &quot;r 4&quot;      &gt;/dev/pigpio
</pre>
 <h3>Notes</h3>
<p>The examples from now on will show the pigs interface but the same commands will also work on the pipe interface.</p>
<p>pigs does not show the status of successful commands unless the command itself returns data. The status (0) will be returned to pigs but will be discarded.</p>
<p>The status/data of each command sent to the pipe interface should be read from /dev/pigout.</p>
<p>When a command takes a number as a parameter it may be entered as hex (precede by 0x), octal (precede by 0), or decimal.</p>
<p>E.g. 23 is 23 decimal, 0x100 is 256 decimal, 070 is 56 decimal.</p>
<p>Some commands can return a variable number of data bytes. By default this data is displayed as decimal. The pigs -a option can be used to force the display as ASCII and the pigs -x option can be used to force the display as hex.</p>
<p>E.g. assuming the transmitted serial data is the letters ABCDEONM</p>

<pre>$ pigs slr 4 100
8 65 66 67 68 69 79 78 77

$ pigs -a slr 4 100
8 ABCDEONM

$ pigs -x slr 4 100
8 41 42 43 44 45 4f 4e 4d
</pre>

 <h2>OVERVIEW</h2> <h3>BASIC</h3>
<p><b>M/MODES g m</b> Set GPIO mode</p>
<p><b>MG/MODEG g</b> Get GPIO mode</p>
<p><b>PUD g p</b> Set GPIO pull up/down</p>
<p><b>R/READ g</b> Read GPIO level</p>
<p><b>W/WRITE g L</b> Write GPIO level</p> <h3>PWM (overrides servo commands on same GPIO)</h3>
<p><b>P/PWM u v</b> Set GPIO PWM value</p>
<p><b>PFS u v</b> Set GPIO PWM frequency</p>
<p><b>PRS u v</b> Set GPIO PWM range</p>
<p><b>GDC u</b> Get GPIO PWM dutycycle</p>
<p><b>PFG u</b> Get GPIO PWM frequency</p>
<p><b>PRG u</b> Get GPIO PWM range</p>
<p><b>PRRG u</b> Get GPIO PWM real range</p> <h3>Servo (overrides PWM commands on same GPIO)</h3>
<p><b>S/SERVO u v</b> Set GPIO servo pulsewidth</p>
<p><b>GPW u</b> Get GPIO servo pulsewidth</p> <h3>INTERMEDIATE</h3>
<p><b>TRIG u pl L</b> Send a trigger pulse</p>
<p><b>WDOG u v</b> Set GPIO watchdog</p>
<p><b>BR1</b> Read bank 1 GPIO</p>
<p><b>BR2</b> Read bank 2 GPIO</p>
<p><b>BC1 bits</b> Clear specified GPIO in bank 1</p>
<p><b>BC2 bits</b> Clear specified GPIO in bank 2</p>
<p><b>BS1 bits</b> Set specified GPIO in bank 1</p>
<p><b>BS2 bits</b> Set specified GPIO in bank 2</p> <h3>ADVANCED</h3>
<p><b>NO</b> Request a notification</p>
<p><b>NC h</b> Close notification</p>
<p><b>NB h bits</b> Start notification</p>
<p><b>NP h</b> Pause notification</p>
<p><b>HC g cf</b> Set hardware clock frequency</p>
<p><b>HP g pf pdc</b> Set hardware PWM frequency and dutycycle</p>
<p><b>FG u stdy</b> Set a glitch filter on a GPIO</p>
<p><b>FN u stdy actv</b> Set a noise filter on a GPIO</p>
<p><b>PADS pad padma</b> Set pad drive strength</p>
<p><b>PADG pad</b> Get pad drive strength</p>
<p><b>SHELL name str</b> Execute a shell command</p> <h3>Custom</h3>
<p><b>CF1 uvs</b> Custom function 1</p>
<p><b>CF2 uvs</b> Custom function 2</p> <h3>Events</h3>
<p><b>EVM h bits</b> Set events to monitor</p>
<p><b>EVT event</b> Trigger event</p> <h3>Scripts</h3>
<p><b>PROC t</b> Store script</p>
<p><b>PROCR sid pars</b> Run script</p>
<p><b>PROCU sid pars</b> Set script parameters</p>
<p><b>PROCP sid</b> Get script status and parameters</p>
<p><b>PROCS sid</b> Stop script</p>
<p><b>PROCD sid</b> Delete script</p>
<p><b>PARSE t</b> Validate script</p> <h3>I2C</h3>
<p><b>I2CO ib id if</b> Open I2C bus and device with flags</p>
<p><b>I2CC h</b> Close I2C handle</p>
<p><b>I2CWQ h bit</b> smb Write Quick: write bit</p>
<p><b>I2CRS h</b> smb Read Byte: read byte</p>
<p><b>I2CWS h bv</b> smb Write Byte: write byte</p>
<p><b>I2CRB h r</b> smb Read Byte Data: read byte from register</p>
<p><b>I2CWB h r bv</b> smb Write Byte Data: write byte to register</p>
<p><b>I2CRW h r</b> smb Read Word Data: read word from register</p>
<p><b>I2CWW h r wv</b> smb Write Word Data: write word to register</p>
<p><b>I2CRK h r</b> smb Read Block Data: read data from register</p>
<p><b>I2CWK h r bvs</b> smb Write Block Data: write data to register</p>
<p><b>I2CWI h r bvs</b> smb Write I2C Block Data</p>
<p><b>I2CRI h r num</b> smb Read I2C Block Data: read bytes from register</p>
<p><b>I2CRD h num</b> i2c Read device</p>
<p><b>I2CWD h bvs</b> i2c Write device</p>
<p><b>I2CPC h r wv</b> smb Process Call: exchange register with word</p>
<p><b>I2CPK h r bvs</b> smb Block Process Call: exchange data bytes with register</p>
<p><b>I2CZ h bvs</b> Performs multiple I2C transactions</p> <h3>I2C BIT BANG</h3>
<p><b>BI2CO sda scl b</b> Open bit bang I2C</p>
<p><b>BI2CC sda</b> Close bit bang I2C</p>
<p><b>BI2CZ sda bvs</b> I2C bit bang multiple transactions</p> <h3>I2C/SPI SLAVE</h3>
<p><b>BSCX bctl bvs</b> BSC I2C/SPI transfer</p> <h3>SERIAL</h3>
<p><b>SERO dev b sef</b> Open serial device dev at baud b with flags</p>
<p><b>SERC h</b> Close serial handle</p>
<p><b>SERRB</b> Read byte from serial handle</p>
<p><b>SERWB h bv</b> Write byte to serial handle</p>
<p><b>SERR h num</b> Read bytes from serial handle</p>
<p><b>SERW h bvs</b> Write bytes to serial handle</p>
<p><b>SERDA h</b> Check for serial data ready to read</p> <h3>SERIAL BIT BANG (read only)</h3>
<p><b>SLRO u b db</b> Open GPIO for bit bang serial data</p>
<p><b>SLRC u</b> Close GPIO for bit bang serial data</p>
<p><b>SLRI u v</b> Sets bit bang serial data logic levels</p>
<p><b>SLR u num</b> Read bit bang serial data from GPIO</p> <h3>SPI</h3>
<p><b>SPIO c b spf</b> SPI open channel at baud b with flags</p>
<p><b>SPIC h</b> SPI close handle</p>
<p><b>SPIR h num</b> SPI read bytes from handle</p>
<p><b>SPIW h bvs</b> SPI write bytes to handle</p>
<p><b>SPIX h bvs</b> SPI transfer bytes to handle</p> <h3>SPI BIT BANG</h3>
<p><b>BSPIO cs miso mosi sclk b spf</b> Open bit bang SPI</p>
<p><b>BSPIC cs</b> Close bit bang SPI</p>
<p><b>BSPIX cs bvs</b> SPI bit bang transfer</p> <h3>FILES</h3>
<p><b>FO file mode</b> Open a file in mode</p>
<p><b>FC h</b> Close file handle</p>
<p><b>FR h num</b> Read bytes from file handle</p>
<p><b>FW h bvs</b> Write bytes to file handle</p>
<p><b>FS h num from</b> Seek to file handle position</p>
<p><b>FL pat num</b> List files which match pattern</p> <h3>WAVES</h3>
<p><b>WVCLR</b> Clear all waveforms</p>
<p><b>WVNEW</b> Initialise a new waveform</p>
<p><b>WVAG trips</b> Add generic pulses to waveform</p>
<p><b>WVAS u b db sb o bvs</b> Add serial data to waveform</p>
<p><b>WVCRE</b> Create a waveform</p>
<p><b>WVCAP percent</b> Create a waveform of fixed size</p>
<p><b>WVDEL wid</b> Delete selected waveform</p>
<p><b>WVTX wid</b> Transmits waveform once</p>
<p><b>WVTXM wid wmde</b> Transmits waveform using mode</p>
<p><b>WVTXR wid</b> Transmits waveform repeatedly</p>
<p><b>WVCHA bvs</b> Transmits a chain of waveforms</p>
<p><b>WVTAT</b> Returns the current transmitting waveform</p>
<p><b>WVBSY</b> Check if waveform is being transmitted</p>
<p><b>WVHLT</b> Stop waveform</p>
<p><b>WVSC ws</b> Get waveform DMA CB stats</p>
<p><b>WVSM ws</b> Get waveform time stats</p>
<p><b>WVSP ws</b> Get waveform pulse stats</p> <h3>UTILITIES</h3>
<p><b>H/HELP</b> Display command help</p>
<p><b>HWVER</b> Get hardware version</p>
<p><b>MICS v</b> Microseconds delay</p>
<p><b>MILS v</b> Milliseconds delay</p>
<p><b>PIGPV</b> Get pigpio library version</p>
<p><b>T/TICK</b> Get current tick</p> <h3>CONFIGURATION</h3>
<p><b>CGI</b> Configuration get internals</p>
<p><b>CSI v</b> Configuration set internals</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>BC1 bits</b> - Clear specified GPIO in bank 1</dt> 
 
 
<dd>This command clears (sets low) the GPIO specified by <b>bits</b> in bank 1. Bank 1 consists of GPIO 0-31. <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs bc1 0x400010 # clear GPIO 4 (1&lt;&lt;4) and 22 (1&lt;&lt;22)

$ pigs bc1 32 # clear GPIO 5 (1&lt;&lt;5)
-42
ERROR: no permission to update one or more GPIO
    </pre>   </dd> 
<dt><b>BC2 bits</b> - Clear specified GPIO in bank 2</dt> 
 
 
<dd>This command clears (sets low) the GPIO specified by <b>bits</b> in bank 2. Bank 2 consists of GPIO 32-53. <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs bc2 0x8000 # clear GPIO 47 (activity LED on A+/B+/Pi2/Pi3)

$ pigs bc2 1 # clear GPIO 32 (first in bank 2)
-42
ERROR: no permission to update one or more GPIO
    </pre>   </dd> 
<dt><b>BI2CC sda</b> - Close bit bang I2C</dt> 
 
 
<dd>This command signals that bit banging I2C on <b>sda</b> (and <b>scl</b>) is no longer required.  <p><b>Example</b></p>  <pre>$ pigs bi2cc 5
    </pre>   </dd> 
<dt><b>BI2CO sda scl b</b> - Open bit bang I2C</dt> 
 
 
<dd>This command signals that GPIO <b>sda</b> and <b>scl</b> are to be used for bit banging I2C at <b>b</b> baud. <p>Bit banging I2C allows for certain operations which are not possible with the standard I2C driver.</p> <p>o baud rates as low as 50 <br/> o repeated starts <br/> o clock stretching <br/> o I2C on any pair of spare GPIO</p> <p>The baud rate may be between 50 and 500000 bits per second.</p> <p>The GPIO used for SDA and SCL must have pull-ups to 3V3 connected. As a guide the hardware pull-ups on pins 3 and 5 are 1k8 in value.</p>   </dd> 
<dt><b>BI2CZ sda bvs</b> - I2C bit bang multiple transactions</dt> 
 
 
<dd>This function executes a sequence of bit banged I2C operations. The operations to be performed are specified by the contents of <b>bvs</b> which contains the concatenated command codes and associated data. <p>The following command codes are supported:</p>   <pre>Name      Cmd &amp; Data     Meaning
End       0              No more commands
Escape    1              Next P is two bytes
Start     2              Start condition
Stop      3              Stop condition
Address   4 P            Set I2C address to P
Flags     5 lsb msb      Set I2C flags to lsb + (msb &lt;&lt; 8)
Read      6 P            Read P bytes of data
Write     7 P ...        Write P bytes of data
    </pre> <p>The address, read, and write commands take a parameter P. Normally P is one byte (0-255). If the command is preceded by the Escape command then P is two bytes (0-65535, least significant byte first).</p> <p>The address and flags default to 0. The address and flags maintain their previous value until updated.</p> <p>No flags are currently defined.</p>  <p><b>Example</b></p>  <pre>Set address 0x53
start, write 0x32, (re)start, read 6 bytes, stop
Set address 0x1E
start, write 0x03, (re)start, read 6 bytes, stop
Set address 0x68
start, write 0x1B, (re)start, read 8 bytes, stop
End

0x04 0x53
0x02 0x07 0x01 0x32   0x02 0x06 0x06 0x03

0x04 0x1E
0x02 0x07 0x01 0x03   0x02 0x06 0x06 0x03

0x04 0x68
0x02 0x07 0x01 0x1B   0x02 0x06 0x08 0x03

0x00
    </pre>   </dd> 
<dt><b>BR1 </b> - Read bank 1 GPIO</dt> 
 
 
<dd>This command read GPIO 0-31 (bank 1) and returns the levels as a 32-bit hexadecimal value.  <p><b>Example</b></p>  <pre>$ pigs br1
1001C1CF
    </pre>   </dd> 
<dt><b>BR2 </b> - Read bank 2 GPIO</dt> 
 
 
<dd>This command read GPIO 32-53 (bank 2) and returns the levels as a 32-bit hexadecimal value.  <p><b>Example</b></p>  <pre>$ pigs br2
003F0000
    </pre>   </dd> 
<dt><b>BS1 bits</b> - Set specified GPIO in bank 1</dt> 
 
 
<dd>This command sets (sets high) the GPIO specified by <b>bits</b> in bank 1. Bank 1 consists of GPIO 0-31. <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs bs1 16 # set GPIO 4 (1&lt;&lt;4)

$ pigs bs1 1 # set GPIO 1 (1&lt;&lt;0)
-42
ERROR: no permission to update one or more GPIO
    </pre>   </dd> 
<dt><b>BS2 bits</b> - Set specified GPIO in bank 2</dt> 
 
 
<dd>This command sets (sets high) the GPIO specified by <b>bits</b> in bank 2. Bank 2 consists of GPIO 32-53. <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs bs2 0x40 # set GPIO 38 (enable high current mode A+/B+/Pi2/Pi3)

$ pigs bs2 1 # set GPIO 32 (first in bank 2)
-42
ERROR: no permission to update one or more GPIO
    </pre>   </dd> 
<dt><b>BSCX bctl bvs</b> - BSC I2C/SPI transfer</dt> 
 
 
<dd> <p>This command performs a BSC I2C/SPI slave transfer as defined by <b>bctl</b> with data <b>bvs</b>.</p> <p>This function provides a low-level interface to the SPI/I2C Slave peripheral on the BCM chip.</p> <p>This peripheral allows the Pi to act as a hardware slave device on an I2C or SPI bus.</p> <p>This is not a bit bang version and as such is OS timing independent. The bus timing is handled directly by the chip.</p> <p>The output process is simple. You simply append data to the FIFO buffer on the chip. This works like a queue, you add data to the queue and the master removes it.</p> <p>I can't get SPI to work properly. I tried with a control word of 0x303 and swapped MISO and MOSI.</p> <p>The command sets the BSC mode and writes any data <b>bvs</b> to the BSC transmit FIFO. It returns the data count (at least 1 for the status word), the status word, followed by any data bytes read from the BSC receive FIFO.</p> <p>Note that the control word sets the BSC mode. The BSC will stay in that mode until a different control word is sent.</p> <p>For I2C use a control word of (I2C address &lt;&lt; 16) + 0x305.</p> <p>E.g. to talk as I2C slave with address 0x13 use 0x130305.</p> <p>GPIO used for models other than those based on the BCM2711.</p>   <pre>      SDA   SCL   MOSI   SCLK   MISO   CE
I2C   18    19    -      -      -      -
SPI   -     -     18     19     20     21
    </pre> <p>GPIO used for models based on the BCM2711 (e.g. the Pi4B).</p>   <pre>      SDA   SCL   MOSI   SCLK   MISO   CE
I2C   10    11    -      -      -      -
SPI   -     -     10     11     9      8
    </pre> <p>When a zero control word is received the used GPIO will be reset to INPUT mode.</p> <p>The control word consists of the following bits.</p>   <pre>22 21 20 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0
 a  a  a  a  a  a  a  -  - IT HC TF IR RE TE BK EC ES PL PH I2 SP EN
    </pre> <p>Bits 0-13 are copied unchanged to the BSC CR register. See pages 163-165 of the Broadcom peripherals document for full details.</p>   <pre>aaaaaaa   defines the I2C slave address (only relevant in I2C mode)
IT        invert transmit status flags
HC        enable host control
TF        enable test FIFO
IR        invert receive status flags
RE        enable receive
TE        enable transmit
BK        abort operation and clear FIFOs
EC        send control register as first I2C byte
ES        send status register as first I2C byte
PL        set SPI polarity high
PH        set SPI phase high
I2        enable I2C mode
SP        enable SPI mode
EN        enable BSC peripheral
    </pre> <p>The returned status has the following format</p>   <pre>20 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0
 S  S  S  S  S  R  R  R  R  R  T  T  T  T  T RB TE RF TF RE TB
    </pre> <p>Bits 0-15 are copied unchanged from the BSC FR register. See pages 165-166 of the Broadcom peripherals document for full details.</p>   <pre>SSSSS   number of bytes successfully copied to transmit FIFO
RRRRR   number of bytes in receieve FIFO
TTTTT   number of bytes in transmit FIFO
RB      receive busy
TE      transmit FIFO empty
RF      receive FIFO full
TF      transmit FIFO full
RE      receive FIFO empty
TB      transmit busy
    </pre> <p>This example assumes that GPIO 2/3 are connected to GPIO 18/19 (GPIO 10/11 on the BCM2711).</p>  <p><b>Example</b></p>  <pre>$ pigs bscx 0x130305 # start BSC as I2C slave 0x13
1 18

$ i2cdetect -y 1
     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f
00:          -- -- -- -- -- -- -- -- -- -- -- -- --
10: -- -- -- 13 -- -- -- -- -- -- -- -- -- -- -- --
20: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
30: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
40: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
50: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
60: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
70: -- -- -- -- -- -- -- --

$ pigs i2co 1 0x13 0 # get handle for device 0x13 on bus 1
0

$ pigs i2cwd 0 90 87 51 9 23 # write 5 bytes

$ pigs bscx 0x130305 # check for data
6 18 90 87 51 9 23

$ pigs bscx 0x130305 11 13 15 17 # check for data and send 4 bytes
1 262338

$ pigs i2crd 0 4 # read 4 bytes
4 11 13 15 17

$ pigs i2cwd 0 90 87 51 9 23 # write 5 bytes
$ pigs bscx 0x130305 11 13 15 17 # check for data and send 4 bytes
6 262338 90 87 51 9 23

$ pigs i2crd 0 4
4 11 13 15 17

$ pigs bscx 0x130305 22 33 44 55 66
1 327938
$ pigs i2crd 0 5
5 22 33 44 55 66
    </pre>   </dd> 
<dt><b>BSPIC cs</b> - Close bit bang SPI</dt> 
 
 
<dd> <p>This command stops bit banging SPI on a set of GPIO opened with <b>BSPIO</b>.</p> <p>The set of GPIO is specifed by <b>cs</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs bspic 10

$ pigs bspic 10
-142
ERROR: no bit bang SPI in progress on GPIO
    </pre>   </dd> 
<dt><b>BSPIO cs miso mosi sclk b spf</b> - Open bit bang SPI</dt> 
 
 
<dd> <p>This command starts bit banging SPI on a group of GPIO with slave select <b>cs</b>, MISO <b>miso</b>, MOSI <b>mosi</b>, and clock <b>sclk</b>.</p> <p>Data will be transferred at baud <b>b</b> bits per second (which may be set in the range 50-250000).</p> <p>The flags <b>spf</b> may be used to modify the default behaviour of mode 0, active low chip select.</p> <p>The flags consists of the least significant 22 bits.</p>   <pre>21 20 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0
 0  0  0  0  0  0  R  T  0  0  0  0  0  0  0  0  0  0  0  p  m  m
    </pre> <p>mm defines the SPI mode.</p>   <pre>Mode POL PHA
 0    0   0
 1    0   1
 2    1   0
 3    1   1
    </pre> <p>p is 0 if CS is active low (default) and 1 for active high.</p> <p>T is 1 if the least significant bit is transmitted on MOSI first, the default (0) shifts the most significant bit out first.</p> <p>R is 1 if the least significant bit is received on MISO first, the default (0) receives the most significant bit first.</p> <p>The other bits in flags should be set to zero.</p> <p>Upon success 0 is returned. On error a negative status code will be returned.</p> <p>If more than one device is connected to the SPI bus (defined by SCLK, MOSI, and MISO) each must have its own CS.</p>  <p><b>Example</b></p>  <pre>$ pigs bspio  9 11 12 13 50000 0

$ pigs bspio 10 11 12 13 50000 0

$ pigs bspio 29 19 20 21 50000 0 # GPIO 29 not avaialble on this Pi
-41
ERROR: no permission to update GPIO
    </pre>   </dd> 
<dt><b>BSPIX cs bvs</b> - SPI bit bang transfer</dt> 
 
 
<dd> <p>This command writes bytes <b>bvs</b> to the bit bang SPI device associated with slave select <b>cs</b>. It returns the same number of bytes read from the device.</p> <p>Upon success the count of returned bytes followed by the bytes themselves is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs bspio 5 13 19 12 10000 0 # MCP4251 DAC
$ pigs bspio 6 13 19 12 20000 3 # MCP3008 ADC

$ pigs bspix 5 0 16             # set DAC to 16
2 255 255

$ pigs bspix 5 12 0             # read back DAC
2 254 16

$ pigs bspix 6 1 128 0          # read ADC input 0
3 0 3 184                       # 952

$ pigs bspix 5 0 240            # set DAC to 240
2 255 255

$ pigs bspix 5 12 0             # read back DAC
2 254 240

$ pigs bspix 6 1 128 0          # read ADC input 0
3 0 0 63                        # 63

$ pigs bspix 5 0 128            # set DAC to 128
2 255 255

$ pigs bspix 5 12 0             # read back DAC
2 254 128

$ pigs bspix 6 1 128 0          # read ADC input 0
3 0 1 255                       # 511

$ pigs bspic 5                  # close SPI CS 5
$ pigs bspic 6                  # close SPI CS 6

$ pigs bspic 5                  # try to close SPI CS 5 again
-142
ERROR: no bit bang SPI in progress on GPIO
    </pre>    </dd> 
<dt><b>CF1 uvs</b> - Custom function 1</dt> 
 
 
<dd> <p>This command calls a user customised function. The meaning of any paramaters and the returned value is defined by the customiser.</p>   </dd> 
<dt><b>CF2 uvs</b> - Custom function 2</dt> 
 
 
<dd> <p>This command calls a user customised function. The meaning of any paramaters and the returned value is defined by the customiser.</p>   </dd> 
<dt><b>CGI </b> - Configuration get internals</dt> 
 
 
<dd>This command returns the value of the internal library configuration settings.   </dd> 
<dt><b>CSI v</b> - Configuration set internals</dt> 
 
 
<dd>This command sets the value of the internal library configuration settings to <b>v</b>.   </dd> 
<dt><b>EVM h bits</b> - Set events to monitor</dt> 
 
 
<dd>This command starts event reporting on handle <b>h</b> (returned by a prior call to <b>NO</b>). <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>The notification gets reports for each event specified by <b>bits</b>.</p>  <p><b>Example</b></p>  <pre>$ pigs evm 0 -1 # Shorthand for events 0-31.
$ pigs evm 0 0xf0 # Get notifications for events 4-7.

$ pigs evm 1 0xf
-25
ERROR: unknown handle
    </pre>   </dd> 
<dt><b>EVT event</b> - Trigger event</dt> 
 
 
<dd>This command triggers event <b>event</b>. <p>One event, number 31, is predefined. This event is auto generated on BSC slave activity.</p>  <p><b>Example</b></p>  <pre>$ pigs evt 12
$ pigs evt 5

$ pigs evt 32
-143
ERROR: bad event id
    </pre>   </dd> 
<dt><b>FC h</b> - Close file handle</dt> 
 
 
<dd>This command closes a file handle <b>h</b> previously opened with <b>FO</b>. <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs fc 0 # First close okay.

$ pigs fc 0 # Second fails.
-25
ERROR: unknown handle
    </pre>   </dd> 
<dt><b>FG u stdy</b> - Set a glitch filter on a GPIO</dt> 
 
 
<dd> <p>Level changes on the GPIO <b>u</b> are not reported unless the level has been stable for at least <b>stdy</b> microseconds. The level is then reported. Level changes of less than <b>stdy</b> microseconds are ignored.</p> <p>The filter only affects callbacks (including pipe notifications).</p> <p>The <b>R/READ</b>, <b>BR1</b>, and <b>BR2</b> commands are not affected.</p> <p>Note, each (stable) edge will be timestamped <b>stdy</b> microseconds after it was first detected.</p>  <p><b>Example</b></p>  <pre>$ pigs fg 4 250

$ pigs fg 4 1000000
-125
ERROR: bad filter parameter
    </pre>   </dd> 
<dt><b>FL pat num</b> - List files which match pattern</dt> 
 
 
<dd>This command returns a list of the files matching <b>pat</b>. Up to <b>num</b> bytes may be returned. <p>Upon success the count of returned bytes followed by the matching files is returned. On error a negative status code will be returned.</p> <p>A newline (0x0a) character separates each file name.</p> <p>Only files which have a matching entry in /opt/pigpio/access may be listed.</p> <p>Suppose /opt/pigpio/access contains</p> <p>/sys/bus/w1/devices/28*/w1_slave r</p>  <p><b>Example</b></p>  <pre>$ pigs -a fl &quot;/sys/bus/w1/devices/28*/w1_slave&quot; 5000
90 /sys/bus/w1/devices/28-000005d34cd2/w1_slave
/sys/bus/w1/devices/28-001414abbeff/w1_slave

$ pigs -a fl &quot;/sys/bus/*&quot; 5000
ERROR: no permission to access file
-137
    </pre>   </dd> 
<dt><b>FN u stdy actv</b> - Set a noise filter on a GPIO</dt> 
 
 
<dd> <p>Level changes on the GPIO <b>u</b> are ignored until a level which has been stable for <b>stdy</b> microseconds is detected. Level changes on the GPIO are then reported for <b>actv</b> microseconds after which the process repeats.</p> <p>The filter only affects callbacks (including pipe notifications).</p> <p>The <b>R/READ</b>, <b>BR1</b>, and <b>BR2</b> commands are not affected.</p> <p>Note, level changes before and after the active period may be reported. Your software must be designed to cope with such reports.</p>  <p><b>Example</b></p>  <pre>$ pigs fn 7 250 1000

$ pigs fn 7 2500000 1000
-125
ERROR: bad filter parameter
    </pre>   </dd> 
<dt><b>FO file mode</b> - Open a file in mode</dt> 
 
 
<dd>This function returns a handle to a file <b>file</b> opened in a specified mode <b>mode</b>. <p>Upon success a handle (&gt;=0) is returned. On error a negative status code will be returned.</p> <p>File</p> <p>A file may only be opened if permission is granted by an entry in /opt/pigpio/access. This is intended to allow remote access to files in a more or less controlled manner.</p> <p>Each entry in /opt/pigpio/access takes the form of a file path which may contain wildcards followed by a single letter permission. The permission may be R for read, W for write, U for read/write, and N for no access.</p> <p>Where more than one entry matches a file the most specific rule applies. If no entry matches a file then access is denied.</p> <p>Suppose /opt/pigpio/access contains the following entries</p>   <pre>/home/* n
/home/pi/shared/dir_1/* w
/home/pi/shared/dir_2/* r
/home/pi/shared/dir_3/* u
/home/pi/shared/dir_1/file.txt n
    </pre> <p>Files may be written in directory dir_1 with the exception of file.txt.</p> <p>Files may be read in directory dir_2.</p> <p>Files may be read and written in directory dir_3.</p> <p>If a directory allows read, write, or read/write access then files may be created in that directory.</p> <p>In an attempt to prevent risky permissions the following paths are ignored in /opt/pigpio/access.</p>   <pre>a path containing ..
a path containing only wildcards (*?)
a path containing less than two non-wildcard parts
    </pre> <p>Mode</p> <p>The mode may have the following values.</p>   <pre>        Value   Meaning
READ      1     open file for reading
WRITE     2     open file for writing
RW        3     open file for reading and writing
    </pre> <p>The following values may be or'd into the mode.</p>   <pre>         Value   Meaning
APPEND     4     All writes append data to the end of the file
CREATE     8     The file is created if it doesn't exist
TRUNC     16     The file is truncated
    </pre> <p>Newly created files are owned by root with permissions owner read and write.</p>  <p><b>Example</b></p>  <pre>$ ls /ram/*.c
/ram/command.c      /ram/pigpiod.c  /ram/pigs.c
/ram/x_pigpiod_if.c /ram/pig2vcd.c  /ram/pigpiod_if2.c
/ram/x_pigpio.c     /ram/x_repeat.c /ram/pigpio.c
/ram/pigpiod_if.c   /ram/x_pigpiod_if2.c

# assumes /opt/pigpio/access contains the following line
# /ram/*.c r

$ pigs fo /ram/pigpio.c 1
0

$ pigs fo /ram/new.c 1
-128
ERROR: file open failed

$ pigs fo /ram/new.c 9
1

$ ls /ram/*.c -l
-rw-r--r-- 1 joan joan  42923 Jul 10 11:22 /ram/command.c
-rw------- 1 root root      0 Jul 10 16:54 /ram/new.c
-rw-r--r-- 1 joan joan   2971 Jul 10 11:22 /ram/pig2vcd.c
-rw------- 1 joan joan 296235 Jul 10 11:22 /ram/pigpio.c
-rw-r--r-- 1 joan joan   9266 Jul 10 11:22 /ram/pigpiod.c
-rw-r--r-- 1 joan joan  37331 Jul 10 11:22 /ram/pigpiod_if2.c
-rw-r--r-- 1 joan joan  33088 Jul 10 11:22 /ram/pigpiod_if.c
-rw-r--r-- 1 joan joan   7990 Jul 10 11:22 /ram/pigs.c
-rw-r--r-- 1 joan joan  19970 Jul 10 11:22 /ram/x_pigpio.c
-rw-r--r-- 1 joan joan  20804 Jul 10 11:22 /ram/x_pigpiod_if2.c
-rw-r--r-- 1 joan joan  19844 Jul 10 11:22 /ram/x_pigpiod_if.c
-rw-r--r-- 1 joan joan  19907 Jul 10 11:22 /ram/x_repeat.c
    </pre>   </dd> 
<dt><b>FR h num</b> - Read bytes from file handle</dt> 
 
 
<dd>This command returns up to <b>num</b> bytes of data read from the file associated with handle <b>h</b>. <p>Upon success the count of returned bytes followed by the bytes themselves is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs fr 0 10
5 48 49 128 144 255

$ pigs fr 0 10
0
    </pre>   </dd> 
<dt><b>FS h num from</b> - Seek to file handle position</dt> 
 
 
<dd>This command seeks to a position within the file associated with handle <b>h</b>. <p>The number of bytes to move is <b>num</b>. Positive offsets move forward, negative offsets backwards. The move start position is determined by <b>from</b> as follows.</p>   <pre>    From
0   start
1   current position
2   end
    </pre> <p>Upon success the new byte position within the file (&gt;=0) is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs fs 0 200 0 # Seek to start of file plus 200
200

$ pigs fs 0 0 1 # Return current position
200

$ pigs fs 0 0 2 # Seek to end of file, return size
296235
    </pre>   </dd> 
<dt><b>FW h bvs</b> - Write bytes to file handle</dt> 
 
 
<dd>This command writes bytes <b>bvs</b> to the file associated with handle <b>h</b>. <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs fw 0 23 45 67 89
    </pre>   </dd> 
<dt><b>GDC u</b> - Get GPIO PWM dutycycle</dt> 
 
 
<dd> <p>This command returns the PWM dutycycle in use on GPIO <b>u</b>.</p> <p>Upon success the dutycycle is returned. On error a negative status code will be returned.</p> <p>For normal PWM the dutycycle will be out of the defined range for the GPIO (see <b>PRG</b>).</p> <p>If a hardware clock is active on the GPIO the reported dutycycle will be 500000 (500k) out of 1000000 (1M).</p> <p>If hardware PWM is active on the GPIO the reported dutycycle will be out of a 1000000 (1M).</p>  <p><b>Example</b></p>  <pre>$ pigs p 4 129
$ pigs gdc 4
129

pigs gdc 5
-92
ERROR: GPIO is not in use for PWM
    </pre>   </dd> 
<dt><b>GPW u</b> - Get GPIO servo pulsewidth</dt> 
 
 
<dd> <p>This command returns the servo pulsewidth in use on GPIO <b>u</b>.</p> <p>Upon success the servo pulsewidth is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs s 4 1235
$ pigs gpw 4
1235

$ pigs gpw 9
-93
ERROR: GPIO is not in use for servo pulses
    </pre>   </dd> 
<dt><b>H/HELP </b> - Display command help</dt> 
 
 
<dd>This command displays a brief list of the commands and their parameters.  <p><b>Example</b></p>  <pre>$ pigs h

$ pigs help
    </pre>   </dd> 
<dt><b>HC g cf</b> - Set hardware clock frequency</dt> 
 
 
<dd>This command sets the hardware clock associated with GPIO <b>g</b> to frequency <b>cf</b>. Frequencies above 30MHz are unlikely to work. <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs hc 4 5000 # start a 5 KHz clock on GPIO 4 (clock 0)

$ pigs hc 5 5000000 # start a 5 MHz clcok on GPIO 5 (clock 1)
-99
ERROR: need password to use hardware clock 1
    </pre> <p>The same clock is available on multiple GPIO. The latest frequency setting will be used by all GPIO which share a clock.</p> <p>The GPIO must be one of the following.</p>   <pre>4   clock 0  All models
5   clock 1  All models but A and B (reserved for system use)
6   clock 2  All models but A and B
20  clock 0  All models but A and B
21  clock 1  All models but A and B Rev.2 (reserved for system use)
    </pre>   <pre>32  clock 0  Compute module only
34  clock 0  Compute module only
42  clock 1  Compute module only (reserved for system use)
43  clock 2  Compute module only
44  clock 1  Compute module only (reserved for system use)
    </pre> <p>Access to clock 1 is protected by a password as its use will likely crash the Pi. The password is given by or'ing 0x5A000000 with the GPIO number.</p>   </dd> 
<dt><b>HP g pf pdc</b> - Set hardware PWM frequency and dutycycle</dt> 
 
 
<dd>This command sets the hardware PWM associated with GPIO <b>g</b> to frequency <b>pf</b> with dutycycle <b>pdc</b>. Frequencies above 30MHz are unlikely to work. <p>NOTE: Any waveform started by <b>WVTX</b>, <b>WVTXR</b>, or <b>WVCHA</b> will be cancelled.</p> <p>This function is only valid if the pigpio main clock is PCM. The main clock defaults to PCM but may be overridden when the pigpio daemon is started (option -t).</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>   <pre>$ pigs hp 18 100 800000 # 80% dutycycle

$ pigs hp 19 100 200000 # 20% dutycycle

$ pigs hp 19 400000000 100000
-96
ERROR: invalid hardware PWM frequency
    </pre> <p>The same PWM channel is available on multiple GPIO. The latest frequency and dutycycle setting will be used by all GPIO which share a PWM channel.</p> <p>The GPIO must be one of the following.</p>   <pre>12  PWM channel 0  All models but A and B
13  PWM channel 1  All models but A and B
18  PWM channel 0  All models
19  PWM channel 1  All models but A and B
    </pre>   <pre>40  PWM channel 0  Compute module only
41  PWM channel 1  Compute module only
45  PWM channel 1  Compute module only
52  PWM channel 0  Compute module only
53  PWM channel 1  Compute module only
    </pre> <p>The actual number of steps beween off and fully on is the integral part of 250M/<b>pf</b> (375M/<b>pf</b> for the BCM2711).</p> <p>The actual frequency set is 250M/steps (375M/steps for the BCM2711).</p> <p>There will only be a million steps for a <b>pf</b> of 250 (375 for the BCM2711). Lower frequencies will have more steps and higher frequencies will have fewer steps. <b>pdc</b> is automatically scaled to take this into account.</p>   </dd> 
<dt><b>HWVER </b> - Get hardware version</dt> 
 
 
<dd>This command returns the hardware revision of the Pi. <p>The hardware revision is found in the last 4 characters on the revision line of /proc/cpuinfo.</p> <p>If the hardware revision can not be found or is not a valid hexadecimal number the command returns 0.</p> <p>The revision number can be used to determine the assignment of GPIO to pins (see <b>g</b>).</p> <p>There are currently three types of board.</p> <p>Type 1 boards have hardware revision numbers of 2 and 3.</p> <p>Type 2 boards have hardware revision numbers of 4, 5, 6, and 15.</p> <p>Type 3 boards have hardware revision numbers of 16 or greater.</p> <p>for &quot;Revision : 0002&quot; the command returns 2.</p> <p>for &quot;Revision : 000f&quot; the command returns 15.</p> <p>for &quot;Revision : 000g&quot; the command returns 0.</p>  <p><b>Example</b></p>  <pre>$ pigs hwver # On a B+
16
    </pre>   </dd> 
<dt><b>I2CC h</b> - Close I2C handle</dt> 
 
 
<dd>This command closes an I2C handle <b>h</b> previously opened with <b>I2CO</b>. <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs i2cc 0 # First close okay.

$ pigs i2cc 0 # Second fails.
-25
ERROR: unknown handle
    </pre>   </dd> 
<dt><b>I2CO ib id if</b> - Open I2C bus and device with flags</dt> 
 
 
<dd>This command returns a handle to access device <b>id</b> on I2C bus <b>ib</b>. The device is opened with flags <b>if</b>. <p>Physically buses 0 and 1 are available on the Pi. Higher numbered buses will be available if a kernel supported bus multiplexor is being used.</p> <p>The GPIO used are given in the following table.</p>   <pre>        SDA   SCL
I2C 0    0     1
I2C 1    2     3
    </pre> <p>No flags are currently defined. The parameter <b>if</b> should be 0.</p> <p>Upon success the next free handle (&gt;=0) is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs i2co 1 0x70 0 # Bus 1, device 0x70, flags 0.
0

$ pigs i2co 1 0x53 0 # Bus 1, device 0x53, flags 0.
1
    </pre>   </dd> 
<dt><b>I2CPC h r wv</b> - smb Process Call: exchange register with word</dt> 
 
 
<dd>This command writes <b>wv</b> to register <b>r</b> of the I2C device associated with handle <b>h</b> and returns a 16-bit word read from the device. <p>Upon success a value between 0 and 65535 will be returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs i2cpc 0 37 43210
39933

$ pigs i2cpc 0 256 43210
ERROR: bad i2c/spi/ser parameter
-81
    </pre>   </dd> 
<dt><b>I2CPK h r bvs</b> - smb Block Process Call: exchange data bytes with register</dt> 
 
 
<dd> <p>This command writes the data bytes <b>bvs</b> to register <b>r</b> of the I2C device associated with handle <b>h</b> and returns a device specific number of bytes.</p> <p>Upon success the count of returned bytes followed by the bytes themselves is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs i2cpk 0 0 0x11 0x12
6 0 0 0 0 0 0
    </pre>   </dd> 
<dt><b>I2CRB h r</b> - smb Read Byte Data: read byte from register</dt> 
 
 
<dd> <p>This command returns a single byte read from register <b>r</b> of the I2C device associated with handle <b>h</b>.</p> <p>Upon success a value between 0 and 255 will be returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs i2crb 0 0
6
    </pre>   </dd> 
<dt><b>I2CRD h num</b> - i2c Read device</dt> 
 
 
<dd> <p>This command returns <b>num</b> bytes read from the I2C device associated with handle <b>h</b>.</p> <p>Upon success the count of returned bytes followed by the bytes themselves is returned. On error a negative status code will be returned.</p> <p>This command operates on the raw I2C device. The maximum value of the parameter <b>num</b> is dependent on the I2C drivers and the device itself. pigs imposes a limit of about 8000 bytes.</p>  <p><b>Example</b></p>  <pre>$ pigs i2crd 0 16
16 6 24 0 0 0 0 0 0 0 0 0 0 0 0 32 78
    </pre>   </dd> 
<dt><b>I2CRI h r num</b> - smb Read I2C Block Data: read bytes from register</dt> 
 
 
<dd> <p>This command returns <b>num</b> bytes from register <b>r</b> of the I2C device associated with handle <b>h</b>.</p> <p>Upon success the count of returned bytes followed by the bytes themselves is returned. On error a negative status code will be returned.</p> <p>The parameter <b>num</b> may be 1-32.</p>  <p><b>Example</b></p>  <pre>$ pigs i2cri 0 0 16
16 237 155 155 155 155 155 155 155 155 155 155 155 155 155 155 155
    </pre>   </dd> 
<dt><b>I2CRK h r</b> - smb Read Block Data: read data from register</dt> 
 
 
<dd> <p>This command returns between 1 and 32 bytes read from register <b>r</b> of the I2C device associated with handle <b>h</b>.</p> <p>Upon success the count of returned bytes followed by the bytes themselves is returned. On error a negative status code will be returned.</p> <p>The number of bytes of returned data is specific to the device and register.</p>  <p><b>Example</b></p>  <pre>$ pigs i2crk 0 0
6 0 0 0 0 0 0

$ pigs i2crk 0 1
24 0 0 0 0 0 0 0 0 0 0 0 0 120 222 105 215 128 87 195 217 0 0 0 0
    </pre>   </dd> 
<dt><b>I2CRS h</b> - smb Read Byte: read byte</dt> 
 
 
<dd> <p>This command returns a single byte read from the I2C device associated with handle <b>h</b>.</p> <p>Upon success a value between 0 and 255 will be returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs i2crs 0
0
    </pre>   </dd> 
<dt><b>I2CRW h r</b> - smb Read Word Data: read word from register</dt> 
 
 
<dd> <p>This command returns a single 16 bit word read from register <b>r</b> of the I2C device associated with handle <b>h</b>.</p> <p>Upon success a value between 0 and 65535 will be returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs i2crw 0 0
6150
    </pre>   </dd> 
<dt><b>I2CWB h r bv</b> - smb Write Byte Data: write byte to register</dt> 
 
 
<dd> <p>This command writes a single byte <b>bv</b> to register <b>r</b> of the I2C device associated with handle <b>h</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs i2cwb 0 10 0x54
    </pre>   </dd> 
<dt><b>I2CWD h bvs</b> - i2c Write device</dt> 
 
 
<dd> <p>This command writes a block of bytes <b>bvs</b> to the I2C device associated with handle <b>h</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>The number of bytes which may be written in one transaction is dependent on the I2C drivers and the device itself. pigs imposes a limit of about 500 bytes.</p> <p>This command operates on the raw I2C device.</p>  <p><b>Example</b></p>  <pre>$ pigs i2cwd 0 0x01 0x02 0x03 0x04
    </pre>   </dd> 
<dt><b>I2CWI h r bvs</b> - smb Write I2C Block Data</dt> 
 
 
<dd> <p>This command writes between 1 and 32 bytes <b>bvs</b> to register <b>r</b> of the I2C device associated with handle <b>h</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs i2cwi 0 4 0x01 0x04 0xc0
    </pre>   </dd> 
<dt><b>I2CWK h r bvs</b> - smb Write Block Data: write data to register</dt> 
 
 
<dd> <p>This command writes between 1 and 32 bytes <b>bvs</b> to register <b>r</b> of the I2C device associated with handle <b>h</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>pigs i2cwk 0 4 0x01 0x04 0xc0
    </pre>   </dd> 
<dt><b>I2CWQ h bit</b> - smb Write Quick: write bit</dt> 
 
 
<dd> <p>This command writes a single <b>bit</b> to the I2C device associated with handle <b>h</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs i2cwq 0 1
    </pre>   </dd> 
<dt><b>I2CWS h bv</b> - smb Write Byte: write byte</dt> 
 
 
<dd> <p>This command writes a single byte <b>bv</b> to the I2C device associated with handle <b>h</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs i2cws 0 0x12

$ pigs i2cws 0 0xff
-82
ERROR: I2C write failed
    </pre>   </dd> 
<dt><b>I2CWW h r wv</b> - smb Write Word Data: write word to register</dt> 
 
 
<dd> <p>This command writes a single 16 bit word <b>wv</b> to register <b>r</b> of the I2C device associated with handle <b>h</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs i2cww 0 0 0xffff
    </pre>   </dd> 
<dt><b>I2CZ h bvs</b> - Performs multiple I2C transactions</dt> 
 
 
<dd>This command executes a sequence of I2C operations. The operations to be performed are specified by the contents of <b>bvs</b> which contains the concatenated command codes and associated data. <p>The following command codes are supported:</p>   <pre>Name      Cmd &amp; Data   Meaning
End       0            No more commands
Escape    1            Next P is two bytes
On        2            Switch combined flag on
Off       3            Switch combined flag off
Address   4 P          Set I2C address to P
Flags     5 lsb msb    Set I2C flags to lsb + (msb &lt;&lt; 8)
Read      6 P          Read P bytes of data
Write     7 P ...      Write P bytes of data
    </pre> <p>The address, read, and write commands take a parameter P. Normally P is one byte (0-255). If the command is preceded by the Escape command then P is two bytes (0-65535, least significant byte first).</p> <p>The address defaults to that associated with the handle <b>h</b>. The flags default to 0. The address and flags maintain their previous value until updated.</p>  <p><b>Example</b></p>  <pre>Set address 0x53, write 0x32, read 6 bytes
Set address 0x1E, write 0x03, read 6 bytes
Set address 0x68, write 0x1B, read 8 bytes
End

0x04 0x53   0x07 0x01 0x32   0x06 0x06
0x04 0x1E   0x07 0x01 0x03   0x06 0x06
0x04 0x68   0x07 0x01 0x1B   0x06 0x08
0x00
    </pre>    </dd> 
<dt><b>M/MODES g m</b> - Set GPIO mode</dt> 
 
 
<dd> <p>This command sets GPIO <b>g</b> to mode <b>m</b>, typically input (read) or output (write).</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>Each GPIO can be configured to be in one of 8 different modes. The modes are named Input, Output, ALT0, ALT1, ALT2, ALT3, ALT4, and ALT5.</p> <p>To set the mode use the code for the mode.</p>   <pre>Mode  Input Output ALT0 ALT1 ALT2 ALT3 ALT4 ALT5
Code      R      W    0    1    2    3    4    5
    </pre>  <p><b>Example</b></p>  <pre>$ pigs m 4 r # Input (read)
$ pigs m 4 w # Output (write)
$ pigs m 4 0 # ALT 0
$ pigs m 4 5 # ALT 5
    </pre>   </dd> 
<dt><b>MG/MODEG g</b> - Get GPIO mode</dt> 
 
 
<dd> <p>This command returns the current mode of GPIO <b>g</b>.</p> <p>Upon success the value of the GPIO mode is returned. On error a negative status code will be returned.</p>   <pre>Value      0      1    2    3    4    5    6    7
Mode   Input Output ALT5 ALT4 ALT0 ALT1 ALT2 ALT3
    </pre>  <p><b>Example</b></p>  <pre>$ pigs mg 4
1
    </pre>   </dd> 
<dt><b>MICS v</b> - Microseconds delay</dt> 
 
 
<dd>This command delays execution for <b>v</b> microseconds. <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>The main use of this command is expected to be within <b>Scripts</b>.</p>  <p><b>Example</b></p>  <pre>$ pigs mics 20 # Delay 20 microseconds.
$ pigs mics 1000000 # Delay 1 second.

$ pigs mics 2000000
-64
ERROR: bad MICS delay (too large)
    </pre>   </dd> 
<dt><b>MILS v</b> - Milliseconds delay</dt> 
 
 
<dd> <p>This command delays execution for <b>v</b> milliseconds.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs mils 2000 # Delay 2 seconds.

$ pigs mils 61000
-65
ERROR: bad MILS delay (too large)
    </pre>   </dd> 
<dt><b>NB h bits</b> - Start notification</dt> 
 
 
<dd> <p>This command starts notifications on handle <b>h</b> returned by a prior call to <b>NO</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>The notification gets state changes for each GPIO specified by <b>bits</b>.</p>  <p><b>Example</b></p>  <pre>$ pigs nb 0 -1 # Shorthand for GPIO 0-31.
$ pigs nb 0 0xf0 # Get notifications for GPIO 4-7.

$ pigs nb 1 0xf
-25
ERROR: unknown handle
    </pre>   </dd> 
<dt><b>NC h</b> - Close notification</dt> 
 
 
<dd> <p>This command stops notifications on handle <b>h</b> returned by a prior call to <b>NO</b> and releases the handle for reuse.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs nc 0 # First call succeeds.

$ pigs nc 1 # Second call fails.
-25
ERROR: unknown handle
    </pre>   </dd> 
<dt><b>NO </b> - Request a notification</dt> 
 
 
<dd> <p>This command requests a free notification handle.</p> <p>A notification is a method for being notified of GPIO state changes via a pipe.</p> <p>Upon success the command returns a handle greater than or equal to zero. On error a negative status code will be returned.</p> <p>Notifications for handle x will be available at the pipe named /dev/pigpiox (where x is the handle number).</p> <p>E.g. if the command returns 15 then the notifications must be read from /dev/pigpio15.</p>  <p><b>Example</b></p>  <pre>$ pigs no
0
    </pre>   </dd> 
<dt><b>NP h</b> - Pause notification</dt> 
 
 
<dd> <p>This command pauses notifications on handle <b>h</b> returned by a prior call to <b>NO</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>Notifications for the handle are suspended until a new <b>NB</b> command is given for the handle.</p>  <p><b>Example</b></p>  <pre>$ pigs np 0
    </pre>   </dd> 
<dt><b>P/PWM u v</b> - Set GPIO PWM value</dt> 
 
 
<dd> <p>This command starts PWM on GPIO <b>u</b> with dutycycle <b>v</b>. The dutycycle varies from 0 (off) to range (fully on). The range defaults to 255.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>This and the servo functionality use the DMA and PWM or PCM peripherals to control and schedule the pulsewidths and dutycycles.</p> <p>The <b>PRS</b> command may be used to change the default range of 255.</p>  <p><b>Example</b></p>  <pre>$ pigs p 4 64  # Start PWM on GPIO 4 with 25% dutycycle
$ pigs p 4 128 # 50%
$ pigs p 4 192 # 75%
$ pigs p 4 255 # 100%
    </pre>   </dd> 
<dt><b>PADG pad</b> - Get pad drive strength</dt> 
 
 
<dd> <p>This command gets the <b>pad</b> drive strength <b>padma</b> in mA.</p> <p>Returns the pad drive strength if OK. On error a negative status code will be returned.</p>   <pre>Pad   GPIO
0     0-27
1     28-45
2     46-53
    </pre>  <p><b>Example</b></p>  <pre>$ pigs padg 0
8
$ pigs pads 0 16
$ pigs padg 0
16
pigs padg 3
-126
ERROR: bad pad number
    </pre>   </dd> 
<dt><b>PADS pad padma</b> - Set pad drive strength</dt> 
 
 
<dd> <p>This command sets the <b>pad</b> drive strength <b>padma</b> in mA.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>   <pre>Pad   GPIO
0     0-27
1     28-45
2     46-53
    </pre>  <p><b>Example</b></p>  <pre>$ pigs pads 0 16
$ pigs padg 0
16
$ pigs pads 0 17
-127
ERROR: bad pad drive strength
    </pre>   </dd> 
<dt><b>PARSE t</b> - Validate script</dt> 
 
 
<dd> <p>Validates the text <b>t</b> of a script without storing the script.</p> <p>Upon success nothing is returned. On error a list of detected script errors will be given.</p> <p>See <b>Scripts</b>.</p> <p>This command may be used to find script syntax faults.</p>  <p><b>Example</b></p>  <pre>$ pigs parse tag 100 w 22 1 mils 200 w 22 0 mils 800 jmp 100

$ pigs parse tag 0 w 22 1 mills 50 w 22 0 dcr p10 jp 99
Unknown command: mills
Unknown command: 50
Bad parameter to dcr
Can't resolve tag 99
    </pre>   </dd> 
<dt><b>PFG u</b> - Get GPIO PWM frequency</dt> 
 
 
<dd> <p>This command returns the PWM frequency in Hz used for GPIO <b>u</b>.</p> <p>Upon success the PWM frequency is returned. On error a negative status code will be returned.</p> <p>For normal PWM the frequency will be that defined for the GPIO by <b>PFS</b>.</p> <p>If a hardware clock is active on the GPIO the reported frequency will be that set by <b>HC</b>.</p> <p>If hardware PWM is active on the GPIO the reported frequency will be that set by <b>HP</b>.</p>  <p><b>Example</b></p>  <pre>$ pigs pfg 4
800

$ pigs pfg 34
ERROR: GPIO not 0-31
-2
    </pre>   </dd> 
<dt><b>PFS u v</b> - Set GPIO PWM frequency</dt> 
 
 
<dd>This command sets the PWM frequency <b>v</b> to be used for GPIO <b>u</b>. <p>The numerically closest frequency to <b>v</b> will be selected.</p> <p>Upon success the new frequency is returned. On error a negative status code will be returned.</p> <p>If PWM is currently active on the GPIO it will be switched off and then back on at the new frequency.</p> <p>Each GPIO can be independently set to one of 18 different PWM frequencies.</p> <p>The selectable frequencies depend upon the sample rate which may be 1, 2, 4, 5, 8, or 10 microseconds (default 5). The sample rate is set when the pigpio daemon is started.</p> <p>The frequencies for each sample rate are:</p>   <pre>                       Hertz

       1: 40000 20000 10000 8000 5000 4000 2500 2000 1600
           1250  1000   800  500  400  250  200  100   50

       2: 20000 10000  5000 4000 2500 2000 1250 1000  800
            625   500   400  250  200  125  100   50   25

       4: 10000  5000  2500 2000 1250 1000  625  500  400
            313   250   200  125  100   63   50   25   13
sample
 rate
 (us)  5:  8000  4000  2000 1600 1000  800  500  400  320
            250   200   160  100   80   50   40   20   10

       8:  5000  2500  1250 1000  625  500  313  250  200
            156   125   100   63   50   31   25   13    6

      10:  4000  2000  1000  800  500  400  250  200  160
            125   100    80   50   40   25   20   10    5
    </pre>  <p><b>Example</b></p>  <pre>pigs pfs 4 0 # 0 selects the lowest frequency.
10

$ pigs pfs 4 1000 # Set 1000Hz PWM.
1000

$ pigs pfs 4 100000 # Very big number selects the highest frequency.
8000
    </pre>   </dd> 
<dt><b>PIGPV </b> - Get pigpio library version</dt> 
 
 
<dd> <p>This command returns the pigpio library version.</p>  <p><b>Example</b></p>  <pre>$ pigs pigpv
17
    </pre>   </dd> 
<dt><b>PRG u</b> - Get GPIO PWM range</dt> 
 
 
<dd> <p>This command returns the dutycycle range for GPIO <b>u</b>.</p> <p>Upon success the range is returned. On error a negative status code will be returned.</p> <p>If a hardware clock or hardware PWM is active on the GPIO the reported range will be 1000000 (1M).</p>  <p><b>Example</b></p>  <pre>$ pigs prg 4
255
    </pre>   </dd> 
<dt><b>PROC t</b> - Store script</dt> 
 
 
<dd> <p>This command stores a script <b>t</b> for later execution.</p> <p>If the script is valid a script id (&gt;=0) is returned which is passed to the other script commands. On error a negative status code will be returned.</p> <p>See <b>Scripts</b>.</p>  <p><b>Example</b></p>  <pre>$ pigs proc tag 123 w 4 0 mils 200 w 4 1 mils 300 dcr p0 jp 123
0

$ pigs proc tag 123 w 4 0 mils 5 w 4 1 mils 5 jmp 12
ERROR: script has unresolved tag
-63
    </pre>   </dd> 
<dt><b>PROCD sid</b> - Delete script</dt> 
 
 
<dd> <p>This command deletes script <b>sid</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>See <b>Scripts</b>.</p>  <p><b>Example</b></p>  <pre>$ pigs procd 1

$ pigs procd 1
ERROR: unknown script id
-48
    </pre>   </dd> 
<dt><b>PROCP sid</b> - Get script status and parameters</dt> 
 
 
<dd> <p>This command returns the status of script <b>sid</b> as well as the current value of its 10 parameters.</p> <p>Upon success the script status and parameters are returned. On error a negative status code will be returned.</p> <p>The script status may be one of</p>   <pre>0   being initialised
1   halted
2   running
3   waiting
4   failed
    </pre> <p>See <b>Scripts</b>.</p>  <p><b>Example</b></p>  <pre>$ pigs procp 0
1 0 0 0 0 0 0 0 0 0 0
    </pre>   </dd> 
<dt><b>PROCR sid pars</b> - Run script</dt> 
 
 
<dd> <p>This command runs stored script <b>sid</b> passing it up to 10 optional parameters.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>See <b>Scripts</b>.</p>  <p><b>Example</b></p>  <pre>$ pigs proc tag 123 w 4 0 mils 200 w 4 1 mils 300 dcr p0 jp 123
0

$ pigs procr 0 50 # Run script 0 with parameter 0 of 50.

$ pigs procp 0
2 44 0 0 0 0 0 0 0 0 0
$ pigs procp 0
2 37 0 0 0 0 0 0 0 0 0
$ pigs procp 0
2 10 0 0 0 0 0 0 0 0 0
$ pigs procp 0
2 5 0 0 0 0 0 0 0 0 0
$ pigs procp 0
2 2 0 0 0 0 0 0 0 0 0
$ pigs procp 0
1 -1 0 0 0 0 0 0 0 0 0
    </pre>   </dd> 
<dt><b>PROCS sid</b> - Stop script</dt> 
 
 
<dd> <p>This command stops a running script <b>sid</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>See <b>Scripts</b>.</p>  <p><b>Example</b></p>  <pre>$ pigs procs 0

$ pigs procs 1
-48
ERROR: unknown script id
    </pre>   </dd> 
<dt><b>PROCU sid pars</b> - Set script parameters</dt> 
 
 
<dd> <p>This command sets the parameters of a stored script <b>sid</b> passing it up to 10 parameters.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>See <b>Scripts</b>.</p>  <p><b>Example</b></p>  <pre>$ pigs proc tag 0 hp 18 p0 p1 mils 1000 jmp 0
0
$ pigs procu 0 50 500000
$ pigs procr 0
$ pigs procu 0 100
$ pigs procu 0 200
$ pigs procu 0 200 100000
    </pre>   </dd> 
<dt><b>PRRG u</b> - Get GPIO PWM real range</dt> 
 
 
<dd> <p>This command returns the real underlying range used by GPIO <b>u</b>.</p> <p>If a hardware clock is active on the GPIO the reported real range will be 1000000 (1M).</p> <p>If hardware PWM is active on the GPIO the reported real range will be approximately 250M divided by the set PWM frequency.</p> <p>On error a negative status code will be returned.</p> <p>See <b>PRS</b>.</p>  <p><b>Example</b></p>  <pre>$ pigs prrg 17
250

$ pigs pfs 17 0
10
$ pigs prrg 17
20000

$ pigs pfs 17 100000
8000
$ pigs prrg 17
25
    </pre>   </dd> 
<dt><b>PRS u v</b> - Set GPIO PWM range</dt> 
 
 
<dd> <p>This command sets the dutycycle range <b>v</b> to be used for GPIO <b>u</b>. Subsequent uses of command <b>P/PWM</b> will use a dutycycle between 0 (off) and <b>v</b> (fully on).</p> <p>Upon success the real underlying range used by the GPIO is returned. On error a negative status code will be returned.</p> <p>If PWM is currently active on the GPIO its dutycycle will be scaled to reflect the new range.</p> <p>The real range, the number of steps between fully off and fully on for each frequency, is given in the following table.</p>   <pre> #1   #2   #3   #4   #5   #6   #7    #8    #9
 25   50  100  125  200  250  400   500   625
                                        
#10  #11  #12  #13  #14  #15  #16   #17   #18
800 1000 1250 2000 2500 4000 5000 10000 20000
    </pre> <p>The real value set by <b>PRS</b> is (dutycycle * real range) / range.</p> <p>See <b>PRRG</b></p>  <p><b>Example</b></p>  <pre>$ pigs prs 18 1000
250
    </pre>   </dd> 
<dt><b>PUD g p</b> - Set GPIO pull up/down</dt> 
 
 
<dd> <p>This command sets the internal pull/up down for GPIO <b>g</b> to mode <b>p</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>The mode may be pull-down (D), pull-up (U), or off (O).</p>  <p><b>Example</b></p>  <pre>$ pigs pud 4 d # Set pull-down on GPIO 4.
$ pigs pud 4 u # Set pull-up on GPIO 4.
$ pigs pud 4 o # No pull-up/down on GPIO 4.
    </pre>   </dd> 
<dt><b>R/READ g</b> - Read GPIO level</dt> 
 
 
<dd> <p>This reads the current level of GPIO <b>g</b>.</p> <p>Upon success the current level is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs r 17 # Get level of GPIO 17.
0

$ pigs r 4 # Get level of GPIO 4.
1
    </pre>   </dd> 
<dt><b>S/SERVO u v</b> - Set GPIO servo pulsewidth</dt> 
 
 
<dd> <p>This command starts servo pulses of <b>v</b> microseconds on GPIO <b>u</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>The servo pulsewidth may be 0 (off), 500 (most anti-clockwise) to 2500 (most clockwise).</p> <p>The range supported by servos varies and should probably be determined by experiment. Generally values between 1000-2000 should be safe. A value of 1500 should always be safe and represents the mid-point of rotation.</p> <p>You can DAMAGE a servo if you command it to move beyond its limits.</p>  <p><b>Example</b></p>  <pre>$ pigs SERVO 17 1500
    </pre> <p>This example causes an on pulse of 1500 microseconds duration to be transmitted on GPIO 17 at a rate of 50 times per second.</p> <p>This will command a servo connected to GPIO 17 to rotate to its mid-point.</p>  <p><b>Example</b></p>  <pre>pigs s 17 0 # Switch servo pulses off.
    </pre>   </dd> 
<dt><b>SERC h</b> - Close serial handle</dt> 
 
 
<dd> <p>This command closes a serial handle <b>h</b> previously opened with <b>SERO</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs serc 0 # First close okay.

$ pigs serc 0 # Second close gives error.
-25
ERROR: unknown handle
    </pre>   </dd> 
<dt><b>SERDA h</b> - Check for serial data ready to read</dt> 
 
 
<dd> <p>This command returns the number of bytes of data available to be read from the serial device associated with handle <b>h</b>.</p> <p>Upon success the count of bytes available to be read is returned (which may be 0). On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs serda 0
0
    </pre>   </dd> 
<dt><b>SERO dev b sef</b> - Open serial device dev at baud b with flags</dt> 
 
 
<dd> <p>This command opens the serial <b>dev</b> at <b>b</b> bits per second.</p> <p>No flags are currently defined. <b>sef</b> should be set to zero.</p> <p>Upon success a handle (&gt;=0) is returned. On error a negative status code will be returned.</p> <p>The device name must start with /dev/tty or /dev/serial.</p>  <p>The baud rate must be one of 50, 75, 110, 134, 150, 200, 300, 600, 1200, 1800, 2400, 4800, 9600, 19200, 38400, 57600, 115200, or 230400.</p>  <p><b>Example</b></p>  <pre>$ pigs sero /dev/ttyAMA0 9600 0
0

$ pigs sero /dev/tty1 38400 0
1
    </pre>   </dd> 
<dt><b>SERR h num</b> - Read bytes from serial handle</dt> 
 
 
<dd> <p>This command returns up to <b>num</b> bytes of data read from the serial device associated with handle <b>h</b>.</p> <p>Upon success the count of returned bytes followed by the bytes themselves is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs serr 0 10
5 48 49 128 144 255

$ pigs serr 0 10
0
    </pre>   </dd> 
<dt><b>SERRB </b> - Read byte from serial handle</dt> 
 
 
<dd> <p>This command returns a byte of data read from the serial device associated with handle <b>h</b>.</p> <p>Upon success a number between 0 and 255 is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs serrb 0
23
$ pigs serrb 0
45
    </pre>   </dd> 
<dt><b>SERW h bvs</b> - Write bytes to serial handle</dt> 
 
 
<dd> <p>This command writes bytes <b>bvs</b> to the serial device associated with handle <b>h</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs serw 0 23 45 67 89
    </pre>   </dd> 
<dt><b>SERWB h bv</b> - Write byte to serial handle</dt> 
 
 
<dd> <p>This command writes a single byte <b>bv</b> to the serial device associated with handle <b>h</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs serwb 0 23
$ pigs serwb 0 0xf0
    </pre>   </dd> 
<dt><b>SHELL name str</b> - Execute a shell command</dt> 
 
 
<dd> <p>This command uses the system call to execute a shell script <b>name</b> with the given string <b>str</b> as its parameter.</p> <p>The exit status of the system call is returned if OK, otherwise PI_BAD_SHELL_STATUS.</p> <p><b>name</b> must exist in /opt/pigpio/cgi and must be executable.</p> <p>The returned exit status is normally 256 times that set by the shell script exit function. If the script can't be found 32512 will be returned.</p> <p>The following table gives some example returned statuses.</p>   <pre>Script exit status   Returned system call status
1                    256
5                    1280
10                   2560
200                  51200
script not found     32512
    </pre>  <p><b>Example</b></p>  <pre># pass two parameters, hello and world
$ pigs shell scr1 hello world
256

# pass three parameters, hello, string with spaces, and world
$ pigs shell scr1 &quot;hello 'string with spaces' world&quot;
256

# pass one parameter, hello string with spaces world
$ pigs shell scr1 &quot;
256

# non-existent script
$ pigs shell scr78 par1
32512
    </pre>   </dd> 
<dt><b>SLR u num</b> - Read bit bang serial data from GPIO</dt> 
 
 
<dd> <p>This command returns up to <b>num</b> bytes of bit bang serial data read from GPIO <b>u</b>.</p> <p>Upon success the count of returned bytes followed by the bytes themselves is returned. On error a negative status code will be returned.</p> <p>The GPIO <b>u</b> should have been initialised with the <b>SLRO</b> command.</p> <p>The bytes returned for each character depend upon the number of data bits <b>db</b> specified in the <b>SLRO</b> command.</p> <p>For <b>db</b> 1-8 there will be one byte per character. <br/> For <b>db</b> 9-16 there will be two bytes per character. <br/> For <b>db</b> 17-32 there will be four bytes per character.</p>  <p><b>Example</b></p>  <pre>$ pigs slr 15 20
6 1 0 23 45 89 0
    </pre>   </dd> 
<dt><b>SLRC u</b> - Close GPIO for bit bang serial data</dt> 
 
 
<dd> <p>This command closes GPIO <b>u</b> for reading bit bang serial data.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs slrc 23

$ pigs slrc 23
-38
ERROR: no serial read in progress on GPIO
    </pre>   </dd> 
<dt><b>SLRI u v</b> - Sets bit bang serial data logic levels</dt> 
 
 
<dd> <p>This command sets the logic level for reading bit bang serial data on GPIO <b>u</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>The invert parameter <b>v</b> is 1 for inverted signal, 0 for normal.</p>  <p><b>Example</b></p>  <pre>$ pigs slri 17 1 # invert logic on GPIO 17

$ pigs slri 23 0 # use normal logic on GPIO 23
    </pre>   </dd> 
<dt><b>SLRO u b db</b> - Open GPIO for bit bang serial data</dt> 
 
 
<dd> <p>This command opens GPIO <b>u</b> for reading bit bang serial data at <b>b</b> baud and <b>db</b> data bits.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>The baud rate may be between 50 and 250000 bits per second.</p> <p>The received data is held in a cyclic buffer.</p> <p>It is the user's responsibility to read the data (with <b>SLR</b>) in a timely fashion.</p>  <p><b>Example</b></p>  <pre>$ pigs slro 23 19200 8

$ pigs slro 23 19200 8
-50
ERROR: GPIO already in use
    </pre>   </dd> 
<dt><b>SPIC h</b> - SPI close handle</dt> 
 
 
<dd> <p>This command closes the SPI handle <b>h</b> returned by a prior call to <b>SPIO</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs spic 1

$ pigs spic 1
-25
ERROR: unknown handle
    </pre>   </dd> 
<dt><b>SPIO c b spf</b> - SPI open channel at baud b with flags</dt> 
 
 
<dd> <p>This command returns a handle to a SPI device on channel <b>c</b>.</p> <p>Data will be transferred at <b>b</b> bits per second. The flags <b>spf</b> may be used to modify the default behaviour of 4-wire operation, mode 0, active low chip select.</p> <p>Speeds between 32kbps and 125Mbps are allowed. Speeds above 30Mbps are unlikely to work.</p> <p>The Pi has two SPI peripherals: main and auxiliary.</p> <p>The main SPI has two chip selects (channels), the auxiliary has three.</p> <p>The auxiliary SPI is available on all models but the A and B.</p> <p>The GPIO used are given in the following table.</p>   <pre>           MISO   MOSI   SCLK   CE0   CE1   CE2
Main SPI      9     10     11     8     7     -
Aux SPI      19     20     21    18    17    16
    </pre> <p>The flags consists of the least significant 22 bits.</p>   <pre>21 20 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0
 b  b  b  b  b  b  R  T  n  n  n  n  W  A u2 u1 u0 p2 p1 p0  m  m
    </pre> <p>mm defines the SPI mode.</p> <p>Warning: modes 1 and 3 do not appear to work on the auxiliary SPI.</p>   <pre>Mode POL PHA
 0    0   0
 1    0   1
 2    1   0
 3    1   1
    </pre> <p>px is 0 if CEx is active low (default) and 1 for active high.</p> <p>ux is 0 if the CEx GPIO is reserved for SPI (default) and 1 otherwise.</p> <p>A is 0 for the main SPI, 1 for the auxiliary SPI.</p> <p>W is 0 if the device is not 3-wire, 1 if the device is 3-wire. Main SPI only.</p> <p>nnnn defines the number of bytes (0-15) to write before switching the MOSI line to MISO to read data. This field is ignored if W is not set. Main SPI only.</p> <p>T is 1 if the least significant bit is transmitted on MOSI first, the default (0) shifts the most significant bit out first. Auxiliary SPI only.</p> <p>R is 1 if the least significant bit is received on MISO first, the default (0) receives the most significant bit first. Auxiliary SPI only.</p> <p>bbbbbb defines the word size in bits (0-32). The default (0) sets 8 bits per word. Auxiliary SPI only.</p> <p>The <b>SPIR</b>, <b>SPIW</b>, and <b>SPIX</b> commands transfer data packed into 1, 2, or 4 bytes according to the word size in bits.</p> <p>For bits 1-8 there will be one byte per character. <br/> For bits 9-16 there will be two bytes per character. <br/> For bits 17-32 there will be four bytes per character.</p> <p>Multi-byte transfers are made in least significant byte first order.</p> <p>E.g. to transfer 32 11-bit words 64 bytes need to be sent.</p> <p>E.g. to transfer the 14 bit value 0x1ABC send the bytes 0xBC followed by 0x1A.</p> <p>The other bits in flags should be set to zero.</p> <p>Upon success a handle (&gt;=0) is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs spio 0 100000 3 # Open channel 0 at 100kbps in mode 3.
0

$ pigs spio 0 32000 256 # Open channel 0 of auxiliary spi at 32kbps.
1
    </pre>   </dd> 
<dt><b>SPIR h num</b> - SPI read bytes from handle</dt> 
 
 
<dd> <p>This command returns <b>num</b> bytes read from the SPI device associated with handle <b>h</b>.</p> <p>Upon success the count of returned bytes followed by the bytes themselves is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs spir 0 10 # Read 10 bytes from the SPI device.
10 0 0 0 0 0 0 0 0 0 0
    </pre>   </dd> 
<dt><b>SPIW h bvs</b> - SPI write bytes to handle</dt> 
 
 
<dd> <p>This command writes bytes <b>bvs</b> to the SPI device associated with handle <b>h</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs spiw 0 0x22 0x33 0xcc 0xff
    </pre>   </dd> 
<dt><b>SPIX h bvs</b> - SPI transfer bytes to handle</dt> 
 
 
<dd> <p>This command writes bytes <b>bvs</b> to the SPI device associated with handle <b>h</b>. It returns the same number of bytes read from the device.</p> <p>Upon success the count of returned bytes followed by the bytes themselves is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs spix 0 0x22 0x33 0xcc 0xff
4 0 0 0 0
    </pre>   </dd> 
<dt><b>T/TICK </b> - Get current tick</dt> 
 
 
<dd> <p>This command returns the current system tick.</p> <p>Tick is the number of microseconds since system boot.</p> <p>As tick is an unsigned 32 bit quantity it wraps around after 2^32 microseconds, which is approximately 1 hour 12 minutes.</p>  <p><b>Example</b></p>  <pre>$ pigs t mils 1000 t
3691823946
3692833987
    </pre>   </dd> 
<dt><b>TRIG u pl L</b> - Send a trigger pulse</dt> 
 
 
<dd> <p>This command sends a trigger pulse of <b>pl</b> microseconds at level <b>L</b> to GPIO <b>u</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>The GPIO is set to not level at the end of the pulse.</p>  <p><b>Example</b></p>  <pre>$ pigs trig 4 10 1

$ pigs trig 4 51 1
-46
ERROR: trigger pulse &gt; 50 microseconds
    </pre>   </dd> 
<dt><b>W/WRITE g L</b> - Write GPIO level</dt> 
 
 
<dd> <p>This command sets GPIO <b>g</b> to level <b>L</b>. The level may be 0 (low, off, clear) or 1 (high, on, set).</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs w 23 0
$ pigs w 23 1

$ pigs w 23 2
-5
ERROR: level not 0-1
    </pre>   </dd> 
<dt><b>WDOG u v</b> - Set GPIO watchdog</dt> 
 
 
<dd> <p>This command sets a watchdog of <b>v</b> milliseconds on GPIO <b>u</b>.</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p> <p>The watchdog is nominally in milliseconds.</p> <p>One watchdog may be registered per GPIO.</p> <p>The watchdog may be cancelled by setting timeout to 0.</p> <p>Once a watchdog has been started monitors of the GPIO will be triggered every timeout interval after the last GPIO activity. The watchdog expiry will be indicated by a special TIMEOUT value.</p>  <p><b>Example</b></p>  <pre>$ pigs wdog 23 90000
-15
ERROR: timeout not 0-60000

$ pigs wdog 23 9000
    </pre> <p>This example causes a report to be written to any notification pipes listening on GPIO 23 whenever GPIO 23 changes state or approximately every 9000 ms.</p>   </dd> 
<dt><b>WVAG trips</b> - Add generic pulses to waveform</dt> 
 
 
<dd> <p>This command adds 1 one or more triplets <b>trips</b> of GPIO on, GPIO off, delay to the existing waveform (if any).</p> <p>Upon success the total number of pulses in the waveform so far is returned. On error a negative status code will be returned.</p> <p>The triplets will be added at the start of the existing waveform. If they are to start offset from the start then the first triplet should consist solely of a delay i.e. 0 0 offset.</p>  <p><b>Example</b></p>  <pre>$ pigs wvag 0x10 0x80 1000 0x80 0x10 9000
2

$ pigs wvag 0 0 10000 0x10 0x80 1000 0x80 0x10 9000
4
    </pre>   </dd> 
<dt><b>WVAS u b db sb o bvs</b> - Add serial data to waveform</dt> 
 
 
<dd> <p>This command adds a waveform representing serial data <b>bvs</b> to GPIO <b>u</b> at <b>b</b> baud to the existing waveform (if any). The serial data starts <b>o</b> microseconds from the start of the waveform.</p> <p>Upon success the total number of pulses in the waveform so far is returned. On error a negative status code will be returned.</p> <p>The serial data is formatted as one start bit, <b>db</b> data bits, and <b>sb</b>/2 stop bits.</p> <p>The baud rate may be between 50 and 1000000 bits per second.</p> <p>It is legal to add serial data streams with different baud rates to the same waveform.</p> <p>The bytes required for each character depend upon <b>db</b>.</p> <p>For <b>db</b> 1-8 there will be one byte per character. <br/> For <b>db</b> 9-16 there will be two bytes per character. <br/> For <b>db</b> 17-32 there will be four bytes per character.</p>  <p><b>Example</b></p>  <pre>$ pigs wvas 4 9600 8 2 0 0x30 0x31 0x32 0x33
23

$ pigs wvas 7 38400 8 2 0 0x41 0x42
35
    </pre>   </dd> 
<dt><b>WVTAT </b> - Returns the current transmitting waveform</dt> 
 
 
<dd> <p>This command returns the id of the waveform currently being transmitted. Chained waves are not supported.</p> <p>Returns the waveform id or one of the following special values:</p> <p>9998 - transmitted wave not found <br/> 9999 - no wave being transmitted</p>  <p><b>Example</b></p>  <pre>$ pigs wvtat
9999
    </pre>   </dd> 
<dt><b>WVBSY </b> - Check if waveform is being transmitted</dt> 
 
 
<dd> <p>This command checks to see if a waveform is currently being transmitted.</p> <p>Returns 1 if a waveform is currently being transmitted, otherwise 0.</p>  <p><b>Example</b></p>  <pre>$ pigs wvbsy
0
    </pre>   </dd> 
<dt><b>WVCHA bvs</b> - Transmits a chain of waveforms</dt> 
 
 
<dd> <p>This command transmits a chain of waveforms.</p> <p>NOTE: Any hardware PWM started by <b>HP</b> will be cancelled.</p> <p>The waves to be transmitted are specified by the contents of <b>bvs</b> which contains an ordered list of wave_ids and optional command codes and related data.</p> <p>Upon success 0 is returned. On error a negative status code will be returned.</p> <p>Each wave is transmitted in the order specified. A wave may occur multiple times per chain.</p> <p>A blocks of waves may be transmitted multiple times by using the loop commands. The block is bracketed by loop start and end commands. Loops may be nested.</p> <p>Delays between waves may be added with the delay command.</p> <p>The following command codes are supported:</p>   <pre>Name           Cmd &amp; Data   Meaning
Loop Start     255 0        Identify start of a wave block
Loop Repeat    255 1 x y    loop x + y*256 times
Delay          255 2 x y    delay x + y*256 microseconds
Loop Forever   255 3        loop forever
    </pre> <p>If present Loop Forever must be the last entry in the chain.</p> <p>The code is currently dimensioned to support a chain with roughly 600 entries and 20 loop counters.</p>  <p><b>Example</b></p>  <pre>#!/bin/bash

GPIO=4
WAVES=5

pigs m $GPIO w

for ((i=0; i&lt;$WAVES; i++))
do
   pigs wvag $((1&lt;&lt;GPIO)) 0 20 0 $((1&lt;&lt;GPIO)) $(((i+1)*200))
   w[i]=$(pigs wvcre)
done

# transmit waves 4+3+2
# loop start
#    transmit waves 0+0+0
#    loop start
#       transmit waves 0+1
#       delay 5000us
#    loop end (repeat 30 times)
#    loop start
#       transmit waves 2+3+0
#       transmit waves 3+1+2
#    loop end (repeat 10 times)
# loop end (repeat 5 times)
# transmit waves 4+4+4
# delay 20000us
# transmit waves 0+0+0

pigs wvcha .br
   ${w[4]} ${w[3]} ${w[2]} .br
   255 0 .br
      ${w[0]} ${w[0]} ${w[0]} .br
      255 0 .br
         ${w[0]} ${w[1]} .br
         255 2 0x88 0x13 .br
      255 1 30 0 .br
      255 0 .br
         ${w[2]} ${w[3]} ${w[0]} .br
         ${w[3]} ${w[1]} ${w[2]} .br
      255 1 10 0 .br
   255 1 5 0 .br
   ${w[4]} ${w[4]} ${w[4]} .br
   255 2 0x20 0x4E .br
   ${w[0]} ${w[0]} ${w[0]}

while [[ $(pigs wvbsy) -eq 1 ]]; do sleep 0.1; done

for ((i=0; i&lt;$WAVES; i++)); do echo ${w[i]}; pigs wvdel ${w[i]}; done
    </pre>   </dd> 
<dt><b>WVCLR </b> - Clear all waveforms</dt> 
 
 
<dd> <p>This command clears all waveforms.</p> <p>Nothing is returned.</p>  <p><b>Example</b></p>  <pre>$ pigs wvclr
    </pre>   </dd> 
<dt><b>WVCRE </b> - Create a waveform</dt> 
 
 
<dd> <p>This command creates a waveform from the data provided by the prior calls to the <b>WVAG</b> and <b>WVAS</b> commands.</p> <p>Upon success a wave id (&gt;=0) is returned. On error a negative status code will be returned.</p> <p>The data provided by the <b>WVAG</b> and <b>WVAS</b> commands is consumed by this command.</p> <p>As many waveforms may be created as there is space available. The wave id is passed to <b>WVTX</b> or <b>WVTXR</b> to specify the waveform to transmit.</p> <p>Normal usage would be</p> <p>Step 1. <b>WVCLR</b> to clear all waveforms and added data.</p> <p>Step 2. <b>WVAG</b>/<b>WVAS</b> calls to supply the waveform data.</p> <p>Step 3. <b>WVCRE</b> to create the waveform and get a unique id.</p> <p>Repeat steps 2 and 3 as needed.</p> <p>Step 4. <b>WVTX</b> or <b>WVTXR</b> with the id of the waveform to transmit.</p> <p>A waveform comprises of one or more pulses.</p> <p>A pulse specifies</p> <p>1) the GPIO to be switched on at the start of the pulse. <br/> 2) the GPIO to be switched off at the start of the pulse. <br/> 3) the delay in microseconds before the next pulse.</p> <p>Any or all the fields can be zero. It doesn't make any sense to set all the fields to zero (the pulse will be ignored).</p> <p>When a waveform is started each pulse is executed in order with the specified delay between the pulse and the next.</p>  <p><b>Example</b></p>  <pre>$ pigs wvas 4 9600 0 23 45 67 89 90
37
$ pigs wvcre
0

$ pigs wvcre
-69
ERROR: attempt to create an empty waveform
    </pre>   </dd> 
<dt><b>WVCAP percent</b> - Create a waveform of fixed size</dt> 
 
 
<dd> <p>Create a waveform of fixed size. Similar to <b>WVCRE</b>, this command creates a waveform but pads the consumed resources to a fixed size, specified as a <b>percent</b> of the total resources. Padded waves of equal size can be re-cycled efficiently allowing newly created waves to re-use the resources of deleted waves of the same dimension.</p> <p>Upon success a wave id (&gt;=0) is returned. On error a negative status code will be returned.</p> <p>The data provided by the <b>WVAG</b> and <b>WVAS</b> commands are consumed by this command.</p> <p>As many waveforms may be created as there is space available. The wave id is passed to <b>WVTX</b> or <b>WVTXR</b> to specify the waveform to transmit.</p> <p>Normal usage would be</p> <p>Step 1. <b>WVCLR</b> to clear all waveforms and added data.</p> <p>Step 2. <b>WVAG</b>/<b>WVAS</b> calls to supply the waveform data.</p> <p>Step 3. <b>WVCAP</b> to create a waveform of a uniform size.</p> <p>Step 4. <b>WVTX</b> or <b>WVTXR</b> with the id of the waveform to transmit.</p> <p>Repeat steps 2 - 4 as needed.</p> <p>Step 5. Any wave id can now be deleted and another wave of the same size can be created in its place.</p> <p>Example</p>  <p><b>Example</b></p>  <pre># Create a wave that consumes 50% of the total resource:

$ pigs wvag 16 0 5000000 0 16 5000000
2
$ pigs wvcap 50
0
$ pigs wvtx 0
11918
    </pre>   </dd> 
<dt><b>WVDEL wid</b> - Delete selected waveform</dt> 
 
 
<dd> <p>This command deletes the waveform with id <b>wid</b>.</p> <p>The wave is flagged for deletion. The resources used by the wave will only be reused when either of the following apply.</p> <p>- all waves with higher numbered wave ids have been deleted or have been flagged for deletion.</p> <p>- a new wave is created which uses exactly the same resources as the current wave (see the C source for gpioWaveCreate for details).</p> <p>Upon success nothing is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs wvdel 0

$ pigs wvdel 0
-66
ERROR: non existent wave id
    </pre>   </dd> 
<dt><b>WVHLT </b> - Stop waveform</dt> 
 
 
<dd> <p>This command aborts the transmission of the current waveform.</p> <p>Nothing is returned.</p> <p>This command is intended to stop a waveform started in the repeat mode.</p>  <p><b>Example</b></p>  <pre>$ pigs wvhlt
    </pre>   </dd> 
<dt><b>WVNEW </b> - Initialise a new waveform</dt> 
 
 
<dd> <p>This clears any existing waveform data ready for the creation of a new waveform.</p> <p>Nothing is returned.</p>  <p><b>Example</b></p>  <pre>$ pigs wvnew
    </pre>   </dd> 
<dt><b>WVSC ws</b> - Get waveform DMA CB stats</dt> 
 
 
<dd> <p>The statistic requested by <b>ws</b> is returned.</p> <p><b>ws</b> identifies the subcommand as follows.</p> <p>0 Get Cbs <br/> 1 Get High Cbs <br/> 2 Get Max Cbs</p>  <p><b>Example</b></p>  <pre>$ pigs wvas 4 9600 0 23 45 67 89 90
37

$ pigs wvsc 0
74
$ pigs wvsc 1
74
$ pigs wvsc 2
25016
    </pre>   </dd> 
<dt><b>WVSM ws</b> - Get waveform time stats</dt> 
 
 
<dd> <p>The statistic requested by <b>ws</b> is returned.</p> <p><b>ws</b> identifies the subcommand as follows.</p> <p>0 Get Micros <br/> 1 Get High Micros <br/> 2 Get Max Micros</p>  <p><b>Example</b></p>  <pre>$ pigs wvsm 0
5314
$ pigs wvsm 1
5314
$ pigs wvsm 2
1800000000
    </pre>   </dd> 
<dt><b>WVSP ws</b> - Get waveform pulse stats</dt> 
 
 
<dd> <p>The statistic requested by <b>ws</b> is returned.</p> <p><b>ws</b> identifies the subcommand as follows.</p> <p>0 Get Pulses <br/> 1 Get High Pulses <br/> 2 Get Max Pulses</p>  <p><b>Example</b></p>  <pre>$ pigs wvsp 0
37
$ pigs wvsp 1
37
$ pigs wvsp 2
12000
    </pre>   </dd> 
<dt><b>WVTX wid</b> - Transmits waveform once</dt> 
 
 
<dd> <p>This command transmits the waveform with id <b>wid</b> once.</p> <p>NOTE: Any hardware PWM started by <b>HP</b> will be cancelled.</p> <p>Upon success the number of DMA control blocks in the waveform is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs wvtx 1
75

$ pigs wvtx 2
-66
ERROR: non existent wave id
    </pre>   </dd> 
<dt><b>WVTXM wid wmde</b> - Transmits waveform using mode</dt> 
 
 
<dd> <p>This command transmits the waveform with id <b>wid</b> using mode <b>wmde</b>.</p> <p>The mode may be send once (0), send repeatedly (1), send once but first sync with previous wave (2), or send repeatedly but first sync with previous wave (3).</p> <p>WARNING: bad things may happen if you delete the previous waveform before it has been synced to the new waveform.</p> <p>NOTE: Any hardware PWM started by <b>HP</b> will be cancelled.</p> <p>Upon success the number of DMA control blocks in the waveform is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs wvtxm 1 3
75

$ pigs wvtxm 2 0
-66
ERROR: non existent wave id
    </pre>   </dd> 
<dt><b>WVTXR wid</b> - Transmits waveform repeatedly</dt> 
 
 
<dd> <p>This command transmits the waveform with id <b>wid</b> repeatedly.</p> <p>NOTE: Any hardware PWM started by <b>HP</b> will be cancelled.</p> <p>Upon success the number of DMA control blocks in the waveform is returned. On error a negative status code will be returned.</p>  <p><b>Example</b></p>  <pre>$ pigs wvtxr 1
75

$ pigs wvtxr 2
-66
ERROR: non existent wave id
    </pre>   </dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt><b>actv</b> - 0-1000000</dt> 
<dd> <p>The number of microseconds level changes are reported for once a noise filter has been triggered (by <b>stdy</b> microseconds of a stable level).</p>   </dd> 
<dt><b>b</b> - baud</dt> 
<dd>The command expects the baud rate in bits per second for the transmission of serial data (I2C/SPI/serial link, waves).   </dd> 
<dt><b>bctl</b> - BSC control word</dt> 
<dd>The command expects a BSC control word, see <b>BSCX</b>.   </dd> 
<dt><b>bit</b> - bit value (0-1)</dt> 
<dd>The command expects 0 or 1.   </dd> 
<dt><b>bits</b> - a bit mask</dt> 
<dd>A mask is used to select one or more GPIO. A GPIO is selected if bit (1&lt;&lt;GPIO) is set in the mask. <p>E.g. a mask of 6 (binary 110) select GPIO 1 and 2, a mask of 0x103 (binary 100000011) selects GPIO 0, 1, and 8.</p>   </dd> 
<dt><b>bv</b> - a byte value (0-255)</dt> 
<dd>The command expects a byte value.   </dd> 
<dt><b>bvs</b> - byte values (0-255)</dt> 
<dd>The command expects one or more byte values.   </dd> 
<dt><b>c</b> - SPI channel (0-1)</dt> 
<dd>The command expects a SPI channel.   </dd> 
<dt><b>cf</b> - hardware clock frequency (4689-250M, 13184-375M for the BCM2711)</dt> 
<dd>The command expects a frequency.   </dd> 
<dt><b>cs</b> - GPIO (0-31)</dt> 
<dd>The GPIO used for the slave select signal when bit banging SPI.   </dd> 
<dt><b>db</b> - serial data bits (1-32)</dt> 
<dd>The command expects the number of data bits per serial character.   </dd> 
<dt><b>dev</b> - a tty serial device (/dev/tty* or /dev/serial*)</dt> 
<dd>The command expects the name of a tty serial device, e.g.   <pre>/dev/ttyAMA0
/dev/ttyUSB0
/dev/tty0
/dev/serial0
    </pre>   </dd> 
<dt><b>event</b> - 0-31</dt> 
<dd>An event is a signal used to inform one or more consumers to start an action.   </dd> 
<dt><b>file</b> - a file name</dt> 
<dd>The file name must match an entry in /opt/pigpio/access.   </dd> 
<dt><b>from</b> - 0-2</dt> 
<dd>Position to seek from <b>FS</b>.   <pre>    From
0   start
1   current position
2   end
    </pre>   </dd> 
<dt><b>g</b> - GPIO (0-53)</dt> 
<dd>The command expects a GPIO. <p>There are 54 General Purpose Input Outputs (GPIO) named gpio0 through gpio53.</p> <p>They are split into two banks. Bank 1 consists of gpio0 through gpio31. Bank 2 consists of gpio32 through gpio53.</p> <p>All the GPIO which are safe for the user to read and write are in bank 1. Not all GPIO in bank 1 are safe though. Type 1 boards have 17 safe GPIO. Type 2 boards have 21. Type 3 boards have 26.</p> <p>See <b>HWVER</b>.</p> <p>The user GPIO are marked with an X in the following table.</p>   <pre>          0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
Type 1    X  X  -  -  X  -  -  X  X  X  X  X  -  -  X  X
Type 2    -  -  X  X  X  -  -  X  X  X  X  X  -  -  X  X
Type 3          X  X  X  X  X  X  X  X  X  X  X  X  X  X
                                                      
         16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31
Type 1    -  X  X  -  -  X  X  X  X  X  -  -  -  -  -  -
Type 2    -  X  X  -  -  -  X  X  X  X  -  X  X  X  X  X
Type 3    X  X  X  X  X  X  X  X  X  X  X  X  -  -  -  -
    </pre> <p>You are not prevented from writing to unsafe GPIO. The consequences of doing so range from no effect, to a crash, or corrupted data.</p>   </dd> 
<dt><b>h</b> - handle (&gt;=0)</dt> 
<dd>The command expects a handle. <p>A handle is a number referencing an object opened by one of <b>FO</b>, <b>I2CO</b>, <b>NO</b>, <b>SERO</b>, <b>SPIO</b>.</p>   </dd> 
<dt><b>ib</b> - I2C bus (&gt;=0)</dt> 
<dd>The command expects an I2C bus number.   </dd> 
<dt><b>id</b> - I2C device (0-0x7F)</dt> 
<dd>The command expects the address of an I2C device.   </dd> 
<dt><b>if</b> - I2C flags (0)</dt> 
<dd>The command expects an I2C flags value. No flags are currently defined.   </dd> 
<dt><b>L</b> - level (0-1)</dt> 
<dd>The command expects a GPIO level.   </dd> 
<dt><b>m</b> - mode (RW540123)</dt> 
<dd>The command expects a mode character. <p>Each GPIO can be configured to be in one of 8 different modes. The modes are named Input, Output, ALT0, ALT1, ALT2, ALT3, ALT4, and ALT5.</p> <p>To set the mode use the code for the mode.</p> <p>The value is returned by the mode get command.</p>   <pre>Mode    Input   Output   ALT0   ALT1   ALT2   ALT3   ALT4   ALT5
Code      R        W       0      1      2      3      4      5
Value     0        1       4      5      6      7      3      2
    </pre>   </dd> 
<dt><b>miso</b> - GPIO (0-31)</dt> 
<dd>The GPIO used for the MISO signal when bit banging SPI.   </dd> 
<dt><b>mode</b> - file open mode</dt> 
<dd>One of the following values.   <pre>        Value   Meaning
READ      1     open file for reading
WRITE     2     open file for writing
RW        3     open file for reading and writing
    </pre> <p>The following values can be or'd into the mode.</p>   <pre>         Value   Meaning
APPEND   4       All writes append data to the end of the file
CREATE   8       The file is created if it doesn't exist
TRUNC    16      The file is truncated
    </pre>   </dd> 
<dt><b>mosi</b> - GPIO (0-31)</dt> 
<dd>The GPIO used for the MOSI signal when bit banging SPI.   </dd> 
<dt><b>name</b> - the name of a script</dt> 
<dd>Only alphanumeric characters, '-' and '_' are allowed in the name.   </dd> 
<dt><b>num</b> - maximum number of bytes to return (1-)</dt> 
<dd>The command expects the maximum number of bytes to return. <p>For the I2C and SPI commands the requested number of bytes will always be returned.</p> <p>For the serial and file commands the smaller of the number of bytes available to be read (which may be zero) and <b>num</b> bytes will be returned.</p>   </dd> 
<dt><b>o</b> - offset (&gt;=0)</dt> 
<dd>Serial data is stored offset microseconds from the start of the waveform.   </dd> 
<dt><b>p</b> - PUD (ODU)</dt> 
<dd>The command expects a PUD character. <p>Each GPIO can be configured to use or not use an internal pull up or pull down resistor. This is useful to provide a default state for inputs.</p> <p>A pull up will default the input to 1 (high).</p> <p>A pull down will default the input to 0 (low).</p> <p>To set the pull up down state use the command character for the state.</p>   <pre>Pull Up Down      Off Pull Down Pull Up
Command Character   O         D       U
    </pre> <p>There is no mechanism to read the pull up down state.</p>   </dd> 
<dt><b>pad</b> - 0-2</dt> 
<dd>A set of GPIO which share common drivers.   <pre>Pad   GPIO
0     0-27
1     28-45
2     46-53
    </pre>   </dd> 
<dt><b>padma</b> - 1-16</dt> 
<dd>The mA which may be drawn from each GPIO whilst still guaranteeing the high and low levels.   </dd> 
<dt><b>pars</b> - script parameters</dt> 
<dd>The command expects 0 to 10 numbers as parameters to be passed to the script.   </dd> 
<dt><b>pat</b> - a file name pattern</dt> 
<dd>A file path which may contain wildcards. To be accessible the path must match an entry in /opt/pigpio/access.   </dd> 
<dt><b>pdc</b> - hardware PWM dutycycle (0-1000000)</dt> 
<dd>The command expects a dutycycle.   </dd> 
<dt><b>percent</b> - percent (1-100)</dt> 
<dd>The percent of wave resources to allocate to a wave. It can be useful to create waves of fixed sizes to prevent wave fragmentation (where there are plenty of resources but not a large enough contiguous space).   </dd> 
<dt><b>pf</b> - hardware PWM frequency (1-125M, 1-187.5M for the BCM2711)</dt> 
<dd>The command expects a frequency.   </dd> 
<dt><b>pl</b> - pulse length (1-100)</dt> 
<dd>The command expects a pulse length in microseconds.   </dd> 
<dt><b>r</b> - register (0-255)</dt> 
<dd>The command expects an I2C register number.   </dd> 
<dt><b>sb</b> - serial stop (half) bits (2-8)</dt> 
<dd>The command expects the number of stop (half) bits per serial character.   </dd> 
<dt><b>scl</b> - user GPIO (0-31)</dt> 
<dd>The command expects the number of the GPIO to be used for SCL when bit banging I2C.   </dd> 
<dt><b>sclk</b> - user GPIO (0-31)</dt> 
<dd>The GPIO used for the SCLK signal when bit banging SPI.   </dd> 
<dt><b>sda</b> - user GPIO (0-31)</dt> 
<dd>The command expects the number of the GPIO to be used for SDA when bit banging I2C.   </dd> 
<dt><b>sef</b> - serial flags (32 bits)</dt> 
<dd>The command expects a flag value. No serial flags are currently defined.   </dd> 
<dt><b>sid</b> - script id (&gt;= 0)</dt> 
<dd>The command expects a script id as returned by a call to <b>PROC</b>.   </dd> 
<dt><b>spf</b> - SPI flags (32 bits)</dt> 
<dd>See <b>SPIO</b> and <b>BSPIO</b>.   </dd> 
<dt><b>stdy</b> - 0-300000</dt> 
<dd> <p>The number of microseconds level changes must be stable for before reporting the level changed (<b>FG</b>) or triggering the active part of a noise filter (<b>FN</b>).</p>   </dd> 
<dt><b>str</b> - a string</dt> 
<dd>The command expects a string.   </dd> 
<dt><b>t</b> - a string</dt> 
<dd>The command expects a string.   </dd> 
<dt><b>trips</b> - triplets</dt> 
<dd>The command expects 1 or more triplets of GPIO on, GPIO off, delay. <p>E.g. 0x400000 0 100000 0 0x400000 900000 defines two pulses as follows</p>   <pre>     GPIO on           GPIO off           delay
0x400000 (GPIO 22)           0 (None) 100000 (1/10th s)
          0 (None) 0x400000 (GPIO 22) 900000 (9/10th s)
    </pre>   </dd> 
<dt><b>u</b> - user GPIO (0-31)</dt> 
<dd>The command expects the number of a user GPIO. <p>A number of commands are restricted to GPIO in bank 1, in particular the PWM commands, the servo command, the watchdog command, and the notification command.</p> <p>It is your responsibility to ensure that the PWM and servo commands are only used on safe GPIO.</p> <p>See <b>g</b></p>   </dd> 
<dt><b>uvs</b> - values</dt> 
<dd>The command expects an arbitrary number of &gt;=0 values (possibly none). Any after the first two must be &lt;= 255.   </dd> 
<dt><b>v</b> - value</dt> 
<dd>The command expects a number.   </dd> 
<dt><b>wid</b> - wave id (&gt;=0)</dt> 
<dd>The command expects a wave id. <p>When a waveform is created it is given an id (0, 1, 2, ...).</p>   </dd> 
<dt><b>wmde</b> - mode (0-3)</dt> 
<dd>The command expects a wave transmission mode. <p>0 = send once <br/> 1 = send repeatedly <br/> 2 = send once but first sync with previous wave <br/> 3 = send repeatedly but first sync with previous wave</p>   </dd> 
<dt><b>ws</b> - wave stats sucommand (0-2)</dt> 
<dd>The command expects a subcommand. <p>0 = current value. <br/> 1 = highest value so far. <br/> 2 = maximum possible value.</p>   </dd> 
<dt><b>wv</b> - word value (0-65535)</dt> 
<dd>The command expects a word value.   </dd>
</dl> <h2>SCRIPTS</h2>
<p>Scripts are programs to be stored and executed by the pigpio daemon. They are intended to mitigate any performance problems associated with the pigpio daemon server/client model.</p>
 <h3>Example</h3>
<p>A trivial example might be useful. Suppose you want to toggle a GPIO on and off as fast as possible.</p>
<p>From the command line you could write</p>

<pre>for ((i=0; i&lt;1000;i++)); do pigs w 22 1 w 22 0; done
</pre>
<p>Timing that you will see it takes about 14 seconds, or roughly 70 toggles per second.</p>
<p>Using the pigpio Python module you could use code such as</p>

<pre>#!/usr/bin/env python

import time

import pigpio

PIN=4

TOGGLE=10000

pi = pigpio.pi() # Connect to local Pi.

s = time.time()

for i in range(TOGGLE):
   pi.write(PIN, 1)
   pi.write(PIN, 0)

e = time.time()

print(&quot;pigpio did {} toggles per second&quot;.format(int(TOGGLE/(e-s))))

pi.stop()
</pre>
<p>Timing that shows a speed improvement to roughly 800 toggles per second.</p>
<p>Now let's use a script.</p>

<pre>pigs proc tag 999 w 22 1 w 22 0 dcr p0 jp 999
</pre>
<p>Ignore the details for now.</p>
<p>Let's time the script running.</p>
<p>Again, ignore the details for now.</p>

<pre>time (pigs procr 0 10000000; while a=$(pigs procp 0); [[ ${a::1} -eq 2 ]];.br
 do sleep 0.2; done)
</pre>
<p>The script takes roughly 12 seconds to complete, or 800,000 toggles per second.</p>
<p>That is the advantage of a stored script.</p>
<p>Some details.</p>

<pre>pigs proc tag 999 w 22 1 w 22 0 dcr p0 jp 999
</pre>
<p>proc introduces a script. Everything after proc is part of the script. <br/> tag 999 names the current position in the script. <br/> w 22 1 writes 1 to GPIO 22. <br/> w 22 0 writes 0 to GPIO 22. <br/> dcr p0 decrements parameter 0. <br/> jp 999 jumps to tag 999 if the result is positive.</p>

<pre>time (pigs procr 0 10000000; while a=$(pigs procp 0); [[ ${a::1} -eq 2 ]];.br
 do sleep 0.2; done)
</pre>
<p>pigs procr 0 10000000 starts script 0 with parameter 0 of 10 million.</p>
<p>The rest is bash apart from</p>
<p>pigs procp 0 asks for the status and parameters of script 0. The status will be 2 while the script is running and 1 when it is complete.</p>
 <h3>Virtual machine</h3>
<p>A script runs within a virtual machine with</p>
<p>a 32 bit accumulator A. <br/> a flags register F. <br/> a program counter PC.</p>
<p>Each script has</p>
<p>10 parameters named 0 through 9. <br/> 150 variables named 0 through 149. <br/> 50 labels which are named by any unique number.</p>
 <h3>Commands</h3>
<p>Many pigpio commands may be used within a script. However some commands do not work within the script model as designed and are not permitted.</p>
<p>The following commands are not permitted within a script:</p>
<p>File - FL FO FR FW</p>
<p>I2C - BI2CZ I2CPK I2CRD I2CRI I2CRK I2CWD I2CWI I2CWK I2CZ</p>
<p>Misc - BSCX CF1 CF2 SHELL</p>
<p>Script control - PARSE PROC PROCD PROCP PROCR PROCS PROCU</p>
<p>Serial - SERO SERR SERW SLR</p>
<p>SPI - BSPIO BSPIX SPIR SPIW SPIX</p>
<p>Waves - WVAG WVAS WVCHA WVGO WVGOR</p>
<p>The following commands are only permitted within a script:</p>

<pre>Command Description                                   Definition
ADD x   Add x to accumulator                          A+=x; F=A
AND x   And x with accumulator                        A&amp;=x; F=A
CALL L  Call subroutine at tag L                      push(PC+1); PC=L
CMP x   Compare x with accumulator                    F=A-x
DCR y   Decrement register                            --*y; F=*y
DCRA    Decrement accumulator                         --A; F=A
DIV x   Divide x into accumulator                     A/=x; F=A
EVTWT   Wait for an event to occur                    A=wait(x); F=A
HALT    Halt                                          Halt
INR y   Increment register                            ++*y; F=*y
INRA    Increment accumulator                         ++A; F=A
JM L    Jump if minus to tag L                        if (F&lt;0) PC=L
JMP L   Jump to tag L                                 PC=L
JNZ L   Jump if non-zero to tag L                     if (F) PC=L
JP L    Jump if positive to tag L                     if (F&gt;=0) PC=L
JZ L    Jump if zero to tag L                         if (!F) PC=L
LD y x  Load register with x                          *y=x
LDA x   Load accumulator with x                       A=x
MLT x   Multiply x with accumulator                   A*=x; F=A
MOD x   Modulus x with accumulator                    A%=x; F=A
OR x    Or x with accumulator                         A|=x; F=A
POP y   Pop register                                  y=pop()
POPA    Pop accumulator                               A=pop()
PUSH y  Push register                                 push(y)
PUSHA   Push accumulator                              push(A)
RET     Return from subroutine                        PC=pop()
RL y x  Rotate left register x bits                   *y&lt;&lt;=x; F=*y
RLA x   Rotate left accumulator x bits                A&lt;&lt;=x; F=A
RR y x  Rotate right register x bits                  *y&gt;&gt;=x; F=*y
RRA x   Rotate right accumulator x bits               A&gt;&gt;=x; F=A
STA y   Store accumulator in register                 y=A
SUB x   Subtract x from accumulator                   A-=x; F=A
SYS str Run external script (/opt/pigpio/cgi/str)     system(str); F=A
TAG L   Label the current script position             N/A
WAIT x  Wait for a GPIO in x to change state          A=wait(x); F=A
X y1 y2 Exchange contents of registers y1 and y2      t=*y1;*y1=*y2;*y2=t
XA y    Exchange contents of accumulator and register t=A;A=*y;*y=t
XOR x   Xor x with accumulator                        A^=x; F=A
</pre>
<p>x may be a constant, a parameter (p0-p9), or a variable (v0-v149).</p>
<p>y may be a parameter (p0-p9), or a variable (v0-v149). If p or v isn't specified y is assumed to be a variable.</p>
<p>The EVTWT command parameter is a bit-mask with 1 set for events of interest.</p>
<p>The WAIT command parameter is a bit-mask with 1 set for GPIO of interest.</p>
<p>The SYS script receives two unsigned parameters: the accumulator A and the current GPIO levels.</p>

 <h2>SEE ALSO</h2>
<p>pigpiod(1), pig2vcd(1), pigpio(3), pigpiod_if(3), pigpiod_if2(3)</p> <h2>AUTHOR</h2>
<p>joan@abyz.me.uk</p>
