---
title: "pigpiod_if2(3)"
name: "pigpiod_if2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pigpiod_if2/"
description: "pigpiod_if2 – A C library to interface to the pigpio daemon."
---

<p>pigpiod_if2 – A C library to interface to the pigpio daemon.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pigpiod_if2.h&gt;</code></pre><p>gcc -Wall -pthread -o prog prog.c -lpigpiod_if2 -lrt</p><p>./prog</p><h2>DESCRIPTION</h2>
<p>pigpiod_if2 is a C library for the Raspberry which allows control of the GPIO via the socket interface to the pigpio daemon.</p>

 <h3>Features</h3>
<p>o hardware timed PWM on any of GPIO 0-31</p>

<p>o hardware timed servo pulses on any of GPIO 0-31</p>

<p>o callbacks when any of GPIO 0-31 change state</p>

<p>o callbacks at timed intervals</p>

<p>o reading/writing all of the GPIO in a bank as one operation</p>

<p>o individually setting GPIO modes, reading and writing</p>

<p>o notifications when any of GPIO 0-31 change state</p>

<p>o the construction of output waveforms with microsecond timing</p>

<p>o rudimentary permission control over GPIO</p>

<p>o a simple interface to start and stop new threads</p>

<p>o I2C, SPI, and serial link wrappers</p>

<p>o creating and running scripts on the pigpio daemon</p>

 <h3>GPIO</h3>
<p>ALL GPIO are identified by their Broadcom number.</p>

 <h3>Notes</h3>
<p>The PWM and servo pulses are timed using the DMA and PWM/PCM peripherals.</p>

 <h3>Usage</h3>
<p>Include &lt;pigpiod_if2.h&gt; in your source files.</p>

<p>Assuming your source is in prog.c use the following command to build</p>

<pre>gcc -Wall -pthread -o prog prog.c -lpigpiod_if2 -lrt
</pre>

<p>to run make sure the pigpio daemon is running</p>

<pre>sudo pigpiod

 ./prog # sudo is not required to run programs linked to pigpiod_if2
</pre>

<p>For examples see x_pigpiod_if2.c within the pigpio archive file.</p>

 <h3>Notes</h3>
<p>All the functions which return an int return &lt; 0 on error</p>

 <h2>OVERVIEW</h2> <h3>ESSENTIAL</h3>
<p>pigpio_start Connects to a pigpio daemon <br/> pigpio_stop Disconnects from a pigpio daemon</p> <h3>BASIC</h3>
<p>set_mode Set a GPIO mode <br/> get_mode Get a GPIO mode</p>
<p>set_pull_up_down Set/clear GPIO pull up/down resistor</p>
<p>gpio_read Read a GPIO <br/> gpio_write Write a GPIO</p> <h3>PWM (overrides servo commands on same GPIO)</h3>
<p>set_PWM_dutycycle Start/stop PWM pulses on a GPIO <br/> set_PWM_frequency Configure PWM frequency for a GPIO <br/> set_PWM_range Configure PWM range for a GPIO</p>
<p>get_PWM_dutycycle Get the PWM dutycycle in use on a GPIO <br/> get_PWM_frequency Get configured PWM frequency for a GPIO <br/> get_PWM_range Get configured PWM range for a GPIO</p>
<p>get_PWM_real_range Get underlying PWM range for a GPIO</p> <h3>Servo (overrides PWM commands on same GPIO)</h3>
<p>set_servo_pulsewidth Start/stop servo pulses on a GPIO</p>
<p>get_servo_pulsewidth Get the servo pulsewidth in use on a GPIO</p> <h3>INTERMEDIATE</h3>
<p>gpio_trigger Send a trigger pulse to a GPIO.</p>
<p>set_watchdog Set a watchdog on a GPIO.</p>
<p>read_bank_1 Read all GPIO in bank 1 <br/> read_bank_2 Read all GPIO in bank 2</p>
<p>clear_bank_1 Clear selected GPIO in bank 1 <br/> clear_bank_2 Clear selected GPIO in bank 2</p>
<p>set_bank_1 Set selected GPIO in bank 1 <br/> set_bank_2 Set selected GPIO in bank 2</p>
<p>callback Create GPIO level change callback <br/> callback_ex Create GPIO level change callback, extended</p>
<p>callback_cancel Cancel a callback</p>
<p>wait_for_edge Wait for GPIO level change</p>
<p>start_thread Start a new thread <br/> stop_thread Stop a previously started thread</p> <h3>ADVANCED</h3>
<p>notify_open Request a notification handle <br/> notify_begin Start notifications for selected GPIO <br/> notify_pause Pause notifications <br/> notify_close Close a notification</p>
<p>hardware_clock Start hardware clock on supported GPIO</p>
<p>hardware_PWM Start hardware PWM on supported GPIO</p>
<p>set_glitch_filter Set a glitch filter on a GPIO <br/> set_noise_filter Set a noise filter on a GPIO</p>
<p>set_pad_strength Sets a pads drive strength <br/> get_pad_strength Gets a pads drive strength</p>
<p>shell_ Executes a shell command</p> <h3>Custom</h3>
<p>custom_1 User custom function 1 <br/> custom_2 User custom function 2</p> <h3>Events</h3>
<p>event_callback Sets a callback for an event <br/> event_callback_ex Sets a callback for an event, extended</p>
<p>event_callback_cancel Cancel an event callback</p>
<p>event_trigger Triggers an event</p>
<p>wait_for_event Wait for an event</p> <h3>Scripts</h3>
<p>store_script Store a script <br/> run_script Run a stored script <br/> update_script Set a scripts parameters <br/> script_status Get script status and parameters <br/> stop_script Stop a running script <br/> delete_script Delete a stored script</p> <h3>I2C</h3>
<p>i2c_open Opens an I2C device <br/> i2c_close Closes an I2C device</p>
<p>i2c_write_quick smbus write quick</p>
<p>i2c_read_byte smbus read byte <br/> i2c_write_byte smbus write byte</p>
<p>i2c_read_byte_data smbus read byte data <br/> i2c_write_byte_data smbus write byte data</p>
<p>i2c_read_word_data smbus read word data <br/> i2c_write_word_data smbus write word data</p>
<p>i2c_read_block_data smbus read block data <br/> i2c_write_block_data smbus write block data</p>
<p>i2c_read_i2c_block_data smbus read I2C block data <br/> i2c_write_i2c_block_data smbus write I2C block data</p>
<p>i2c_read_device Reads the raw I2C device <br/> i2c_write_device Writes the raw I2C device</p>
<p>i2c_process_call smbus process call <br/> i2c_block_process_call smbus block process call</p>
<p>i2c_zip Performs multiple I2C transactions</p> <h3>I2C BIT BANG</h3>
<p>bb_i2c_open Opens GPIO for bit banging I2C <br/> bb_i2c_close Closes GPIO for bit banging I2C</p>
<p>bb_i2c_zip Performs bit banged I2C transactions</p> <h3>I2C/SPI SLAVE</h3>
<p>bsc_xfer I2C/SPI as slave transfer <br/> bsc_i2c I2C as slave transfer</p> <h3>SERIAL</h3>
<p>serial_open Opens a serial device <br/> serial_close Closes a serial device</p>
<p>serial_read_byte Reads a byte from a serial device <br/> serial_write_byte Writes a byte to a serial device</p>
<p>serial_read Reads bytes from a serial device <br/> serial_write Writes bytes to a serial device</p>
<p>serial_data_available Returns number of bytes ready to be read</p> <h3>SERIAL BIT BANG (read only)</h3>
<p>bb_serial_read_open Opens a GPIO for bit bang serial reads <br/> bb_serial_read_close Closes a GPIO for bit bang serial reads</p>
<p>bb_serial_invert Invert serial logic (1 invert, 0 normal)</p>
<p>bb_serial_read Reads bit bang serial data from a GPIO</p> <h3>SPI</h3>
<p>spi_open Opens a SPI device <br/> spi_close Closes a SPI device</p>
<p>spi_read Reads bytes from a SPI device <br/> spi_write Writes bytes to a SPI device <br/> spi_xfer Transfers bytes with a SPI device</p> <h3>SPI BIT BANG</h3>
<p>bb_spi_open Opens GPIO for bit banging SPI <br/> bb_spi_close Closes GPIO for bit banging SPI</p>
<p>bb_spi_xfer Transfers bytes with bit banging SPI</p> <h3>FILES</h3>
<p>file_open Opens a file <br/> file_close Closes a file</p>
<p>file_read Reads bytes from a file <br/> file_write Writes bytes to a file</p>
<p>file_seek Seeks to a position within a file</p>
<p>file_list List files which match a pattern</p> <h3>WAVES</h3>
<p>wave_clear Deletes all waveforms</p>
<p>wave_add_new Starts a new waveform <br/> wave_add_generic Adds a series of pulses to the waveform <br/> wave_add_serial Adds serial data to the waveform</p>
<p>wave_create Creates a waveform from added data <br/> wave_create_and_pad Creates a waveform of fixed size from added data <br/> wave_delete Deletes one or more waveforms</p>
<p>wave_send_once Transmits a waveform once <br/> wave_send_repeat Transmits a waveform repeatedly <br/> wave_send_using_mode Transmits a waveform in the chosen mode</p>
<p>wave_chain Transmits a chain of waveforms</p>
<p>wave_tx_at Returns the current transmitting waveform</p>
<p>wave_tx_busy Checks to see if the waveform has ended</p>
<p>wave_tx_stop Aborts the current waveform</p>
<p>wave_get_cbs Length in cbs of the current waveform <br/> wave_get_high_cbs Length of longest waveform so far <br/> wave_get_max_cbs Absolute maximum allowed cbs</p>
<p>wave_get_micros Length in micros of the current waveform <br/> wave_get_high_micros Length of longest waveform so far <br/> wave_get_max_micros Absolute maximum allowed micros</p>
<p>wave_get_pulses Length in pulses of the current waveform <br/> wave_get_high_pulses Length of longest waveform so far <br/> wave_get_max_pulses Absolute maximum allowed pulses</p> <h3>UTILITIES</h3>
<p>get_current_tick Get current tick (microseconds)</p>
<p>get_hardware_revision Get hardware revision <br/> get_pigpio_version Get the pigpio version <br/> pigpiod_if_version Get the pigpiod_if2 version</p>
<p>pigpio_error Get a text description of an error code.</p>
<p>time_sleep Sleeps for a float number of seconds <br/> time_time Float number of seconds since the epoch</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>double time_time(void)</b></dt> 
 
 
<dd>Return the current time in seconds since the Epoch.  </dd> 
<dt><b>void time_sleep(double seconds)</b></dt> 
 
 
<dd>Delay execution for a given number of seconds.    <pre>seconds: the number of seconds to delay.
    </pre>  </dd> 
<dt><b>char *pigpio_error(int errnum)</b></dt> 
 
 
<dd>Return a text description for an error code.    <pre>errnum: the error code.
    </pre>  </dd> 
<dt><b>unsigned pigpiod_if_version(void)</b></dt> 
 
 
<dd>Return the pigpiod_if2 version.  </dd> 
<dt><b>pthread_t *start_thread(gpioThreadFunc_t thread_func, void *userdata)</b></dt> 
 
 
<dd>Starts a new thread of execution with thread_func as the main routine.    <pre>thread_func: the main function for the new thread.
   userdata: a pointer to an arbitrary argument.
    </pre>  <p>Returns a pointer to pthread_t if OK, otherwise NULL.</p>  <p>The function is passed the single argument userdata.</p>  <p>The thread can be cancelled by passing the pointer to pthread_t to <b>stop_thread</b>.</p>  </dd> 
<dt><b>void stop_thread(pthread_t *pth)</b></dt> 
 
 
<dd>Cancels the thread pointed at by pth.    <pre>pth: the thread to be stopped.
    </pre>  <p>No value is returned.</p>  <p>The thread to be stopped should have been started with <b>start_thread</b>.</p>  </dd> 
<dt><b>int pigpio_start(char *addrStr, char *portStr)</b></dt> 
 
 
<dd>Connect to the pigpio daemon. Reserving command and notification streams.    <pre>addrStr: specifies the host or IP address of the Pi running the
         pigpio daemon.  It may be NULL in which case localhost
         is used unless overridden by the PIGPIO_ADDR environment
         variable.

portStr: specifies the port address used by the Pi running the
         pigpio daemon.  It may be NULL in which case &quot;8888&quot;
         is used unless overridden by the PIGPIO_PORT environment
         variable.
    </pre>  <p>Returns an integer value greater than or equal to zero if OK.</p>  <p>This value is passed to the GPIO routines to specify the Pi to be operated on.</p>  </dd> 
<dt><b>void pigpio_stop(int pi)</b></dt> 
 
 
<dd>Terminates the connection to a pigpio daemon and releases resources used by the library.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  </dd> 
<dt><b>int set_mode(int pi, unsigned gpio, unsigned mode)</b></dt> 
 
 
<dd>Set the GPIO mode.    <pre>  pi: &gt;=0 (as returned by <b>pigpio_start</b>).
gpio: 0-53.
mode: PI_INPUT, PI_OUTPUT, PI_ALT0, PI_ALT1,
      PI_ALT2, PI_ALT3, PI_ALT4, PI_ALT5.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_GPIO, PI_BAD_MODE, or PI_NOT_PERMITTED.</p>  </dd> 
<dt><b>int get_mode(int pi, unsigned gpio)</b></dt> 
 
 
<dd>Get the GPIO mode.    <pre>  pi: &gt;=0 (as returned by <b>pigpio_start</b>).
gpio: 0-53.
    </pre>  <p>Returns the GPIO mode if OK, otherwise PI_BAD_GPIO.</p>  </dd> 
<dt><b>int set_pull_up_down(int pi, unsigned gpio, unsigned pud)</b></dt> 
 
 
<dd>Set or clear the GPIO pull-up/down resistor.    <pre>  pi: &gt;=0 (as returned by <b>pigpio_start</b>).
gpio: 0-53.
 pud: PI_PUD_UP, PI_PUD_DOWN, PI_PUD_OFF.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_GPIO, PI_BAD_PUD, or PI_NOT_PERMITTED.</p>  </dd> 
<dt><b>int gpio_read(int pi, unsigned gpio)</b></dt> 
 
 
<dd>Read the GPIO level.    <pre>  pi: &gt;=0 (as returned by <b>pigpio_start</b>).
gpio:0-53.
    </pre>  <p>Returns the GPIO level if OK, otherwise PI_BAD_GPIO.</p>  </dd> 
<dt><b>int gpio_write(int pi, unsigned gpio, unsigned level)</b></dt> 
 
 
<dd>Write the GPIO level.    <pre>   pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 gpio: 0-53.
level: 0, 1.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_GPIO, PI_BAD_LEVEL, or PI_NOT_PERMITTED.</p>  <p>Notes</p>  <p>If PWM or servo pulses are active on the GPIO they are switched off.</p>  </dd> 
<dt><b>int set_PWM_dutycycle(int pi, unsigned user_gpio, unsigned dutycycle)</b></dt> 
 
 
<dd>Start (non-zero dutycycle) or stop (0) PWM pulses on the GPIO.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
dutycycle: 0-range (range defaults to 255).
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_DUTYCYCLE, or PI_NOT_PERMITTED. Notes</p>  <p>The <b>set_PWM_range</b> function may be used to change the default range of 255.</p>  </dd> 
<dt><b>int get_PWM_dutycycle(int pi, unsigned user_gpio)</b></dt> 
 
 
<dd>Return the PWM dutycycle in use on a GPIO.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO or PI_NOT_PWM_GPIO.</p>  <p>For normal PWM the dutycycle will be out of the defined range for the GPIO (see <b>get_PWM_range</b>).</p>  <p>If a hardware clock is active on the GPIO the reported dutycycle will be 500000 (500k) out of 1000000 (1M).</p>  <p>If hardware PWM is active on the GPIO the reported dutycycle will be out of a 1000000 (1M).</p>  </dd> 
<dt><b>int set_PWM_range(int pi, unsigned user_gpio, unsigned range)</b></dt> 
 
 
<dd>Set the range of PWM values to be used on the GPIO.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
    range: 25-40000.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_DUTYRANGE, or PI_NOT_PERMITTED.</p>  <p>Notes</p>  <p>If PWM is currently active on the GPIO its dutycycle will be scaled to reflect the new range.</p>  <p>The real range, the number of steps between fully off and fully on for each of the 18 available GPIO frequencies is</p>    <pre>  25(#1),    50(#2),   100(#3),   125(#4),    200(#5),    250(#6),
 400(#7),   500(#8),   625(#9),   800(#10),  1000(#11),  1250(#12),
2000(#13), 2500(#14), 4000(#15), 5000(#16), 10000(#17), 20000(#18)
    </pre>  <p>The real value set by set_PWM_range is (dutycycle * real range) / range.</p>  </dd> 
<dt><b>int get_PWM_range(int pi, unsigned user_gpio)</b></dt> 
 
 
<dd>Get the range of PWM values being used on the GPIO.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
    </pre>  <p>Returns the dutycycle range used for the GPIO if OK, otherwise PI_BAD_USER_GPIO.</p>  <p>If a hardware clock or hardware PWM is active on the GPIO the reported range will be 1000000 (1M).</p>  </dd> 
<dt><b>int get_PWM_real_range(int pi, unsigned user_gpio)</b></dt> 
 
 
<dd>Get the real underlying range of PWM values being used on the GPIO.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
    </pre>  <p>Returns the real range used for the GPIO if OK, otherwise PI_BAD_USER_GPIO.</p>  <p>If a hardware clock is active on the GPIO the reported real range will be 1000000 (1M).</p>  <p>If hardware PWM is active on the GPIO the reported real range will be approximately 250M divided by the set PWM frequency.</p>    </dd> 
<dt><b>int set_PWM_frequency(int pi, unsigned user_gpio, unsigned frequency)</b></dt> 
 
 
<dd>Set the frequency (in Hz) of the PWM to be used on the GPIO.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
frequency: &gt;=0 (Hz).
    </pre>  <p>Returns the numerically closest frequency if OK, otherwise PI_BAD_USER_GPIO or PI_NOT_PERMITTED.</p>  <p>If PWM is currently active on the GPIO it will be switched off and then back on at the new frequency.</p>  <p>Each GPIO can be independently set to one of 18 different PWM frequencies.</p>  <p>The selectable frequencies depend upon the sample rate which may be 1, 2, 4, 5, 8, or 10 microseconds (default 5). The sample rate is set when the pigpio daemon is started.</p>  <p>The frequencies for each sample rate are:</p>    <pre>                       Hertz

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
    </pre>  </dd> 
<dt><b>int get_PWM_frequency(int pi, unsigned user_gpio)</b></dt> 
 
 
<dd>Get the frequency of PWM being used on the GPIO.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
    </pre>  <p>For normal PWM the frequency will be that defined for the GPIO by <b>set_PWM_frequency</b>.</p>  <p>If a hardware clock is active on the GPIO the reported frequency will be that set by <b>hardware_clock</b>.</p>  <p>If hardware PWM is active on the GPIO the reported frequency will be that set by <b>hardware_PWM</b>.</p>  <p>Returns the frequency (in hertz) used for the GPIO if OK, otherwise PI_BAD_USER_GPIO.</p>  </dd> 
<dt><b>int set_servo_pulsewidth(int pi, unsigned user_gpio, unsigned pulsewidth)</b></dt> 
 
 
<dd>Start (500-2500) or stop (0) servo pulses on the GPIO.    <pre>        pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 user_gpio: 0-31.
pulsewidth: 0 (off), 500 (anti-clockwise) - 2500 (clockwise).
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_PULSEWIDTH or PI_NOT_PERMITTED.</p>  <p>The selected pulsewidth will continue to be transmitted until changed by a subsequent call to set_servo_pulsewidth.</p>  <p>The pulsewidths supported by servos varies and should probably be determined by experiment. A value of 1500 should always be safe and represents the mid-point of rotation.</p>  <p>You can DAMAGE a servo if you command it to move beyond its limits.</p>  <p>OTHER UPDATE RATES:</p>  <p>This function updates servos at 50Hz. If you wish to use a different update frequency you will have to use the PWM functions.</p>    <pre>Update Rate (Hz)     50   100  200  400  500
1E6/Hz            20000 10000 5000 2500 2000
    </pre>  <p>Firstly set the desired PWM frequency using <b>set_PWM_frequency</b>.</p>  <p>Then set the PWM range using <b>set_PWM_range</b> to 1E6/Hz. Doing this allows you to use units of microseconds when setting the servo pulsewidth.</p>  <p>E.g. If you want to update a servo connected to GPIO 25 at 400Hz</p>    <pre>set_PWM_frequency(25, 400);
set_PWM_range(25, 2500);
    </pre>  <p>Thereafter use the <b>set_PWM_dutycycle</b> function to move the servo, e.g. set_PWM_dutycycle(25, 1500) will set a 1500 us pulse.</p>  </dd> 
<dt><b>int get_servo_pulsewidth(int pi, unsigned user_gpio)</b></dt> 
 
 
<dd>Return the servo pulsewidth in use on a GPIO.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO or PI_NOT_SERVO_GPIO.</p>  </dd> 
<dt><b>int notify_open(int pi)</b></dt> 
 
 
<dd>Get a free notification handle.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  <p>Returns a handle greater than or equal to zero if OK, otherwise PI_NO_HANDLE.</p>  <p>A notification is a method for being notified of GPIO state changes via a pipe.</p>  <p>Pipes are only accessible from the local machine so this function serves no purpose if you are using the library from a remote machine. The in-built (socket) notifications provided by <b>callback</b> should be used instead.</p>  <p>Notifications for handle x will be available at the pipe named /dev/pigpiox (where x is the handle number). E.g. if the function returns 15 then the notifications must be read from /dev/pigpio15.</p>  </dd> 
<dt><b>int notify_begin(int pi, unsigned handle, uint32_t bits)</b></dt> 
 
 
<dd>Start notifications on a previously opened handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: 0-31 (as returned by <b>notify_open</b>)
  bits: a mask indicating the GPIO to be notified.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  <p>The notification sends state changes for each GPIO whose corresponding bit in bits is set.</p>  <p>Each notification occupies 12 bytes in the fifo as follows:</p>    <pre>typedef struct
{
   uint16_t seqno;
   uint16_t flags;
   uint32_t tick;
   uint32_t level;
} gpioReport_t;
    </pre>  <p>seqno: starts at 0 each time the handle is opened and then increments by one for each report.</p>  <p>flags: three flags are defined, PI_NTFY_FLAGS_WDOG, PI_NTFY_FLAGS_ALIVE, and PI_NTFY_FLAGS_EVENT.</p>  <p>If bit 5 is set (PI_NTFY_FLAGS_WDOG) then bits 0-4 of the flags indicate a GPIO which has had a watchdog timeout.</p>  <p>If bit 6 is set (PI_NTFY_FLAGS_ALIVE) this indicates a keep alive signal on the pipe/socket and is sent once a minute in the absence of other notification activity.</p>  <p>If bit 7 is set (PI_NTFY_FLAGS_EVENT) then bits 0-4 of the flags indicate an event which has been triggered.</p>  <p>tick: the number of microseconds since system boot. It wraps around after 1h12m.</p>  <p>level: indicates the level of each GPIO. If bit 1&lt;&lt;x is set then GPIO x is high.</p>  </dd> 
<dt><b>int notify_pause(int pi, unsigned handle)</b></dt> 
 
 
<dd>Pause notifications on a previously opened handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: 0-31 (as returned by <b>notify_open</b>)
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  <p>Notifications for the handle are suspended until <b>notify_begin</b> is called again.</p>  </dd> 
<dt><b>int notify_close(int pi, unsigned handle)</b></dt> 
 
 
<dd>Stop notifications on a previously opened handle and release the handle for reuse.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: 0-31 (as returned by <b>notify_open</b>)
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  </dd> 
<dt><b>int set_watchdog(int pi, unsigned user_gpio, unsigned timeout)</b></dt> 
 
 
<dd>Sets a watchdog for a GPIO.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
  timeout: 0-60000.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO or PI_BAD_WDOG_TIMEOUT.</p>  <p>The watchdog is nominally in milliseconds.</p>  <p>Only one watchdog may be registered per GPIO.</p>  <p>The watchdog may be cancelled by setting timeout to 0.</p>  <p>Once a watchdog has been started callbacks for the GPIO will be triggered every timeout interval after the last GPIO activity.</p>  <p>The callback will receive the special level PI_TIMEOUT.</p>  </dd> 
<dt><b>int set_glitch_filter(int pi, unsigned user_gpio, unsigned steady)</b></dt> 
 
 
<dd>Sets a glitch filter on a GPIO.  <p>Level changes on the GPIO are not reported unless the level has been stable for at least <b>steady</b> microseconds. The level is then reported. Level changes of less than <b>steady</b> microseconds are ignored.</p>    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31
   steady: 0-300000
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, or PI_BAD_FILTER.</p>  <p>This filter affects the GPIO samples returned to callbacks set up with <b>callback</b>, <b>callback_ex</b> and <b>wait_for_edge</b>.</p>  <p>It does not affect levels read by <b>gpio_read</b>, <b>read_bank_1</b>, or <b>read_bank_2</b>.</p>  <p>Each (stable) edge will be timestamped <b>steady</b> microseconds after it was first detected.</p>  </dd> 
<dt><b>int set_noise_filter(int pi, unsigned user_gpio, unsigned steady, unsigned active)</b></dt> 
 
 
<dd>Sets a noise filter on a GPIO.  <p>Level changes on the GPIO are ignored until a level which has been stable for <b>steady</b> microseconds is detected. Level changes on the GPIO are then reported for <b>active</b> microseconds after which the process repeats.</p>    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31
   steady: 0-300000
   active: 0-1000000
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, or PI_BAD_FILTER.</p>  <p>This filter affects the GPIO samples returned to callbacks set up with <b>callback</b>, <b>callback_ex</b> and <b>wait_for_edge</b>.</p>  <p>It does not affect levels read by <b>gpio_read</b>, <b>read_bank_1</b>, or <b>read_bank_2</b>.</p>  <p>Level changes before and after the active period may be reported. Your software must be designed to cope with such reports.</p>  </dd> 
<dt><b>uint32_t read_bank_1(int pi)</b></dt> 
 
 
<dd>Read the levels of the bank 1 GPIO (GPIO 0-31).    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  <p>The returned 32 bit integer has a bit set if the corresponding GPIO is logic 1. GPIO n has bit value (1&lt;&lt;n).</p>  </dd> 
<dt><b>uint32_t read_bank_2(int pi)</b></dt> 
 
 
<dd>Read the levels of the bank 2 GPIO (GPIO 32-53).    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  <p>The returned 32 bit integer has a bit set if the corresponding GPIO is logic 1. GPIO n has bit value (1&lt;&lt;(n-32)).</p>  </dd> 
<dt><b>int clear_bank_1(int pi, uint32_t bits)</b></dt> 
 
 
<dd>Clears GPIO 0-31 if the corresponding bit in bits is set.    <pre>  pi: &gt;=0 (as returned by <b>pigpio_start</b>).
bits: a bit mask with 1 set if the corresponding GPIO is
      to be cleared.
    </pre>  <p>Returns 0 if OK, otherwise PI_SOME_PERMITTED.</p>  <p>A status of PI_SOME_PERMITTED indicates that the user is not allowed to write to one or more of the GPIO.</p>  </dd> 
<dt><b>int clear_bank_2(int pi, uint32_t bits)</b></dt> 
 
 
<dd>Clears GPIO 32-53 if the corresponding bit (0-21) in bits is set.    <pre>  pi: &gt;=0 (as returned by <b>pigpio_start</b>).
bits: a bit mask with 1 set if the corresponding GPIO is
      to be cleared.
    </pre>  <p>Returns 0 if OK, otherwise PI_SOME_PERMITTED.</p>  <p>A status of PI_SOME_PERMITTED indicates that the user is not allowed to write to one or more of the GPIO.</p>  </dd> 
<dt><b>int set_bank_1(int pi, uint32_t bits)</b></dt> 
 
 
<dd>Sets GPIO 0-31 if the corresponding bit in bits is set.    <pre>  pi: &gt;=0 (as returned by <b>pigpio_start</b>).
bits: a bit mask with 1 set if the corresponding GPIO is
      to be set.
    </pre>  <p>Returns 0 if OK, otherwise PI_SOME_PERMITTED.</p>  <p>A status of PI_SOME_PERMITTED indicates that the user is not allowed to write to one or more of the GPIO.</p>  </dd> 
<dt><b>int set_bank_2(int pi, uint32_t bits)</b></dt> 
 
 
<dd>Sets GPIO 32-53 if the corresponding bit (0-21) in bits is set.    <pre>  pi: &gt;=0 (as returned by <b>pigpio_start</b>).
bits: a bit mask with 1 set if the corresponding GPIO is
      to be set.
    </pre>  <p>Returns 0 if OK, otherwise PI_SOME_PERMITTED.</p>  <p>A status of PI_SOME_PERMITTED indicates that the user is not allowed to write to one or more of the GPIO.</p>  </dd> 
<dt><b>int hardware_clock(int pi, unsigned gpio, unsigned clkfreq)</b></dt> 
 
 
<dd>Starts a hardware clock on a GPIO at the specified frequency. Frequencies above 30MHz are unlikely to work.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
     gpio: see description
frequency: 0 (off) or 4689-250M (13184-375M for the BCM2711)
    </pre>  <p>Returns 0 if OK, otherwise PI_NOT_PERMITTED, PI_BAD_GPIO, PI_NOT_HCLK_GPIO, PI_BAD_HCLK_FREQ,or PI_BAD_HCLK_PASS.</p>  <p>The same clock is available on multiple GPIO. The latest frequency setting will be used by all GPIO which share a clock.</p>  <p>The GPIO must be one of the following.</p>    <pre>4   clock 0  All models
5   clock 1  All models but A and B (reserved for system use)
6   clock 2  All models but A and B
20  clock 0  All models but A and B
21  clock 1  All models but A and Rev.2 B (reserved for system use)

32  clock 0  Compute module only
34  clock 0  Compute module only
42  clock 1  Compute module only (reserved for system use)
43  clock 2  Compute module only
44  clock 1  Compute module only (reserved for system use)
    </pre>  <p>Access to clock 1 is protected by a password as its use will likely crash the Pi. The password is given by or'ing 0x5A000000 with the GPIO number.</p>  </dd> 
<dt><b>int hardware_PWM(int pi, unsigned gpio, unsigned PWMfreq, uint32_t PWMduty)</b></dt> 
 
 
<dd>Starts hardware PWM on a GPIO at the specified frequency and dutycycle. Frequencies above 30MHz are unlikely to work.  <p>NOTE: Any waveform started by <b>wave_send_*</b> or <b>wave_chain</b> will be cancelled.</p>  <p>This function is only valid if the pigpio main clock is PCM. The main clock defaults to PCM but may be overridden when the pigpio daemon is started (option -t).</p>    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
   gpio: see descripton
PWMfreq: 0 (off) or 1-125M (1-187.5M for the BCM2711)
PWMduty: 0 (off) to 1000000 (1M)(fully on)
    </pre>  <p>Returns 0 if OK, otherwise PI_NOT_PERMITTED, PI_BAD_GPIO, PI_NOT_HPWM_GPIO, PI_BAD_HPWM_DUTY, PI_BAD_HPWM_FREQ, or PI_HPWM_ILLEGAL.</p>  <p>The same PWM channel is available on multiple GPIO. The latest frequency and dutycycle setting will be used by all GPIO which share a PWM channel.</p>  <p>The GPIO must be one of the following.</p>    <pre>12  PWM channel 0  All models but A and B
13  PWM channel 1  All models but A and B
18  PWM channel 0  All models
19  PWM channel 1  All models but A and B

40  PWM channel 0  Compute module only
41  PWM channel 1  Compute module only
45  PWM channel 1  Compute module only
52  PWM channel 0  Compute module only
53  PWM channel 1  Compute module only
    </pre>  <p>The actual number of steps beween off and fully on is the integral part of 250M/PWMfreq (375M/PWMfreq for the BCM2711).</p>  <p>The actual frequency set is 250M/steps (375M/steps for the BCM2711).</p>  <p>There will only be a million steps for a PWMfreq of 250 (375 for the BCM2711). Lower frequencies will have more steps and higher frequencies will have fewer steps. PWMduty is automatically scaled to take this into account.</p>  </dd> 
<dt><b>uint32_t get_current_tick(int pi)</b></dt> 
 
 
<dd>Gets the current system tick.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  <p>Tick is the number of microseconds since system boot.</p>  <p>As tick is an unsigned 32 bit quantity it wraps around after 2**32 microseconds, which is approximately 1 hour 12 minutes.</p>    </dd> 
<dt><b>uint32_t get_hardware_revision(int pi)</b></dt> 
 
 
<dd>Get the Pi's hardware revision number.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  <p>The hardware revision is the last few characters on the Revision line of /proc/cpuinfo.</p>  <p>If the hardware revision can not be found or is not a valid hexadecimal number the function returns 0.</p>  <p>The revision number can be used to determine the assignment of GPIO to pins (see <b>gpio</b>).</p>  <p>There are at least three types of board.</p>  <p>Type 1 boards have hardware revision numbers of 2 and 3.</p>  <p>Type 2 boards have hardware revision numbers of 4, 5, 6, and 15.</p>  <p>Type 3 boards have hardware revision numbers of 16 or greater.</p>  </dd> 
<dt><b>uint32_t get_pigpio_version(int pi)</b></dt> 
 
 
<dd>Returns the pigpio version.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  </dd> 
<dt><b>int wave_clear(int pi)</b></dt> 
 
 
<dd>This function clears all waveforms and any data added by calls to the <b>wave_add_*</b> functions.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  <p>Returns 0 if OK.</p>  </dd> 
<dt><b>int wave_add_new(int pi)</b></dt> 
 
 
<dd>This function starts a new empty waveform. You wouldn't normally need to call this function as it is automatically called after a waveform is created with the <b>wave_create</b> function.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  <p>Returns 0 if OK.</p>  </dd> 
<dt><b>int wave_add_generic(int pi, unsigned numPulses, gpioPulse_t *pulses)</b></dt> 
 
 
<dd>This function adds a number of pulses to the current waveform.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
numPulses: the number of pulses.
   pulses: an array of pulses.
    </pre>  <p>Returns the new total number of pulses in the current waveform if OK, otherwise PI_TOO_MANY_PULSES.</p>  <p>The pulses are interleaved in time order within the existing waveform (if any).</p>  <p>Merging allows the waveform to be built in parts, that is the settings for GPIO#1 can be added, and then GPIO#2 etc.</p>  <p>If the added waveform is intended to start after or within the existing waveform then the first pulse should consist solely of a delay.</p>  </dd> 
<dt><b>int wave_add_serial(int pi, unsigned user_gpio, unsigned baud, unsigned data_bits, unsigned stop_bits, unsigned offset, unsigned numBytes, char *str)</b></dt> 
 
 
<dd>This function adds a waveform representing serial data to the existing waveform (if any). The serial data starts offset microseconds from the start of the waveform.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
     baud: 50-1000000
data_bits: number of data bits (1-32)
stop_bits: number of stop half bits (2-8)
   offset: &gt;=0
 numBytes: &gt;=1
      str: an array of chars.
    </pre>  <p>Returns the new total number of pulses in the current waveform if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_WAVE_BAUD, PI_BAD_DATABITS, PI_BAD_STOP_BITS, PI_TOO_MANY_CHARS, PI_BAD_SER_OFFSET, or PI_TOO_MANY_PULSES.</p>  <p>NOTES:</p>  <p>The serial data is formatted as one start bit, <b>data_bits</b> data bits, and <b>stop_bits</b>/2 stop bits.</p>  <p>It is legal to add serial data streams with different baud rates to the same waveform.</p>  <p><b>numBytes</b> is the number of bytes of data in str.</p>  <p>The bytes required for each character depend upon <b>data_bits</b>.</p>  <p>For <b>data_bits</b> 1-8 there will be one byte per character. <br/> For <b>data_bits</b> 9-16 there will be two bytes per character. <br/> For <b>data_bits</b> 17-32 there will be four bytes per character.</p>  </dd> 
<dt><b>int wave_create(int pi)</b></dt> 
 
 
<dd>This function creates a waveform from the data provided by the prior calls to the <b>wave_add_*</b> functions. Upon success a wave id greater than or equal to 0 is returned, otherwise PI_EMPTY_WAVEFORM, PI_TOO_MANY_CBS, PI_TOO_MANY_OOL, or PI_NO_WAVEFORM_ID.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  <p>The data provided by the <b>wave_add_*</b> functions is consumed by this function.</p>  <p>As many waveforms may be created as there is space available. The wave id is passed to <b>wave_send_*</b> to specify the waveform to transmit.</p>  <p>Normal usage would be</p>  <p>Step 1. <b>wave_clear</b> to clear all waveforms and added data.</p>  <p>Step 2. <b>wave_add_*</b> calls to supply the waveform data.</p>  <p>Step 3. <b>wave_create</b> to create the waveform and get a unique id</p>  <p>Repeat steps 2 and 3 as needed.</p>  <p>Step 4. <b>wave_send_*</b> with the id of the waveform to transmit.</p>  <p>A waveform comprises one or more pulses. Each pulse consists of a <b>gpioPulse_t</b> structure.</p>    <pre>typedef struct
{
   uint32_t gpioOn;
   uint32_t gpioOff;
   uint32_t usDelay;
} gpioPulse_t;
    </pre>  <p>The fields specify</p>  <p>1) the GPIO to be switched on at the start of the pulse. <br/> 2) the GPIO to be switched off at the start of the pulse. <br/> 3) the delay in microseconds before the next pulse.</p>  <p>Any or all the fields can be zero. It doesn't make any sense to set all the fields to zero (the pulse will be ignored).</p>  <p>When a waveform is started each pulse is executed in order with the specified delay between the pulse and the next.</p>  <p>Returns the new waveform id if OK, otherwise PI_EMPTY_WAVEFORM, PI_NO_WAVEFORM_ID, PI_TOO_MANY_CBS, or PI_TOO_MANY_OOL.</p>  </dd> 
<dt><b>int wave_create_and_pad(int pi, int percent)</b></dt> 
 
 
<dd>This function creates a waveform like <b>wave_create</b> but pads the consumed resources. Where percent gives the percentage of the resources to use (in terms of the theoretical maximum, not the current amount free). This allows the reuse <br/> of deleted waves while a transmission is active.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
percent: 0-100, size of waveform as percentage of maximum available.
    </pre>  <p>The data provided by the <b>wave_add_*</b> functions are consumed by this function.</p>  <p>As many waveforms may be created as there is space available. The wave id is passed to <b>wave_send_*</b> to specify the waveform to transmit.</p>  <p>A usage would be the creation of two waves where one is filled while the other is being transmitted. Each wave is assigned 50% of the resources. This buffer structure allows the transmission of infinite wave sequences.</p>  <p>Normal usage:</p>  <p>Step 1. <b>wave_clear</b> to clear all waveforms and added data.</p>  <p>Step 2. <b>wave_add_*</b> calls to supply the waveform data.</p>  <p>Step 3. <b>wave_create_and_pad</b> to create a waveform of uniform size.</p>  <p>Step 4. <b>wave_send_*</b> with the id of the waveform to transmit.</p>  <p>Repeat steps 2-4 as needed.</p>  <p>Step 5. Any wave id can now be deleted and another wave of the same size <br/> can be created in its place.</p>  <p>Returns the new waveform id if OK, otherwise PI_EMPTY_WAVEFORM, PI_NO_WAVEFORM_ID, PI_TOO_MANY_CBS, or PI_TOO_MANY_OOL.</p>  </dd> 
<dt><b>int wave_delete(int pi, unsigned wave_id)</b></dt> 
 
 
<dd>This function deletes the waveform with id wave_id.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
wave_id: &gt;=0, as returned by <b>wave_create</b>.
    </pre>  <p>Wave ids are allocated in order, 0, 1, 2, etc.</p>  <p>The wave is flagged for deletion. The resources used by the wave will only be reused when either of the following apply.</p>  <p>- all waves with higher numbered wave ids have been deleted or have been flagged for deletion.</p>  <p>- a new wave is created which uses exactly the same resources as the current wave (see the C source for gpioWaveCreate for details).</p>  <p>Returns 0 if OK, otherwise PI_BAD_WAVE_ID.</p>  </dd> 
<dt><b>int wave_send_once(int pi, unsigned wave_id)</b></dt> 
 
 
<dd>This function transmits the waveform with id wave_id. The waveform is sent once.  <p>NOTE: Any hardware PWM started by <b>hardware_PWM</b> will be cancelled.</p>    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
wave_id: &gt;=0, as returned by <b>wave_create</b>.
    </pre>  <p>Returns the number of DMA control blocks in the waveform if OK, otherwise PI_BAD_WAVE_ID, or PI_BAD_WAVE_MODE.</p>  </dd> 
<dt><b>int wave_send_repeat(int pi, unsigned wave_id)</b></dt> 
 
 
<dd>This function transmits the waveform with id wave_id. The waveform cycles until cancelled (either by the sending of a new waveform or by <b>wave_tx_stop</b>).  <p>NOTE: Any hardware PWM started by <b>hardware_PWM</b> will be cancelled.</p>    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
wave_id: &gt;=0, as returned by <b>wave_create</b>.
    </pre>  <p>Returns the number of DMA control blocks in the waveform if OK, otherwise PI_BAD_WAVE_ID, or PI_BAD_WAVE_MODE.</p>  </dd> 
<dt><b>int wave_send_using_mode(int pi, unsigned wave_id, unsigned mode)</b></dt> 
 
 
<dd>Transmits the waveform with id wave_id using mode mode.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
wave_id: &gt;=0, as returned by <b>wave_create</b>.
   mode: PI_WAVE_MODE_ONE_SHOT, PI_WAVE_MODE_REPEAT,
         PI_WAVE_MODE_ONE_SHOT_SYNC, or PI_WAVE_MODE_REPEAT_SYNC.
    </pre>  <p>PI_WAVE_MODE_ONE_SHOT: same as <b>wave_send_once</b>.</p>  <p>PI_WAVE_MODE_REPEAT same as <b>wave_send_repeat</b>.</p>  <p>PI_WAVE_MODE_ONE_SHOT_SYNC same as <b>wave_send_once</b> but tries to sync with the previous waveform.</p>  <p>PI_WAVE_MODE_REPEAT_SYNC same as <b>wave_send_repeat</b> but tries to sync with the previous waveform.</p>  <p>WARNING: bad things may happen if you delete the previous waveform before it has been synced to the new waveform.</p>  <p>NOTE: Any hardware PWM started by <b>hardware_PWM</b> will be cancelled.</p>  <p>Returns the number of DMA control blocks in the waveform if OK, otherwise PI_BAD_WAVE_ID, or PI_BAD_WAVE_MODE.</p>  </dd> 
<dt><b>int wave_chain(int pi, char *buf, unsigned bufSize)</b></dt> 
 
 
<dd>This function transmits a chain of waveforms.  <p>NOTE: Any hardware PWM started by <b>hardware_PWM</b> will be cancelled.</p>  <p>The waves to be transmitted are specified by the contents of buf which contains an ordered list of <b>wave_id</b>s and optional command codes and related data.</p>    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    buf: pointer to the wave_ids and optional command codes
bufSize: the number of bytes in buf
    </pre>  <p>Returns 0 if OK, otherwise PI_CHAIN_NESTING, PI_CHAIN_LOOP_CNT, PI_BAD_CHAIN_LOOP, PI_BAD_CHAIN_CMD, PI_CHAIN_COUNTER, PI_BAD_CHAIN_DELAY, PI_CHAIN_TOO_BIG, or PI_BAD_WAVE_ID.</p>  <p>Each wave is transmitted in the order specified. A wave may occur multiple times per chain.</p>  <p>A blocks of waves may be transmitted multiple times by using the loop commands. The block is bracketed by loop start and end commands. Loops may be nested.</p>  <p>Delays between waves may be added with the delay command.</p>  <p>The following command codes are supported:</p>  <p>Name Cmd &amp; Data Meaning <br/> Loop Start 255 0 Identify start of a wave block <br/> Loop Repeat 255 1 x y loop x + y*256 times <br/> Delay 255 2 x y delay x + y*256 microseconds <br/> Loop Forever 255 3 loop forever</p>  <p>If present Loop Forever must be the last entry in the chain.</p>  <p>The code is currently dimensioned to support a chain with roughly 600 entries and 20 loop counters.</p>  <p><b>Example</b></p>  <pre>#include &lt;stdio.h&gt;
#include &lt;pigpiod_if2.h&gt;

#define WAVES 5
#define GPIO 4

int main(int argc, char *argv[])
{
   int i, pi, wid[WAVES];

   pi = pigpio_start(0, 0);
   if (pi&lt;0) return -1;

   set_mode(pi, GPIO, PI_OUTPUT);

   for (i=0; i&lt;WAVES; i++)
   {
      wave_add_generic(pi, 2, (gpioPulse_t[])
         {{1&lt;&lt;GPIO, 0,        20},
          {0, 1&lt;&lt;GPIO, (i+1)*200}});

      wid[i] = wave_create(pi);
   }

   wave_chain(pi, (char []) {
      wid[4], wid[3], wid[2],       // transmit waves 4+3+2
      255, 0,                       // loop start
         wid[0], wid[0], wid[0],    // transmit waves 0+0+0
         255, 0,                    // loop start
            wid[0], wid[1],         // transmit waves 0+1
            255, 2, 0x88, 0x13,     // delay 5000us
         255, 1, 30, 0,             // loop end (repeat 30 times)
         255, 0,                    // loop start
            wid[2], wid[3], wid[0], // transmit waves 2+3+0
            wid[3], wid[1], wid[2], // transmit waves 3+1+2
         255, 1, 10, 0,             // loop end (repeat 10 times)
      255, 1, 5, 0,                 // loop end (repeat 5 times)
      wid[4], wid[4], wid[4],       // transmit waves 4+4+4
      255, 2, 0x20, 0x4E,           // delay 20000us
      wid[0], wid[0], wid[0],       // transmit waves 0+0+0

      }, 46);

   while (wave_tx_busy(pi)) time_sleep(0.1);

   for (i=0; i&lt;WAVES; i++) wave_delete(pi, wid[i]);

   pigpio_stop(pi);
}
    </pre>  </dd> 
<dt><b>int wave_tx_at(int pi)</b></dt> 
 
 
<dd>This function returns the id of the waveform currently being transmitted by <b>wave_send*</b>. Chained waves are not supported.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  <p>Returns the waveform id or one of the following special values:</p>  <p>PI_WAVE_NOT_FOUND (9998) - transmitted wave not found. <br/> PI_NO_TX_WAVE (9999) - no wave being transmitted.</p>  </dd> 
<dt><b>int wave_tx_busy(int pi)</b></dt> 
 
 
<dd>This function checks to see if a waveform is currently being transmitted.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  <p>Returns 1 if a waveform is currently being transmitted, otherwise 0.</p>  </dd> 
<dt><b>int wave_tx_stop(int pi)</b></dt> 
 
 
<dd>This function stops the transmission of the current waveform.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  <p>Returns 0 if OK.</p>  <p>This function is intended to stop a waveform started with the repeat mode.</p>  </dd> 
<dt><b>int wave_get_micros(int pi)</b></dt> 
 
 
<dd>This function returns the length in microseconds of the current waveform.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  </dd> 
<dt><b>int wave_get_high_micros(int pi)</b></dt> 
 
 
<dd>This function returns the length in microseconds of the longest waveform created since the pigpio daemon was started.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  </dd> 
<dt><b>int wave_get_max_micros(int pi)</b></dt> 
 
 
<dd>This function returns the maximum possible size of a waveform in <br/> microseconds.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  </dd> 
<dt><b>int wave_get_pulses(int pi)</b></dt> 
 
 
<dd>This function returns the length in pulses of the current waveform.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  </dd> 
<dt><b>int wave_get_high_pulses(int pi)</b></dt> 
 
 
<dd>This function returns the length in pulses of the longest waveform created since the pigpio daemon was started.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  </dd> 
<dt><b>int wave_get_max_pulses(int pi)</b></dt> 
 
 
<dd>This function returns the maximum possible size of a waveform in pulses.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  </dd> 
<dt><b>int wave_get_cbs(int pi)</b></dt> 
 
 
<dd>This function returns the length in DMA control blocks of the current waveform.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  </dd> 
<dt><b>int wave_get_high_cbs(int pi)</b></dt> 
 
 
<dd>This function returns the length in DMA control blocks of the longest waveform created since the pigpio daemon was started.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  </dd> 
<dt><b>int wave_get_max_cbs(int pi)</b></dt> 
 
 
<dd>This function returns the maximum possible size of a waveform in DMA control blocks.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    </pre>  </dd> 
<dt><b>int gpio_trigger(int pi, unsigned user_gpio, unsigned pulseLen, unsigned level)</b></dt> 
 
 
<dd>This function sends a trigger pulse to a GPIO. The GPIO is set to level for pulseLen microseconds and then reset to not level.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
 pulseLen: 1-100.
    level: 0,1.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_LEVEL, PI_BAD_PULSELEN, or PI_NOT_PERMITTED.</p>  </dd> 
<dt><b>int store_script(int pi, char *script)</b></dt> 
 
 
<dd>This function stores a script for later execution.  <p>See <b>http://abyz.me.uk/rpi/pigpio/pigs.html#Scripts</b> for details.</p>    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
script: the text of the script.
    </pre>  <p>The function returns a script id if the script is valid, otherwise PI_BAD_SCRIPT.</p>  </dd> 
<dt><b>int run_script(int pi, unsigned script_id, unsigned numPar, uint32_t *param)</b></dt> 
 
 
<dd>This function runs a stored script.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
script_id: &gt;=0, as returned by <b>store_script</b>.
   numPar: 0-10, the number of parameters.
    param: an array of parameters.
    </pre>  <p>The function returns 0 if OK, otherwise PI_BAD_SCRIPT_ID, or PI_TOO_MANY_PARAM</p>  <p>param is an array of up to 10 parameters which may be referenced in the script as p0 to p9.</p>  </dd> 
<dt><b>int update_script(int pi, unsigned script_id, unsigned numPar, uint32_t *param)</b></dt> 
 
 
<dd>This function sets the parameters of a script. The script may or may not be running. The first numPar parameters of the script are overwritten with the new values.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
script_id: &gt;=0, as returned by <b>store_script</b>.
   numPar: 0-10, the number of parameters.
    param: an array of parameters.
    </pre>  <p>The function returns 0 if OK, otherwise PI_BAD_SCRIPT_ID, or PI_TOO_MANY_PARAM.</p>  <p>param is an array of up to 10 parameters which may be referenced in the script as p0 to p9.</p>  </dd> 
<dt><b>int script_status(int pi, unsigned script_id, uint32_t *param)</b></dt> 
 
 
<dd>This function returns the run status of a stored script as well as the current values of parameters 0 to 9.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
script_id: &gt;=0, as returned by <b>store_script</b>.
    param: an array to hold the returned 10 parameters.
    </pre>  <p>The function returns greater than or equal to 0 if OK, otherwise PI_BAD_SCRIPT_ID.</p>  <p>The run status may be</p>    <pre>PI_SCRIPT_INITING
PI_SCRIPT_HALTED
PI_SCRIPT_RUNNING
PI_SCRIPT_WAITING
PI_SCRIPT_FAILED
    </pre>  <p>The current value of script parameters 0 to 9 are returned in param.</p>  </dd> 
<dt><b>int stop_script(int pi, unsigned script_id)</b></dt> 
 
 
<dd>This function stops a running script.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
script_id: &gt;=0, as returned by <b>store_script</b>.
    </pre>  <p>The function returns 0 if OK, otherwise PI_BAD_SCRIPT_ID.</p>  </dd> 
<dt><b>int delete_script(int pi, unsigned script_id)</b></dt> 
 
 
<dd>This function deletes a stored script.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
script_id: &gt;=0, as returned by <b>store_script</b>.
    </pre>  <p>The function returns 0 if OK, otherwise PI_BAD_SCRIPT_ID.</p>  </dd> 
<dt><b>int bb_serial_read_open(int pi, unsigned user_gpio, unsigned baud, unsigned data_bits)</b></dt> 
 
 
<dd>This function opens a GPIO for bit bang reading of serial data.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
     baud: 50-250000
data_bits: 1-32
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_WAVE_BAUD, or PI_GPIO_IN_USE.</p>  <p>The serial data is returned in a cyclic buffer and is read using bb_serial_read.</p>  <p>It is the caller's responsibility to read data from the cyclic buffer in a timely fashion.</p>  </dd> 
<dt><b>int bb_serial_read(int pi, unsigned user_gpio, void *buf, size_t bufSize)</b></dt> 
 
 
<dd>This function copies up to bufSize bytes of data read from the bit bang serial cyclic buffer to the buffer starting at buf.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31, previously opened with <b>bb_serial_read_open</b>.
      buf: an array to receive the read bytes.
  bufSize: &gt;=0
    </pre>  <p>Returns the number of bytes copied if OK, otherwise PI_BAD_USER_GPIO or PI_NOT_SERIAL_GPIO.</p>  <p>The bytes returned for each character depend upon the number of data bits <b>data_bits</b> specified in the <b>bb_serial_read_open</b> command.</p>  <p>For <b>data_bits</b> 1-8 there will be one byte per character. <br/> For <b>data_bits</b> 9-16 there will be two bytes per character. <br/> For <b>data_bits</b> 17-32 there will be four bytes per character.</p>  </dd> 
<dt><b>int bb_serial_read_close(int pi, unsigned user_gpio)</b></dt> 
 
 
<dd>This function closes a GPIO for bit bang reading of serial data.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31, previously opened with <b>bb_serial_read_open</b>.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, or PI_NOT_SERIAL_GPIO.</p>  </dd> 
<dt><b>int bb_serial_invert(int pi, unsigned user_gpio, unsigned invert)</b></dt> 
 
 
<dd>This function inverts serial logic for big bang serial reads.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31, previously opened with <b>bb_serial_read_open</b>.
   invert: 0-1, 1 invert, 0 normal.
    </pre>  <p>Returns 0 if OK, otherwise PI_NOT_SERIAL_GPIO or PI_BAD_SER_INVERT.</p>  </dd> 
<dt><b>int i2c_open(int pi, unsigned i2c_bus, unsigned i2c_addr, unsigned i2c_flags)</b></dt> 
 
 
<dd>This returns a handle for the device at address i2c_addr on bus i2c_bus.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
  i2c_bus: &gt;=0.
 i2c_addr: 0-0x7F.
i2c_flags: 0.
    </pre>  <p>No flags are currently defined. This parameter should be set to zero.</p>  <p>Physically buses 0 and 1 are available on the Pi. Higher numbered buses will be available if a kernel supported bus multiplexor is being used.</p>  <p>The GPIO used are given in the following table.</p>  <p> <br/> SDA SCL <br/> I2C 0 0 1 <br/> I2C 1 2 3</p>  <p>Returns a handle (&gt;=0) if OK, otherwise PI_BAD_I2C_BUS, PI_BAD_I2C_ADDR, PI_BAD_FLAGS, PI_NO_HANDLE, or PI_I2C_OPEN_FAILED.</p>  <p>For the SMBus commands the low level transactions are shown at the end of the function description. The following abbreviations are used.</p>    <pre>S       (1 bit) : Start bit
P       (1 bit) : Stop bit
Rd/Wr   (1 bit) : Read/Write bit. Rd equals 1, Wr equals 0.
A, NA   (1 bit) : Accept and not accept bit.
Addr    (7 bits): I2C 7 bit address.
i2c_reg (8 bits): A byte which often selects a register.
Data    (8 bits): A data byte.
Count   (8 bits): A byte defining the length of a block operation.

[..]: Data sent by the device.
    </pre>  </dd> 
<dt><b>int i2c_close(int pi, unsigned handle)</b></dt> 
 
 
<dd>This closes the I2C device associated with the handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  </dd> 
<dt><b>int i2c_write_quick(int pi, unsigned handle, unsigned bit)</b></dt> 
 
 
<dd>This sends a single bit (in the Rd/Wr bit) to the device associated with handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
   bit: 0-1, the value to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>  <p>Quick command. SMBus 2.0 5.5.1</p>  <pre>S Addr bit [A] P
    </pre>  </dd> 
<dt><b>int i2c_write_byte(int pi, unsigned handle, unsigned bVal)</b></dt> 
 
 
<dd>This sends a single byte to the device associated with handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
  bVal: 0-0xFF, the value to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>  <p>Send byte. SMBus 2.0 5.5.2</p>  <pre>S Addr Wr [A] bVal [A] P
    </pre>  </dd> 
<dt><b>int i2c_read_byte(int pi, unsigned handle)</b></dt> 
 
 
<dd>This reads a single byte from the device associated with handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
    </pre>  <p>Returns the byte read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, or PI_I2C_READ_FAILED.</p>  <p>Receive byte. SMBus 2.0 5.5.3</p>  <pre>S Addr Rd [A] [Data] NA P
    </pre>  </dd> 
<dt><b>int i2c_write_byte_data(int pi, unsigned handle, unsigned i2c_reg, unsigned bVal)</b></dt> 
 
 
<dd>This writes a single byte to the specified register of the device associated with handle.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to write.
   bVal: 0-0xFF, the value to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>  <p>Write byte. SMBus 2.0 5.5.4</p>  <pre>S Addr Wr [A] i2c_reg [A] bVal [A] P
    </pre>  </dd> 
<dt><b>int i2c_write_word_data(int pi, unsigned handle, unsigned i2c_reg, unsigned wVal)</b></dt> 
 
 
<dd>This writes a single 16 bit word to the specified register of the device associated with handle.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to write.
   wVal: 0-0xFFFF, the value to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>  <p>Write word. SMBus 2.0 5.5.4</p>  <pre>S Addr Wr [A] i2c_reg [A] wval_Low [A] wVal_High [A] P
    </pre>  </dd> 
<dt><b>int i2c_read_byte_data(int pi, unsigned handle, unsigned i2c_reg)</b></dt> 
 
 
<dd>This reads a single byte from the specified register of the device associated with handle.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to read.
    </pre>  <p>Returns the byte read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>  <p>Read byte. SMBus 2.0 5.5.5</p>  <pre>S Addr Wr [A] i2c_reg [A] S Addr Rd [A] [Data] NA P
    </pre>  </dd> 
<dt><b>int i2c_read_word_data(int pi, unsigned handle, unsigned i2c_reg)</b></dt> 
 
 
<dd>This reads a single 16 bit word from the specified register of the device associated with handle.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to read.
    </pre>  <p>Returns the word read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>  <p>Read word. SMBus 2.0 5.5.5</p>  <pre>S Addr Wr [A] i2c_reg [A]
   S Addr Rd [A] [DataLow] A [DataHigh] NA P
    </pre>  </dd> 
<dt><b>int i2c_process_call(int pi, unsigned handle, unsigned i2c_reg, unsigned wVal)</b></dt> 
 
 
<dd>This writes 16 bits of data to the specified register of the device associated with handle and and reads 16 bits of data in return.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to write/read.
   wVal: 0-0xFFFF, the value to write.
    </pre>  <p>Returns the word read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>  <p>Process call. SMBus 2.0 5.5.6</p>  <pre>S Addr Wr [A] i2c_reg [A] wVal_Low [A] wVal_High [A]
   S Addr Rd [A] [DataLow] A [DataHigh] NA P
    </pre>  </dd> 
<dt><b>int i2c_write_block_data(int pi, unsigned handle, unsigned i2c_reg, char *buf, unsigned count)</b></dt> 
 
 
<dd>This writes up to 32 bytes to the specified register of the device associated with handle.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to write.
    buf: an array with the data to send.
  count: 1-32, the number of bytes to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>  <p>Block write. SMBus 2.0 5.5.7</p>  <pre>S Addr Wr [A] i2c_reg [A] count [A] buf0 [A] buf1 [A] ...
   [A] bufn [A] P
    </pre>  </dd> 
<dt><b>int i2c_read_block_data(int pi, unsigned handle, unsigned i2c_reg, char *buf)</b></dt> 
 
 
<dd>This reads a block of up to 32 bytes from the specified register of the device associated with handle.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to read.
    buf: an array to receive the read data.
    </pre>  <p>The amount of returned data is set by the device.</p>  <p>Returns the number of bytes read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>  <p>Block read. SMBus 2.0 5.5.7</p>  <pre>S Addr Wr [A] i2c_reg [A]
   S Addr Rd [A] [Count] A [buf0] A [buf1] A ... A [bufn] NA P
    </pre>  </dd> 
<dt><b>int i2c_block_process_call(int pi, unsigned handle, unsigned i2c_reg, char *buf, unsigned count)</b></dt> 
 
 
<dd>This writes data bytes to the specified register of the device associated with handle and reads a device specified number of bytes of data in return.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to write/read.
    buf: an array with the data to send and to receive the read data.
  count: 1-32, the number of bytes to write.
    </pre>    <p>Returns the number of bytes read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>  <p>The smbus 2.0 documentation states that a minimum of 1 byte may be sent and a minimum of 1 byte may be received. The total number of bytes sent/received must be 32 or less.</p>  <p>Block write-block read. SMBus 2.0 5.5.8</p>  <pre>S Addr Wr [A] i2c_reg [A] count [A] buf0 [A] ...
   S Addr Rd [A] [Count] A [Data] ... A P
    </pre>  </dd> 
<dt><b>int i2c_read_i2c_block_data(int pi, unsigned handle, unsigned i2c_reg, char *buf, unsigned count)</b></dt> 
 
 
<dd>This reads count bytes from the specified register of the device associated with handle . The count may be 1-32.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to read.
    buf: an array to receive the read data.
  count: 1-32, the number of bytes to read.
    </pre>  <p>Returns the number of bytes read (&gt;0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>    <pre>S Addr Wr [A] i2c_reg [A]
   S Addr Rd [A] [buf0] A [buf1] A ... A [bufn] NA P
    </pre>  </dd> 
<dt><b>int i2c_write_i2c_block_data(int pi, unsigned handle, unsigned i2c_reg, char *buf, unsigned count)</b></dt> 
 
 
<dd>This writes 1 to 32 bytes to the specified register of the device associated with handle.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to write.
    buf: the data to write.
  count: 1-32, the number of bytes to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>    <pre>S Addr Wr [A] i2c_reg [A] buf0 [A] buf1 [A] ... [A] bufn [A] P
    </pre>  </dd> 
<dt><b>int i2c_read_device(int pi, unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This reads count bytes from the raw device into buf.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
   buf: an array to receive the read data bytes.
 count: &gt;0, the number of bytes to read.
    </pre>  <p>Returns count (&gt;0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>    <pre>S Addr Rd [A] [buf0] A [buf1] A ... A [bufn] NA P
    </pre>  </dd> 
<dt><b>int i2c_write_device(int pi, unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This writes count bytes from buf to the raw device.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
   buf: an array containing the data bytes to write.
 count: &gt;0, the number of bytes to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>    <pre>S Addr Wr [A] buf0 [A] buf1 [A] ... [A] bufn [A] P
    </pre>  </dd> 
<dt><b>int i2c_zip(int pi, unsigned handle, char *inBuf, unsigned inLen, char *outBuf, unsigned outLen)</b></dt> 
 
 
<dd>This function executes a sequence of I2C operations. The operations to be performed are specified by the contents of inBuf which contains the concatenated command codes and associated data.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>i2cOpen</b>
 inBuf: pointer to the concatenated I2C commands, see below
 inLen: size of command buffer
outBuf: pointer to buffer to hold returned data
outLen: size of output buffer
    </pre>  <p>Returns &gt;= 0 if OK (the number of bytes read), otherwise PI_BAD_HANDLE, PI_BAD_POINTER, PI_BAD_I2C_CMD, PI_BAD_I2C_RLEN. PI_BAD_I2C_WLEN, or PI_BAD_I2C_SEG.</p>  <p>The following command codes are supported:</p>  <p>Name Cmd &amp; Data Meaning <br/> End 0 No more commands <br/> Escape 1 Next P is two bytes <br/> On 2 Switch combined flag on <br/> Off 3 Switch combined flag off <br/> Address 4 P Set I2C address to P <br/> Flags 5 lsb msb Set I2C flags to lsb + (msb &lt;&lt; 8) <br/> Read 6 P Read P bytes of data <br/> Write 7 P ... Write P bytes of data</p>  <p>The address, read, and write commands take a parameter P. Normally P is one byte (0-255). If the command is preceded by the Escape command then P is two bytes (0-65535, least significant byte first).</p>  <p>The address defaults to that associated with the handle. The flags default to 0. The address and flags maintain their previous value until updated.</p>  <p>The returned I2C data is stored in consecutive locations of outBuf.</p>  <p><b>Example</b></p>  <pre>Set address 0x53, write 0x32, read 6 bytes
Set address 0x1E, write 0x03, read 6 bytes
Set address 0x68, write 0x1B, read 8 bytes
End

0x04 0x53   0x07 0x01 0x32   0x06 0x06
0x04 0x1E   0x07 0x01 0x03   0x06 0x06
0x04 0x68   0x07 0x01 0x1B   0x06 0x08
0x00
    </pre>    </dd> 
<dt><b>int bb_i2c_open(int pi, unsigned SDA, unsigned SCL, unsigned baud)</b></dt> 
 
 
<dd>This function selects a pair of GPIO for bit banging I2C at a specified baud rate.  <p>Bit banging I2C allows for certain operations which are not possible with the standard I2C driver.</p>  <p>o baud rates as low as 50 <br/> o repeated starts <br/> o clock stretching <br/> o I2C on any pair of spare GPIO</p>    <pre>  pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 SDA: 0-31
 SCL: 0-31
baud: 50-500000
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_I2C_BAUD, or PI_GPIO_IN_USE.</p>  <p>NOTE:</p>  <p>The GPIO used for SDA and SCL must have pull-ups to 3V3 connected. As a guide the hardware pull-ups on pins 3 and 5 are 1k8 in value.</p>  </dd> 
<dt><b>int bb_i2c_close(int pi, unsigned SDA)</b></dt> 
 
 
<dd>This function stops bit banging I2C on a pair of GPIO previously opened with <b>bb_i2c_open</b>.    <pre> pi: &gt;=0 (as returned by <b>pigpio_start</b>).
SDA: 0-31, the SDA GPIO used in a prior call to <b>bb_i2c_open</b>
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, or PI_NOT_I2C_GPIO.</p>  </dd> 
<dt><b>int bb_i2c_zip(int pi, unsigned SDA, char *inBuf, unsigned inLen, char *outBuf, unsigned outLen)</b></dt> 
 
 
<dd>This function executes a sequence of bit banged I2C operations. The operations to be performed are specified by the contents of inBuf which contains the concatenated command codes and associated data.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
   SDA: 0-31 (as used in a prior call to <b>bb_i2c_open</b>)
 inBuf: pointer to the concatenated I2C commands, see below
 inLen: size of command buffer
outBuf: pointer to buffer to hold returned data
outLen: size of output buffer
    </pre>  <p>Returns &gt;= 0 if OK (the number of bytes read), otherwise PI_BAD_USER_GPIO, PI_NOT_I2C_GPIO, PI_BAD_POINTER, PI_BAD_I2C_CMD, PI_BAD_I2C_RLEN, PI_BAD_I2C_WLEN, PI_I2C_READ_FAILED, or PI_I2C_WRITE_FAILED.</p>  <p>The following command codes are supported:</p>  <p>Name Cmd &amp; Data Meaning <br/> End 0 No more commands <br/> Escape 1 Next P is two bytes <br/> Start 2 Start condition <br/> Stop 3 Stop condition <br/> Address 4 P Set I2C address to P <br/> Flags 5 lsb msb Set I2C flags to lsb + (msb &lt;&lt; 8) <br/> Read 6 P Read P bytes of data <br/> Write 7 P ... Write P bytes of data</p>  <p>The address, read, and write commands take a parameter P. Normally P is one byte (0-255). If the command is preceded by the Escape command then P is two bytes (0-65535, least significant byte first).</p>  <p>The address and flags default to 0. The address and flags maintain their previous value until updated.</p>  <p>No flags are currently defined.</p>  <p>The returned I2C data is stored in consecutive locations of outBuf.</p>  <p><b>Example</b></p>  <pre>Set address 0x53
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
    </pre>  </dd> 
<dt><b>int bb_spi_open(int pi, unsigned CS, unsigned MISO, unsigned MOSI, unsigned SCLK, unsigned baud, unsigned spi_flags)</b></dt> 
 
 
<dd>This function selects a set of GPIO for bit banging SPI at a specified baud rate.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
       CS: 0-31
     MISO: 0-31
     MOSI: 0-31
     SCLK: 0-31
     baud: 50-250000
spi_flags: see below
    </pre>  <p>spi_flags consists of the least significant 22 bits.</p>    <pre>21 20 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0
 0  0  0  0  0  0  R  T  0  0  0  0  0  0  0  0  0  0  0  p  m  m
    </pre>  <p>mm defines the SPI mode, defaults to 0</p>    <pre>Mode CPOL CPHA
 0    0    0
 1    0    1
 2    1    0
 3    1    1
    </pre>  <p>p is 0 if CS is active low (default) and 1 for active high.</p>  <p>T is 1 if the least significant bit is transmitted on MOSI first, the default (0) shifts the most significant bit out first.</p>  <p>R is 1 if the least significant bit is received on MISO first, the default (0) receives the most significant bit first.</p>  <p>The other bits in flags should be set to zero.</p>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_SPI_BAUD, or PI_GPIO_IN_USE.</p>  <p>If more than one device is connected to the SPI bus (defined by SCLK, MOSI, and MISO) each must have its own CS.</p>  <p><b>Example</b></p>  <pre>bb_spi_open(pi,10, MISO, MOSI, SCLK, 10000, 0); // device 1
bb_spi_open(pi,11, MISO, MOSI, SCLK, 20000, 3); // device 2
    </pre>  </dd> 
<dt><b>int bb_spi_close(int pi, unsigned CS)</b></dt> 
 
 
<dd>This function stops bit banging SPI on a set of GPIO opened with <b>bbSPIOpen</b>.    <pre>pi: &gt;=0 (as returned by <b>pigpio_start</b>).
CS: 0-31, the CS GPIO used in a prior call to <b>bb_spi_open</b>
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, or PI_NOT_SPI_GPIO.</p>  </dd> 
<dt><b>int bb_spi_xfer(int pi, unsigned CS, char *txBuf, char *rxBuf, unsigned count)</b></dt> 
 
 
<dd>This function executes a bit banged SPI transfer.    <pre>   pi: &gt;=0 (as returned by <b>pigpio_start</b>).
   CS: 0-31 (as used in a prior call to <b>bb_spi_open</b>)
txBuf: pointer to buffer to hold data to be sent
rxBuf: pointer to buffer to hold returned data
count: size of data transfer
    </pre>  <p>Returns &gt;= 0 if OK (the number of bytes read), otherwise PI_BAD_USER_GPIO, PI_NOT_SPI_GPIO or PI_BAD_POINTER.</p>  <p><b>Example</b></p>  <pre>// gcc -Wall -pthread -o bb_spi_x_test bb_spi_x_test.c -lpigpiod_if2
// ./bb_spi_x_test

#include &lt;stdio.h&gt;

#include &quot;pigpiod_if2.h&quot;

#define CE0 5
#define CE1 6
#define MISO 13
#define MOSI 19
#define SCLK 12

int main(int argc, char *argv[])
{
   int i, pi, count, set_val, read_val;
   unsigned char inBuf[3];
   char cmd1[] = {0, 0};
   char cmd2[] = {12, 0};
   char cmd3[] = {1, 128, 0};

   if ((pi = pigpio_start(0, 0)) &lt; 0)
   {
      fprintf(stderr, &quot;pigpio initialisation failed (%d).0, pi);
      return 1;
   }

   bb_spi_open(pi, CE0, MISO, MOSI, SCLK, 10000, 0); // MCP4251 DAC
   bb_spi_open(pi, CE1, MISO, MOSI, SCLK, 20000, 3); // MCP3008 ADC

   for (i=0; i&lt;256; i++)
   {
      cmd1[1] = i;

      count = bb_spi_xfer(pi, CE0, cmd1, (char *)inBuf, 2); // &gt; DAC

      if (count == 2)
      {
         count = bb_spi_xfer(pi, CE0, cmd2, (char *)inBuf, 2); // &lt; DAC

         if (count == 2)
         {
            set_val = inBuf[1];

            count = bb_spi_xfer(pi, CE1, cmd3, (char *)inBuf, 3); // &lt; ADC

            if (count == 3)
            {
               read_val = ((inBuf[1]&amp;3)&lt;&lt;8) | inBuf[2];
               printf(&quot;%d %d0, set_val, read_val);
            }
         }
      }
   }

   bb_spi_close(pi, CE0);
   bb_spi_close(pi, CE1);

   pigpio_stop(pi);
}
    </pre>  </dd> 
<dt><b>int spi_open(int pi, unsigned spi_channel, unsigned baud, unsigned spi_flags)</b></dt> 
 
 
<dd>This function returns a handle for the SPI device on the channel. Data will be transferred at baud bits per second. The flags may be used to modify the default behaviour of 4-wire operation, mode 0, active low chip select.  <p>The Pi has two SPI peripherals: main and auxiliary.</p>  <p>The main SPI has two chip selects (channels), the auxiliary has three.</p>  <p>The auxiliary SPI is available on all models but the A and B.</p>  <p>The GPIO used are given in the following table.</p>  <p> <br/> MISO MOSI SCLK CE0 CE1 CE2 <br/> Main SPI 9 10 11 8 7 - <br/> Aux SPI 19 20 21 18 17 16</p>    <pre>         pi: &gt;=0 (as returned by <b>pigpio_start</b>).
spi_channel: 0-1 (0-2 for the auxiliary SPI).
       baud: 32K-125M (values above 30M are unlikely to work).
  spi_flags: see below.
    </pre>  <p>Returns a handle (&gt;=0) if OK, otherwise PI_BAD_SPI_CHANNEL, PI_BAD_SPI_SPEED, PI_BAD_FLAGS, PI_NO_AUX_SPI, or PI_SPI_OPEN_FAILED.</p>  <p>spi_flags consists of the least significant 22 bits.</p>    <pre>21 20 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0
 b  b  b  b  b  b  R  T  n  n  n  n  W  A u2 u1 u0 p2 p1 p0  m  m
    </pre>  <p>mm defines the SPI mode.</p>  <p>Warning: modes 1 and 3 do not appear to work on the auxiliary SPI.</p>    <pre>Mode POL PHA
 0    0   0
 1    0   1
 2    1   0
 3    1   1
    </pre>  <p>px is 0 if CEx is active low (default) and 1 for active high.</p>  <p>ux is 0 if the CEx GPIO is reserved for SPI (default) and 1 otherwise.</p>  <p>A is 0 for the main SPI, 1 for the auxiliary SPI.</p>  <p>W is 0 if the device is not 3-wire, 1 if the device is 3-wire. Main SPI only.</p>  <p>nnnn defines the number of bytes (0-15) to write before switching the MOSI line to MISO to read data. This field is ignored if W is not set. Main SPI only.</p>  <p>T is 1 if the least significant bit is transmitted on MOSI first, the default (0) shifts the most significant bit out first. Auxiliary SPI only.</p>  <p>R is 1 if the least significant bit is received on MISO first, the default (0) receives the most significant bit first. Auxiliary SPI only.</p>  <p>bbbbbb defines the word size in bits (0-32). The default (0) sets 8 bits per word. Auxiliary SPI only.</p>  <p>The <b>spi_read</b>, <b>spi_write</b>, and <b>spi_xfer</b> functions transfer data packed into 1, 2, or 4 bytes according to the word size in bits.</p>  <p>For bits 1-8 there will be one byte per character. <br/> For bits 9-16 there will be two bytes per character. <br/> For bits 17-32 there will be four bytes per character.</p>  <p>Multi-byte transfers are made in least significant byte first order.</p>  <p>E.g. to transfer 32 11-bit words buf should contain 64 bytes and count should be 64.</p>  <p>E.g. to transfer the 14 bit value 0x1ABC send the bytes 0xBC followed by 0x1A.</p>  <p>The other bits in flags should be set to zero.</p>  </dd> 
<dt><b>int spi_close(int pi, unsigned handle)</b></dt> 
 
 
<dd>This functions closes the SPI device identified by the handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>spi_open</b>.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  </dd> 
<dt><b>int spi_read(int pi, unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This function reads count bytes of data from the SPI device associated with the handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>spi_open</b>.
   buf: an array to receive the read data bytes.
 count: the number of bytes to read.
    </pre>  <p>Returns the number of bytes transferred if OK, otherwise PI_BAD_HANDLE, PI_BAD_SPI_COUNT, or PI_SPI_XFER_FAILED.</p>  </dd> 
<dt><b>int spi_write(int pi, unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This function writes count bytes of data from buf to the SPI device associated with the handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>spi_open</b>.
   buf: the data bytes to write.
 count: the number of bytes to write.
    </pre>  <p>Returns the number of bytes transferred if OK, otherwise PI_BAD_HANDLE, PI_BAD_SPI_COUNT, or PI_SPI_XFER_FAILED.</p>  </dd> 
<dt><b>int spi_xfer(int pi, unsigned handle, char *txBuf, char *rxBuf, unsigned count)</b></dt> 
 
 
<dd>This function transfers count bytes of data from txBuf to the SPI device associated with the handle. Simultaneously count bytes of data are read from the device and placed in rxBuf.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>spi_open</b>.
 txBuf: the data bytes to write.
 rxBuf: the received data bytes.
 count: the number of bytes to transfer.
    </pre>  <p>Returns the number of bytes transferred if OK, otherwise PI_BAD_HANDLE, PI_BAD_SPI_COUNT, or PI_SPI_XFER_FAILED.</p>  </dd> 
<dt><b>int serial_open(int pi, char *ser_tty, unsigned baud, unsigned ser_flags)</b></dt> 
 
 
<dd>This function opens a serial device at a specified baud rate with specified flags. The device name must start with /dev/tty or /dev/serial.      <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
  ser_tty: the serial device to open.
     baud: the baud rate in bits per second, see below.
ser_flags: 0.
    </pre>  <p>Returns a handle (&gt;=0) if OK, otherwise PI_NO_HANDLE, or PI_SER_OPEN_FAILED.</p>  <p>The baud rate must be one of 50, 75, 110, 134, 150, 200, 300, 600, 1200, 1800, 2400, 4800, 9600, 19200, 38400, 57600, 115200, or 230400.</p>  <p>No flags are currently defined. This parameter should be set to zero.</p>  </dd> 
<dt><b>int serial_close(int pi, unsigned handle)</b></dt> 
 
 
<dd>This function closes the serial device associated with handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>serial_open</b>.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  </dd> 
<dt><b>int serial_write_byte(int pi, unsigned handle, unsigned bVal)</b></dt> 
 
 
<dd>This function writes bVal to the serial port associated with handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>serial_open</b>.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_SER_WRITE_FAILED.</p>  </dd> 
<dt><b>int serial_read_byte(int pi, unsigned handle)</b></dt> 
 
 
<dd>This function reads a byte from the serial port associated with handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>serial_open</b>.
    </pre>  <p>Returns the read byte (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_SER_READ_NO_DATA, or PI_SER_READ_FAILED.</p>  <p>If no data is ready PI_SER_READ_NO_DATA is returned.</p>  </dd> 
<dt><b>int serial_write(int pi, unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This function writes count bytes from buf to the the serial port associated with handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>serial_open</b>.
   buf: the array of bytes to write.
 count: the number of bytes to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_SER_WRITE_FAILED.</p>  </dd> 
<dt><b>int serial_read(int pi, unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This function reads up to count bytes from the the serial port associated with handle and writes them to buf.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>serial_open</b>.
   buf: an array to receive the read data.
 count: the maximum number of bytes to read.
    </pre>  <p>Returns the number of bytes read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, PI_SER_READ_NO_DATA, or PI_SER_WRITE_FAILED.</p>  <p>If no data is ready zero is returned.</p>  </dd> 
<dt><b>int serial_data_available(int pi, unsigned handle)</b></dt> 
 
 
<dd>Returns the number of bytes available to be read from the device associated with handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0, as returned by a call to <b>serial_open</b>.
    </pre>  <p>Returns the number of bytes of data available (&gt;=0) if OK, otherwise PI_BAD_HANDLE.</p>  </dd> 
<dt><b>int custom_1(int pi, unsigned arg1, unsigned arg2, char *argx, unsigned argc)</b></dt> 
 
 
<dd>This function is available for user customisation.  <p>It returns a single integer value.</p>    <pre>  pi: &gt;=0 (as returned by <b>pigpio_start</b>).
arg1: &gt;=0
arg2: &gt;=0
argx: extra (byte) arguments
argc: number of extra arguments
    </pre>  <p>Returns &gt;= 0 if OK, less than 0 indicates a user defined error.</p>  </dd> 
<dt><b>int custom_2(int pi, unsigned arg1, char *argx, unsigned argc, char *retBuf, unsigned retMax)</b></dt> 
 
 
<dd>This function is available for user customisation.  <p>It differs from custom_1 in that it returns an array of bytes rather than just an integer.</p>  <p>The return value is an integer indicating the number of returned bytes.</p>  <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
  arg1: &gt;=0
  argc: extra (byte) arguments
 count: number of extra arguments
retBuf: buffer for returned data
retMax: maximum number of bytes to return
    </pre>  <p>Returns &gt;= 0 if OK, less than 0 indicates a user defined error.</p>  <p>Note, the number of returned bytes will be retMax or less.</p>  </dd> 
<dt><b>int get_pad_strength(int pi, unsigned pad)</b></dt> 
 
 
<dd>This function returns the pad drive strength in mA.    <pre> pi: &gt;=0 (as returned by <b>pigpio_start</b>).
pad: 0-2, the pad to get.
    </pre>  <p>Returns the pad drive strength if OK, otherwise PI_BAD_PAD.</p>  <p>Pad GPIO <br/> 0 0-27 <br/> 1 28-45 <br/> 2 46-53</p>  <p><b>Example</b></p>  <pre>strength = get_pad_strength(pi, 0); //  get pad 0 strength
    </pre>  </dd> 
<dt><b>int set_pad_strength(int pi, unsigned pad, unsigned padStrength)</b></dt> 
 
 
<dd>This function sets the pad drive strength in mA.    <pre>         pi: &gt;=0 (as returned by <b>pigpio_start</b>).
        pad: 0-2, the pad to set.
padStrength: 1-16 mA.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_PAD, or PI_BAD_STRENGTH.</p>  <p>Pad GPIO <br/> 0 0-27 <br/> 1 28-45 <br/> 2 46-53</p>  <p><b>Example</b></p>  <pre>set_pad_strength(pi, 0, 10); // set pad 0 strength to 10 mA
    </pre>  </dd> 
<dt><b>int shell_(int pi, char *scriptName, char *scriptString)</b></dt> 
 
 
<dd>This function uses the system call to execute a shell script with the given string as its parameter.    <pre>          pi: &gt;=0 (as returned by <b>pigpio_start</b>).
  scriptName: the name of the script, only alphanumeric characters,
              '-' and '_' are allowed in the name.
scriptString: the string to pass to the script.
    </pre>  <p>The exit status of the system call is returned if OK, otherwise PI_BAD_SHELL_STATUS.</p>  <p>scriptName must exist in /opt/pigpio/cgi and must be executable.</p>  <p>The returned exit status is normally 256 times that set by the shell script exit function. If the script can't be found 32512 will be returned.</p>  <p>The following table gives some example returned statuses.</p>  <p>Script exit status Returned system call status <br/> 1 256 <br/> 5 1280 <br/> 10 2560 <br/> 200 51200 <br/> script not found 32512</p>  <p><b>Example</b></p>  <pre>// pass two parameters, hello and world
status = shell_(pi, &quot;scr1&quot;, &quot;hello world&quot;);

// pass three parameters, hello, string with spaces, and world
status = shell_(pi, &quot;scr1&quot;, &quot;hello 'string with spaces' world&quot;);

// pass one parameter, hello string with spaces world
status = shell_(pi, &quot;scr1&quot;, &quot;
    </pre>  </dd> 
<dt><b>int file_open(int pi, char *file, unsigned mode)</b></dt> 
 
 
<dd>This function returns a handle to a file opened in a specified mode.    <pre>  pi: &gt;=0 (as returned by <b>pigpio_start</b>).
file: the file to open.
mode: the file open mode.
    </pre>  <p>Returns a handle (&gt;=0) if OK, otherwise PI_NO_HANDLE, PI_NO_FILE_ACCESS, PI_BAD_FILE_MODE, PI_FILE_OPEN_FAILED, or PI_FILE_IS_A_DIR.</p>  <p>File</p>  <p>A file may only be opened if permission is granted by an entry in /opt/pigpio/access. This is intended to allow remote access to files in a more or less controlled manner.</p>  <p>Each entry in /opt/pigpio/access takes the form of a file path which may contain wildcards followed by a single letter permission. The permission may be R for read, W for write, U for read/write, and N for no access.</p>  <p>Where more than one entry matches a file the most specific rule applies. If no entry matches a file then access is denied.</p>  <p>Suppose /opt/pigpio/access contains the following entries</p>    <pre>/home/* n
/home/pi/shared/dir_1/* w
/home/pi/shared/dir_2/* r
/home/pi/shared/dir_3/* u
/home/pi/shared/dir_1/file.txt n
    </pre>  <p>Files may be written in directory dir_1 with the exception of file.txt.</p>  <p>Files may be read in directory dir_2.</p>  <p>Files may be read and written in directory dir_3.</p>  <p>If a directory allows read, write, or read/write access then files may be created in that directory.</p>  <p>In an attempt to prevent risky permissions the following paths are ignored in /opt/pigpio/access.</p>    <pre>a path containing ..
a path containing only wildcards (*?)
a path containing less than two non-wildcard parts
    </pre>  <p>Mode</p>  <p>The mode may have the following values.</p>  <p>Macro Value Meaning <br/> PI_FILE_READ 1 open file for reading <br/> PI_FILE_WRITE 2 open file for writing <br/> PI_FILE_RW 3 open file for reading and writing</p>  <p>The following values may be or'd into the mode.</p>  <p>Macro Value Meaning <br/> PI_FILE_APPEND 4 Writes append data to the end of the file <br/> PI_FILE_CREATE 8 The file is created if it doesn't exist <br/> PI_FILE_TRUNC 16 The file is truncated</p>  <p>Newly created files are owned by root with permissions owner read and write.</p>  <p><b>Example</b></p>  <pre>#include &lt;stdio.h&gt;
#include &lt;pigpiod_if2.h&gt;

int main(int argc, char *argv[])
{
   int pi, handle, c;
   char buf[60000];

   pi = pigpio_start(NULL, NULL);

   if (pi &lt; 0) return 1;

   // assumes /opt/pigpio/access contains the following line
   // /ram/*.c r

   handle = file_open(pi, &quot;/ram/pigpio.c&quot;, PI_FILE_READ);

   if (handle &gt;= 0)
   {
      while ((c=file_read(pi, handle, buf, sizeof(buf)-1)))
      {
         buf[c] = 0;
         printf(&quot;%s&quot;, buf);
      }

      file_close(pi, handle);
   }

   pigpio_stop(pi);
}
    </pre>  </dd> 
<dt><b>int file_close(int pi, unsigned handle)</b></dt> 
 
 
<dd>This function closes the file associated with handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0 (as returned by <b>file_open</b>).
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  <p><b>Example</b></p>  <pre>file_close(pi, handle);
    </pre>  </dd> 
<dt><b>int file_write(int pi, unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This function writes count bytes from buf to the the file associated with handle.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0 (as returned by <b>file_open</b>).
   buf: the array of bytes to write.
 count: the number of bytes to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, PI_FILE_NOT_WOPEN, or PI_BAD_FILE_WRITE.</p>  <p><b>Example</b></p>  <pre>if (file_write(pi, handle, buf, 100) == 0)
{
   // file written okay
}
else
{
   // error
}
    </pre>  </dd> 
<dt><b>int file_read(int pi, unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This function reads up to count bytes from the the file associated with handle and writes them to buf.    <pre>    pi: &gt;=0 (as returned by <b>pigpio_start</b>).
handle: &gt;=0 (as returned by <b>file_open</b>).
   buf: an array to receive the read data.
 count: the maximum number of bytes to read.
    </pre>  <p>Returns the number of bytes read (&gt;0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, PI_FILE_NOT_ROPEN, or PI_BAD_FILE_WRITE.</p>  <p><b>Example</b></p>  <pre>   bytes = file_read(pi, handle, buf, sizeof(buf));

   if (bytes &gt;= 0)
   {
      // process read data
   }
    </pre>  </dd> 
<dt><b>int file_seek(int pi, unsigned handle, int32_t seekOffset, int seekFrom)</b></dt> 
 
 
<dd>This function seeks to a position within the file associated with handle.    <pre>        pi: &gt;=0 (as returned by <b>pigpio_start</b>).
    handle: &gt;=0 (as returned by <b>file_open</b>).
seekOffset: the number of bytes to move.  Positive offsets
            move forward, negative offsets backwards.
  seekFrom: one of PI_FROM_START (0), PI_FROM_CURRENT (1),
            or PI_FROM_END (2).
    </pre>  <p>Returns the new byte position within the file (&gt;=0) if OK, otherwise PI_BAD_HANDLE, or PI_BAD_FILE_SEEK.</p>  <p><b>Example</b></p>  <pre>file_seek(pi, handle, 123, PI_FROM_START); // Start plus 123

size = file_seek(pi, handle, 0, PI_FROM_END); // End, return size

pos = file_seek(pi, handle, 0, PI_FROM_CURRENT); // Current position
    </pre>  </dd> 
<dt><b>int file_list(int pi, char *fpat, char *buf, unsigned count)</b></dt> 
 
 
<dd>This function returns a list of files which match a pattern.    <pre>   pi: &gt;=0 (as returned by <b>pigpio_start</b>).
 fpat: file pattern to match.
  buf: an array to receive the matching file names.
count: the maximum number of bytes to read.
    </pre>  <p>Returns the number of returned bytes if OK, otherwise PI_NO_FILE_ACCESS, or PI_NO_FILE_MATCH.</p>  <p>The pattern must match an entry in /opt/pigpio/access. The pattern may contain wildcards. See <b>file_open</b>.</p>  <p>NOTE</p>  <p>The returned value is not the number of files, it is the number of bytes in the buffer. The file names are separated by newline characters.</p>  <p><b>Example</b></p>  <pre>#include &lt;stdio.h&gt;
#include &lt;pigpiod_if2.h&gt;

int main(int argc, char *argv[])
{
   int pi, handle, c;
   char buf[60000];

   pi = pigpio_start(NULL, NULL);

   if (pi &lt; 0) return 1;

   // assumes /opt/pigpio/access contains the following line
   // /ram/*.c r

   c = file_list(pi, &quot;/ram/p*.c&quot;, buf, sizeof(buf));

   if (c &gt;= 0)
   {
      buf[c] = 0;
      printf(&quot;%s&quot;, buf);
   }

   pigpio_stop(pi);
}
    </pre>  </dd> 
<dt><b>int callback(int pi, unsigned user_gpio, unsigned edge, CBFunc_t f)</b></dt> 
 
 
<dd>This function initialises a new callback.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
     edge: RISING_EDGE, FALLING_EDGE, or EITHER_EDGE.
        f: the callback function.
    </pre>  <p>The function returns a callback id if OK, otherwise pigif_bad_malloc, pigif_duplicate_callback, or pigif_bad_callback.</p>  <p>The callback is called with the GPIO, edge, and tick, whenever the GPIO has the identified edge.</p>    <pre>Parameter   Value    Meaning

GPIO        0-31     The GPIO which has changed state

edge        0-2      0 = change to low (a falling edge)
                     1 = change to high (a rising edge)
                     2 = no level change (a watchdog timeout)

tick        32 bit   The number of microseconds since boot
                     WARNING: this wraps around from
                     4294967295 to 0 roughly every 72 minutes
    </pre>  <p>The GPIO are sampled at a rate set when the pigpio daemon is started (default 5 us).</p>  <p>The number of samples per second is given in the following table.</p>    <pre>              samples
              per sec

         1  1,000,000
         2    500,000
sample   4    250,000
rate     5    200,000
(us)     8    125,000
        10    100,000
    </pre>  <p>GPIO level changes shorter than the sample rate may be missed.</p>  <p>The daemon software which generates the callbacks is triggered 1000 times per second. The callbacks will be called once per level change since the last time they were called. i.e. The callbacks will get all level changes but there will be a latency.</p>  <p>If you want to track the level of more than one GPIO do so by maintaining the state in the callback. Do not use <b>gpio_read</b>. Remember the event that triggered the callback may have happened several milliseconds before and the GPIO may have changed level many times since then.</p>  </dd> 
<dt><b>int callback_ex(int pi, unsigned user_gpio, unsigned edge, CBFuncEx_t f, void *userdata)</b></dt> 
 
 
<dd>This function initialises a new callback.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
     edge: RISING_EDGE, FALLING_EDGE, or EITHER_EDGE.
        f: the callback function.
 userdata: a pointer to arbitrary user data.
    </pre>  <p>The function returns a callback id if OK, otherwise pigif_bad_malloc, pigif_duplicate_callback, or pigif_bad_callback.</p>  <p>The callback is called with the GPIO, edge, tick, and the userdata pointer, whenever the GPIO has the identified edge.</p>    <pre>Parameter   Value    Meaning

GPIO        0-31     The GPIO which has changed state

edge        0-2      0 = change to low (a falling edge)
                     1 = change to high (a rising edge)
                     2 = no level change (a watchdog timeout)

tick        32 bit   The number of microseconds since boot
                     WARNING: this wraps around from
                     4294967295 to 0 roughly every 72 minutes

userdata    pointer  Pointer to an arbitrary object
    </pre>  </dd> 
<dt><b>int callback_cancel(unsigned callback_id)</b></dt> 
 
 
<dd>This function cancels a callback identified by its id.    <pre>callback_id: &gt;=0, as returned by a call to <b>callback</b> or <b>callback_ex</b>.
    </pre>  <p>The function returns 0 if OK, otherwise pigif_callback_not_found.</p>  </dd> 
<dt><b>int wait_for_edge(int pi, unsigned user_gpio, unsigned edge, double timeout)</b></dt> 
 
 
<dd>This function waits for an edge on the GPIO for up to timeout seconds.    <pre>       pi: &gt;=0 (as returned by <b>pigpio_start</b>).
user_gpio: 0-31.
     edge: RISING_EDGE, FALLING_EDGE, or EITHER_EDGE.
  timeout: &gt;=0.
    </pre>  <p>The function returns when the edge occurs or after the timeout.</p>  <p>Do not use this function for precise timing purposes, the edge is only checked 20 times a second. Whenever you need to know the accurate time of GPIO events use a <b>callback</b> function.</p>  <p>The function returns 1 if the edge occurred, otherwise 0.</p>  </dd> 
<dt><b>int bsc_xfer(int pi, bsc_xfer_t *bscxfer)</b></dt> 
 
 
<dd>This function provides a low-level interface to the SPI/I2C Slave peripheral on the BCM chip.  <p>This peripheral allows the Pi to act as a hardware slave device on an I2C or SPI bus.</p>  <p>This is not a bit bang version and as such is OS timing independent. The bus timing is handled directly by the chip.</p>  <p>The output process is simple. You simply append data to the FIFO buffer on the chip. This works like a queue, you add data to the queue and the master removes it.</p>  <p>I can't get SPI to work properly. I tried with a control word of 0x303 and swapped MISO and MOSI.</p>  <p>The function sets the BSC mode, writes any data in the transmit buffer to the BSC transmit FIFO, and copies any data in the BSC receive FIFO to the receive buffer.</p>    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
bscxfer: a structure defining the transfer.

typedef struct
{
   uint32_t control;          // Write
   int rxCnt;                 // Read only
   char rxBuf[BSC_FIFO_SIZE]; // Read only
   int txCnt;                 // Write
   char txBuf[BSC_FIFO_SIZE]; // Write
} bsc_xfer_t;
    </pre>  <p>To start a transfer set control (see below), copy the bytes to be added to the transmit FIFO (if any) to txBuf and set txCnt to the number of copied bytes.</p>  <p>Upon return rxCnt will be set to the number of received bytes placed in rxBuf.</p>  <p>The returned function value is the status of the transfer (see below).</p>  <p>If there was an error the status will be less than zero (and will contain the error code).</p>  <p>The most significant word of the returned status contains the number of bytes actually copied from txBuf to the BSC transmit FIFO (may be less than requested if the FIFO already contained untransmitted data).</p>  <p>Note that the control word sets the BSC mode. The BSC will stay in that mode until a different control word is sent.</p>  <p>GPIO used for models other than those based on the BCM2711.</p>  <p> <br/> SDA SCL MOSI SCLK MISO CE <br/> I2C 18 19 - - - - <br/> SPI - - 18 19 20 21</p>  <p>GPIO used for models based on the BCM2711 (e.g. the Pi4B).</p>  <p> <br/> SDA SCL MOSI SCLK MISO CE <br/> I2C 10 11 - - - - <br/> SPI - - 10 11 9 8</p>  <p>When a zero control word is received the used GPIO will be reset to INPUT mode.</p>  <p>control consists of the following bits.</p>    <pre>22 21 20 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0
 a  a  a  a  a  a  a  -  - IT HC TF IR RE TE BK EC ES PL PH I2 SP EN
    </pre>  <p>Bits 0-13 are copied unchanged to the BSC CR register. See pages 163-165 of the Broadcom peripherals document for full details.</p>  <p>aaaaaaa defines the I2C slave address (only relevant in I2C mode) <br/> IT invert transmit status flags <br/> HC enable host control <br/> TF enable test FIFO <br/> IR invert receive status flags <br/> RE enable receive <br/> TE enable transmit <br/> BK abort operation and clear FIFOs <br/> EC send control register as first I2C byte <br/> ES send status register as first I2C byte <br/> PL set SPI polarity high <br/> PH set SPI phase high <br/> I2 enable I2C mode <br/> SP enable SPI mode <br/> EN enable BSC peripheral</p>  <p>The returned status has the following format</p>    <pre>20 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0
 S  S  S  S  S  R  R  R  R  R  T  T  T  T  T RB TE RF TF RE TB
    </pre>  <p>Bits 0-15 are copied unchanged from the BSC FR register. See pages 165-166 of the Broadcom peripherals document for full details.</p>  <p>SSSSS number of bytes successfully copied to transmit FIFO <br/> RRRRR number of bytes in receieve FIFO <br/> TTTTT number of bytes in transmit FIFO <br/> RB receive busy <br/> TE transmit FIFO empty <br/> RF receive FIFO full <br/> TF transmit FIFO full <br/> RE receive FIFO empty <br/> TB transmit busy</p>  <p>The following example shows how to configure the BSC peripheral as an I2C slave with address 0x13 and send four bytes.</p>  <p><b>Example</b></p>  <pre>bsc_xfer_t xfer;

xfer.control = (0x13&lt;&lt;16) | 0x305;

memcpy(xfer.txBuf, &quot;ABCD&quot;, 4);
xfer.txCnt = 4;

status = bsc_xfer(pi, &amp;xfer);

if (status &gt;= 0)
{
   // process transfer
}
    </pre>  </dd> 
<dt><b>int bsc_i2c(int pi, int i2c_addr, bsc_xfer_t *bscxfer)</b></dt> 
 
 
<dd>This function allows the Pi to act as a slave I2C device.  <p>This function is not available on the BCM2711 (e.g.as used in the Pi4B).</p>  <p>The data bytes (if any) are written to the BSC transmit FIFO and the bytes in the BSC receive FIFO are returned.</p>    <pre>      pi: &gt;=0 (as returned by <b>pigpio_start</b>).
i2c_addr: 0-0x7F.
 bscxfer: a structure defining the transfer.

typedef struct
{
   uint32_t control;          // N/A
   int rxCnt;                 // Read only
   char rxBuf[BSC_FIFO_SIZE]; // Read only
   int txCnt;                 // Write
   char txBuf[BSC_FIFO_SIZE]; // Write
} bsc_xfer_t;
    </pre>  <p>txCnt is set to the number of bytes to be transmitted, possibly zero. The data itself should be copied to txBuf.</p>  <p>Any received data will be written to rxBuf with rxCnt set.</p>  <p>See <b>bsc_xfer</b> for details of the returned status value.</p>  <p>If there was an error the status will be less than zero (and will contain the error code).</p>  <p>Note that an i2c_address of 0 may be used to close the BSC device and reassign the used GPIO as inputs.</p>  </dd> 
<dt><b>int event_callback(int pi, unsigned event, evtCBFunc_t f)</b></dt> 
 
 
<dd>This function initialises an event callback.    <pre>   pi: &gt;=0 (as returned by <b>pigpio_start</b>).
event: 0-31.
    f: the callback function.
    </pre>  <p>The function returns a callback id if OK, otherwise pigif_bad_malloc, pigif_duplicate_callback, or pigif_bad_callback.</p>  <p>The callback is called with the event id, and tick, whenever the event occurs.</p>  </dd> 
<dt><b>int event_callback_ex(int pi, unsigned event, evtCBFuncEx_t f, void *userdata)</b></dt> 
 
 
<dd>This function initialises an event callback.    <pre>      pi: &gt;=0 (as returned by <b>pigpio_start</b>).
   event: 0-31.
       f: the callback function.
userdata: a pointer to arbitrary user data.
    </pre>  <p>The function returns a callback id if OK, otherwise pigif_bad_malloc, pigif_duplicate_callback, or pigif_bad_callback.</p>  <p>The callback is called with the event id, the tick, and the userdata pointer whenever the event occurs.</p>  </dd> 
<dt><b>int event_callback_cancel(unsigned callback_id)</b></dt> 
 
 
<dd>This function cancels an event callback identified by its id.    <pre>callback_id: &gt;=0, as returned by a call to <b>event_callback</b> or
<b>event_callback_ex</b>.
    </pre>  <p>The function returns 0 if OK, otherwise pigif_callback_not_found.</p>  </dd> 
<dt><b>int wait_for_event(int pi, unsigned event, double timeout)</b></dt> 
 
 
<dd>This function waits for an event for up to timeout seconds.    <pre>     pi: &gt;=0 (as returned by <b>pigpio_start</b>).
  event: 0-31.
timeout: &gt;=0.
    </pre>  <p>The function returns when the event occurs or after the timeout.</p>  <p>The function returns 1 if the event occurred, otherwise 0.</p>  </dd> 
<dt><b>int event_trigger(int pi, unsigned event)</b></dt> 
 
 
<dd>This function signals the occurrence of an event.    <pre>   pi: &gt;=0 (as returned by <b>pigpio_start</b>).
event: 0-31.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_EVENT_ID.</p>  <p>An event is a signal used to inform one or more consumers to start an action. Each consumer which has registered an interest in the event (e.g. by calling <b>event_callback</b>) will be informed by a callback.</p>  <p>One event, PI_EVENT_BSC (31) is predefined. This event is auto generated on BSC slave activity.</p>  <p>The meaning of other events is arbitrary.</p>  <p>Note that other than its id and its tick there is no data associated with an event.</p> </dd>
</dl> <h2>PARAMETERS</h2>

<dl> 
<dt><b>active</b>: 0-1000000</dt> 
<dd>  <p>The number of microseconds level changes are reported for once a noise filter has been triggered (by <b>steady</b> microseconds of a stable level).</p>    </dd> 
<dt><b>*addrStr</b></dt> 
<dd>A string specifying the host or IP address of the Pi running the pigpio daemon. It may be NULL in which case localhost is used unless overridden by the PIGPIO_ADDR environment variable.    </dd> 
<dt><b>arg1</b></dt> 
<dd>An unsigned argument passed to a user customised function. Its meaning is defined by the customiser.    </dd> 
<dt><b>arg2</b></dt> 
<dd>An unsigned argument passed to a user customised function. Its meaning is defined by the customiser.    </dd> 
<dt><b>argc</b></dt> 
<dd>The count of bytes passed to a user customised function.    </dd> 
<dt><b>*argx</b></dt> 
<dd>A pointer to an array of bytes passed to a user customised function. Its meaning and content is defined by the customiser.    </dd> 
<dt><b>baud</b></dt> 
<dd>The speed of serial communication (I2C, SPI, serial link, waves) in bits per second.    </dd> 
<dt><b>bit</b></dt> 
<dd>A value of 0 or 1.    </dd> 
<dt><b>bits</b></dt> 
<dd>A value used to select GPIO. If bit n of bits is set then GPIO n is selected.  <p>A convenient way to set bit n is to or in (1&lt;&lt;n).</p>  <p>e.g. to select bits 5, 9, 23 you could use (1&lt;&lt;5) | (1&lt;&lt;9) | (1&lt;&lt;23).</p>    </dd> 
<dt><b>bsc_xfer_t</b></dt> 
<dd>    <pre>typedef struct
{
   uint32_t control;          // Write
   int rxCnt;                 // Read only
   char rxBuf[BSC_FIFO_SIZE]; // Read only
   int txCnt;                 // Write
   char txBuf[BSC_FIFO_SIZE]; // Write
} bsc_xfer_t;
    </pre>    </dd> 
<dt><b>*bscxfer</b></dt> 
<dd>A pointer to a <b>bsc_xfer_t</b> object used to control a BSC transfer.    </dd> 
<dt><b>*buf</b></dt> 
<dd>A buffer to hold data being sent or being received.    </dd> 
<dt><b>bufSize</b></dt> 
<dd>The size in bytes of a buffer.      </dd> 
<dt><b>bVal</b>: 0-255 (Hex 0x0-0xFF, Octal 0-0377)</dt> 
<dd>An 8-bit byte value.    </dd> 
<dt><b>callback_id</b></dt> 
<dd>A value &gt;=0, as returned by a call to a callback function, one of  <p><b>callback</b> <br/> <b>callback_ex</b> <br/> <b>event_callback</b> <br/> <b>event_callback_ex</b></p>  <p>The id is passed to <b>callback_cancel</b> or <b>event_callback_cancel</b> to cancel the callback.</p>    </dd> 
<dt><b>CBFunc_t</b></dt> 
<dd>  <pre>typedef void (*CBFunc_t)
   (int pi, unsigned user_gpio, unsigned level, uint32_t tick);
    </pre>    </dd> 
<dt><b>CBFuncEx_t</b></dt> 
<dd>  <pre>typedef void (*CBFuncEx_t)
   (int pi, unsigned user_gpio, unsigned level, uint32_t tick, void * userdata);
    </pre>    </dd> 
<dt><b>char</b></dt> 
<dd>A single character, an 8 bit quantity able to store 0-255.    </dd> 
<dt><b>clkfreq</b>: 4689-250M (13184-375M for the BCM2711)</dt> 
<dd>The hardware clock frequency.    </dd> 
<dt><b>count</b></dt> 
<dd>The number of bytes to be transferred in a file, I2C, SPI, or serial command.    </dd> 
<dt><b>CS</b></dt> 
<dd>The GPIO used for the slave select signal when bit banging SPI.    </dd> 
<dt><b>data_bits</b>: 1-32</dt> 
<dd>The number of data bits in each character of serial data.    <pre>#define PI_MIN_WAVE_DATABITS 1
#define PI_MAX_WAVE_DATABITS 32
    </pre>    </dd> 
<dt><b>double</b></dt> 
<dd>A floating point number.    </dd> 
<dt><b>dutycycle</b>: 0-range</dt> 
<dd>A number representing the ratio of on time to off time for PWM.  <p>The number may vary between 0 and range (default 255) where 0 is off and range is fully on.</p>    </dd> 
<dt><b>edge</b></dt> 
<dd>Used to identify a GPIO level transition of interest. A rising edge is a level change from 0 to 1. A falling edge is a level change from 1 to 0.    <pre>RISING_EDGE  0
FALLING_EDGE 1
EITHER_EDGE. 2
    </pre>    </dd> 
<dt><b>errnum</b></dt> 
<dd>A negative number indicating a function call failed and the nature of the error.    </dd> 
<dt><b>event</b>: 0-31</dt> 
<dd>An event is a signal used to inform one or more consumers to start an action.    </dd> 
<dt><b>evtCBFunc_t</b></dt> 
<dd>    <pre>typedef void (*evtCBFunc_t)
   (int pi, unsigned event, uint32_t tick);
    </pre>    </dd> 
<dt><b>evtCBFuncEx_t</b></dt> 
<dd>    <pre>typedef void (*evtCBFuncEx_t)
   (int pi, unsigned event, uint32_t tick, void *userdata);
    </pre>    </dd> 
<dt><b>f</b></dt> 
<dd>A function.    </dd> 
<dt><b>*file</b></dt> 
<dd>A full file path. To be accessible the path must match an entry in /opt/pigpio/access.    </dd> 
<dt><b>*fpat</b></dt> 
<dd>A file path which may contain wildcards. To be accessible the path must match an entry in /opt/pigpio/access.    </dd> 
<dt><b>frequency</b>: &gt;=0</dt> 
<dd>The number of times a GPIO is swiched on and off per second. This can be set per GPIO and may be as little as 5Hz or as much as 40KHz. The GPIO will be on for a proportion of the time as defined by its dutycycle.    </dd> 
<dt><b>gpio</b></dt> 
<dd>A Broadcom numbered GPIO, in the range 0-53.  <p>There are 54 General Purpose Input Outputs (GPIO) named GPIO0 through GPIO53.</p>  <p>They are split into two banks. Bank 1 consists of GPIO0 through GPIO31. Bank 2 consists of GPIO32 through GPIO53.</p>  <p>All the GPIO which are safe for the user to read and write are in bank 1. Not all GPIO in bank 1 are safe though. Type 1 boards have 17 safe GPIO. Type 2 boards have 21. Type 3 boards have 26.</p>  <p>See <b>get_hardware_revision</b>.</p>  <p>The user GPIO are marked with an X in the following table.</p>    <pre>          0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
Type 1    X  X  -  -  X  -  -  X  X  X  X  X  -  -  X  X
Type 2    -  -  X  X  X  -  -  X  X  X  X  X  -  -  X  X
Type 3          X  X  X  X  X  X  X  X  X  X  X  X  X  X

         16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31
Type 1    -  X  X  -  -  X  X  X  X  X  -  -  -  -  -  -
Type 2    -  X  X  -  -  -  X  X  X  X  -  X  X  X  X  X
Type 3    X  X  X  X  X  X  X  X  X  X  X  X  -  -  -  -
    </pre>    </dd> 
<dt><b>gpioPulse_t</b></dt> 
<dd>  <pre>typedef struct
{
   uint32_t gpioOn;
   uint32_t gpioOff;
   uint32_t usDelay;
} gpioPulse_t;
    </pre>    </dd> 
<dt><b>gpioThreadFunc_t</b></dt> 
<dd>  <pre>typedef void *(gpioThreadFunc_t) (void *);
    </pre>    </dd> 
<dt><b>handle</b>: &gt;=0</dt> 
<dd>A number referencing an object opened by one of  <p><b>file_open</b> <br/> <b>i2c_open</b> <br/> <b>notify_open</b> <br/> <b>serial_open</b> <br/> <b>spi_open</b></p>    </dd> 
<dt><b>i2c_addr</b>: 0-0x7F</dt> 
<dd>The address of a device on the I2C bus.    </dd> 
<dt><b>i2c_bus</b>: &gt;=0</dt> 
<dd>An I2C bus number.    </dd> 
<dt><b>i2c_flags</b>: 0</dt> 
<dd>Flags which modify an I2C open command. None are currently defined.    </dd> 
<dt><b>i2c_reg</b>: 0-255</dt> 
<dd>A register of an I2C device.    </dd> 
<dt><b>*inBuf</b></dt> 
<dd>A buffer used to pass data to a function.    </dd> 
<dt><b>inLen</b></dt> 
<dd>The number of bytes of data in a buffer.    </dd> 
<dt><b>int</b></dt> 
<dd>A whole number, negative or positive.    </dd> 
<dt><b>int32_t</b></dt> 
<dd>A 32-bit signed value.    </dd> 
<dt><b>invert</b></dt> 
<dd>A flag used to set normal or inverted bit bang serial data level logic.    </dd> 
<dt><b>level</b></dt> 
<dd>The level of a GPIO. Low or High.    <pre>PI_OFF 0
PI_ON 1

PI_CLEAR 0
PI_SET 1

PI_LOW 0
PI_HIGH 1
    </pre>  <p>There is one exception. If a watchdog expires on a GPIO the level will be reported as PI_TIMEOUT. See <b>set_watchdog</b>.</p>    <pre>PI_TIMEOUT 2
    </pre>    </dd> 
<dt><b>MISO</b></dt> 
<dd>The GPIO used for the MISO signal when bit banging SPI.    </dd> 
<dt><b>mode</b></dt> 
<dd>1. The operational mode of a GPIO, normally INPUT or OUTPUT.    <pre>PI_INPUT 0
PI_OUTPUT 1
PI_ALT0 4
PI_ALT1 5
PI_ALT2 6
PI_ALT3 7
PI_ALT4 3
PI_ALT5 2
    </pre>  <p>2. The mode of waveform transmission.</p>    <pre>PI_WAVE_MODE_ONE_SHOT      0
PI_WAVE_MODE_REPEAT        1
PI_WAVE_MODE_ONE_SHOT_SYNC 2
PI_WAVE_MODE_REPEAT_SYNC   3
    </pre>  <p>3. A file open mode.</p>    <pre>PI_FILE_READ  1
PI_FILE_WRITE 2
PI_FILE_RW    3
    </pre>  <p>The following values can be or'd into the mode.</p>    <pre>PI_FILE_APPEND 4
PI_FILE_CREATE 8
PI_FILE_TRUNC  16
    </pre>    </dd> 
<dt><b>MOSI</b></dt> 
<dd>The GPIO used for the MOSI signal when bit banging SPI.    </dd> 
<dt><b>numBytes</b></dt> 
<dd>The number of bytes used to store characters in a string. Depending on the number of bits per character there may be 1, 2, or 4 bytes per character.    </dd> 
<dt><b>numPar</b>: 0-10</dt> 
<dd>The number of parameters passed to a script.    </dd> 
<dt><b>numPulses</b></dt> 
<dd>The number of pulses to be added to a waveform.    </dd> 
<dt><b>offset</b></dt> 
<dd>The associated data starts this number of microseconds from the start of the waveform.    </dd> 
<dt><b>*outBuf</b></dt> 
<dd>A buffer used to return data from a function.    </dd> 
<dt><b>outLen</b></dt> 
<dd>The size in bytes of an output buffer.    </dd> 
<dt><b>pad</b>: 0-2</dt> 
<dd>A set of GPIO which share common drivers.  <p>Pad GPIO <br/> 0 0-27 <br/> 1 28-45 <br/> 2 46-53</p>    </dd> 
<dt><b>padStrength</b>: 1-16</dt> 
<dd>The mA which may be drawn from each GPIO whilst still guaranteeing the high and low levels.    </dd> 
<dt><b>*param</b></dt> 
<dd>An array of script parameters.    </dd> 
<dt><b>percent</b>: 0-100</dt> 
<dd>The size of waveform as percentage of maximum available.    </dd> 
<dt><b>pi</b></dt> 
<dd>An integer defining a connected Pi. The value is returned by <b>pigpio_start</b> upon success.    </dd> 
<dt><b>*portStr</b></dt> 
<dd>A string specifying the port address used by the Pi running the pigpio daemon. It may be NULL in which case &quot;8888&quot; is used unless overridden by the PIGPIO_PORT environment variable.    </dd> 
<dt><b>*pth</b></dt> 
<dd>A thread identifier, returned by <b>start_thread</b>.      </dd> 
<dt><b>pthread_t</b></dt> 
<dd>A thread identifier.    </dd> 
<dt><b>pud</b>: 0-2</dt> 
<dd>The setting of the pull up/down resistor for a GPIO, which may be off, pull-up, or pull-down.  <pre>PI_PUD_OFF 0
PI_PUD_DOWN 1
PI_PUD_UP 2
    </pre>    </dd> 
<dt><b>pulseLen</b></dt> 
<dd>1-100, the length of a trigger pulse in microseconds.    </dd> 
<dt><b>*pulses</b></dt> 
<dd>An array of pulses to be added to a waveform.    </dd> 
<dt><b>pulsewidth</b>: 0, 500-2500</dt> 
<dd>  <pre>PI_SERVO_OFF 0
PI_MIN_SERVO_PULSEWIDTH 500
PI_MAX_SERVO_PULSEWIDTH 2500
    </pre>    </dd> 
<dt><b>PWMduty</b>: 0-1000000 (1M)</dt> 
<dd>The hardware PWM dutycycle.    <pre>#define PI_HW_PWM_RANGE 1000000
    </pre>    </dd> 
<dt><b>PWMfreq</b>: 1-125M (1-187.5M for the BCM2711)</dt> 
<dd>The hardware PWM frequency.    <pre>#define PI_HW_PWM_MIN_FREQ 1
#define PI_HW_PWM_MAX_FREQ 125000000
#define PI_HW_PWM_MAX_FREQ_2711 187500000
    </pre>    </dd> 
<dt><b>range</b>: 25-40000</dt> 
<dd>The permissible dutycycle values are 0-range.    <pre>PI_MIN_DUTYCYCLE_RANGE 25
PI_MAX_DUTYCYCLE_RANGE 40000
    </pre>    </dd> 
<dt><b>*retBuf</b></dt> 
<dd>A buffer to hold a number of bytes returned to a used customised function,    </dd> 
<dt><b>retMax</b></dt> 
<dd>The maximum number of bytes a user customised function should return.      </dd> 
<dt><b>*rxBuf</b></dt> 
<dd>A pointer to a buffer to receive data.    </dd> 
<dt><b>SCL</b></dt> 
<dd>The user GPIO to use for the clock when bit banging I2C.    </dd> 
<dt><b>SCLK</b></dt> 
<dd>The GPIO used for the SCLK signal when bit banging SPI.    </dd> 
<dt><b>*script</b></dt> 
<dd>A pointer to the text of a script.    </dd> 
<dt><b>script_id</b></dt> 
<dd>An id of a stored script as returned by <b>store_script</b>.    </dd> 
<dt><b>*scriptName</b></dt> 
<dd>The name of a <b>shell_</b> script to be executed. The script must be present in /opt/pigpio/cgi and must have execute permission.    </dd> 
<dt><b>*scriptString</b></dt> 
<dd>The string to be passed to a <b>shell_</b> script to be executed.    </dd> 
<dt><b>SDA</b></dt> 
<dd>The user GPIO to use for data when bit banging I2C.    </dd> 
<dt><b>seconds</b></dt> 
<dd>The number of seconds.    </dd> 
<dt><b>seekFrom</b></dt> 
<dd>    <pre>PI_FROM_START   0
PI_FROM_CURRENT 1
PI_FROM_END     2
    </pre>    </dd> 
<dt><b>seekOffset</b></dt> 
<dd>The number of bytes to move forward (positive) or backwards (negative) from the seek position (start, current, or end of file).    </dd> 
<dt><b>ser_flags</b></dt> 
<dd>Flags which modify a serial open command. None are currently defined.    </dd> 
<dt><b>*ser_tty</b></dt> 
<dd>The name of a serial tty device, e.g. /dev/ttyAMA0, /dev/ttyUSB0, /dev/tty1.    </dd> 
<dt><b>size_t</b></dt> 
<dd>A standard type used to indicate the size of an object in bytes.    </dd> 
<dt><b>spi_channel</b></dt> 
<dd>A SPI channel, 0-2.    </dd> 
<dt><b>spi_flags</b></dt> 
<dd>See <b>spi_open</b> and <b>bb_spi_open</b>.    </dd> 
<dt><b>steady</b>: 0-300000</dt> 
<dd>  <p>The number of microseconds level changes must be stable for before reporting the level changed (<b>set_glitch_filter</b>) or triggering the active part of a noise filter (<b>set_noise_filter</b>).</p>    </dd> 
<dt><b>stop_bits</b>: 2-8</dt> 
<dd>The number of (half) stop bits to be used when adding serial data to a waveform.    <pre>#define PI_MIN_WAVE_HALFSTOPBITS 2
#define PI_MAX_WAVE_HALFSTOPBITS 8
    </pre>    </dd> 
<dt><b>*str</b></dt> 
<dd>An array of characters.    </dd> 
<dt><b>thread_func</b></dt> 
<dd>A function of type gpioThreadFunc_t used as the main function of a thread.    </dd> 
<dt><b>timeout</b></dt> 
<dd>A GPIO watchdog timeout in milliseconds.    <pre>PI_MIN_WDOG_TIMEOUT 0
PI_MAX_WDOG_TIMEOUT 60000
    </pre>    </dd> 
<dt><b>*txBuf</b></dt> 
<dd>An array of bytes to transmit.    </dd> 
<dt><b>uint32_t</b>: 0-0-4,294,967,295 (Hex 0x0-0xFFFFFFFF)</dt> 
<dd>A 32-bit unsigned value.    </dd> 
<dt><b>unsigned</b></dt> 
<dd>A whole number &gt;= 0.    </dd> 
<dt><b>user_gpio</b></dt> 
<dd>0-31, a Broadcom numbered GPIO.  <p>See <b>gpio</b>.</p>    </dd> 
<dt><b>*userdata</b></dt> 
<dd>  <p>A pointer to arbitrary user data. This may be used to identify the instance.</p>  <p>You must ensure that the pointer is in scope at the time it is processed. If it is a pointer to a global this is automatic. Do not pass the address of a local variable. If you want to pass a transient object then use the following technique.</p>  <p>In the calling function:</p>    <pre>user_type *userdata;
user_type my_userdata;

userdata = malloc(sizeof(user_type));
*userdata = my_userdata;
    </pre>  <p>In the receiving function:</p>    <pre>user_type my_userdata = *(user_type*)userdata;

free(userdata);
    </pre>    </dd> 
<dt><b>void</b></dt> 
<dd>Denoting no parameter is required    </dd> 
<dt><b>wave_add_*</b></dt> 
<dd>One of  <p><b>wave_add_new</b> <br/> <b>wave_add_generic</b> <br/> <b>wave_add_serial</b></p>    </dd> 
<dt><b>wave_id</b></dt> 
<dd>A number representing a waveform created by <b>wave_create</b>.    </dd> 
<dt><b>wave_send_*</b></dt> 
<dd>One of  <p><b>wave_send_once</b> <br/> <b>wave_send_repeat</b></p>    </dd> 
<dt><b>wVal</b>: 0-65535 (Hex 0x0-0xFFFF, Octal 0-0177777)</dt> 
<dd>A 16-bit word value.   </dd>
</dl> <h2>pigpiod_if2 Error Codes</h2>
<pre>typedef enum
{
   pigif_bad_send           = -2000,
   pigif_bad_recv           = -2001,
   pigif_bad_getaddrinfo    = -2002,
   pigif_bad_connect        = -2003,
   pigif_bad_socket         = -2004,
   pigif_bad_noib           = -2005,
   pigif_duplicate_callback = -2006,
   pigif_bad_malloc         = -2007,
   pigif_bad_callback       = -2008,
   pigif_notify_failed      = -2009,
   pigif_callback_not_found = -2010,
   pigif_unconnected_pi     = -2011,
   pigif_too_many_pis       = -2012,
} pigifError_t;

</pre>
 <h2>SEE ALSO</h2>
<p>pigpiod(1), pig2vcd(1), pigs(1), pigpio(3), pigpiod_if(3)</p> <h2>AUTHOR</h2>
<p>joan@abyz.me.uk</p>
