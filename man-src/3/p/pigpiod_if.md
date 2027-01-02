---
title: "pigpiod_if(3)"
name: "pigpiod_if"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pigpiod_if/"
description: "pigpiod_if – A C library to interface to the pigpio daemon."
---

<p>pigpiod_if – A C library to interface to the pigpio daemon.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pigpiod_if.h&gt;</code></pre><p>gcc -Wall -pthread -o prog prog.c -lpigpiod_if -lrt</p><p>./prog</p><h2>DESCRIPTION</h2>
<p>THIS LIBRARY IS DEPRECATED. NEW CODE SHOULD BE WRITTEN TO USE THE MORE VERSATILE pigpiod_if2 LIBRARY.</p>

<p>pigpiod_if is a C library for the Raspberry which allows control of the GPIO via the socket interface to the pigpio daemon.</p>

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
<p>Include &lt;pigpiod_if.h&gt; in your source files.</p>

<p>Assuming your source is in prog.c use the following command to build</p>

<pre>gcc -Wall -pthread -o prog prog.c -lpigpiod_if -lrt
</pre>

<p>to run make sure the pigpio daemon is running</p>

<pre>sudo pigpiod

 ./prog # sudo is not required to run programs linked to pigpiod_if
</pre>

<p>For examples see x_pigpiod_if.c within the pigpio archive file.</p>

 <h3>Notes</h3>
<p>All the functions which return an int return &lt; 0 on error</p>

 <h2>OVERVIEW</h2> <h3>ESSENTIAL</h3>
<p>pigpio_start Connects to the pigpio daemon <br/> pigpio_stop Disconnects from the pigpio daemon</p> <h3>BEGINNER</h3>
<p>set_mode Set a GPIO mode <br/> get_mode Get a GPIO mode</p>
<p>set_pull_up_down Set/clear GPIO pull up/down resistor</p>
<p>gpio_read Read a GPIO <br/> gpio_write Write a GPIO</p>
<p>set_PWM_dutycycle Start/stop PWM pulses on a GPIO <br/> get_PWM_dutycycle Get the PWM dutycycle in use on a GPIO</p>
<p>set_servo_pulsewidth Start/stop servo pulses on a GPIO <br/> get_servo_pulsewidth Get the servo pulsewidth in use on a GPIO</p>
<p>callback Create GPIO level change callback <br/> callback_ex Create GPIO level change callback <br/> callback_cancel Cancel a callback <br/> wait_for_edge Wait for GPIO level change</p> <h3>INTERMEDIATE</h3>
<p>gpio_trigger Send a trigger pulse to a GPIO.</p>
<p>set_watchdog Set a watchdog on a GPIO.</p>
<p>set_PWM_range Configure PWM range for a GPIO <br/> get_PWM_range Get configured PWM range for a GPIO</p>
<p>set_PWM_frequency Configure PWM frequency for a GPIO <br/> get_PWM_frequency Get configured PWM frequency for a GPIO</p>
<p>read_bank_1 Read all GPIO in bank 1 <br/> read_bank_2 Read all GPIO in bank 2</p>
<p>clear_bank_1 Clear selected GPIO in bank 1 <br/> clear_bank_2 Clear selected GPIO in bank 2</p>
<p>set_bank_1 Set selected GPIO in bank 1 <br/> set_bank_2 Set selected GPIO in bank 2</p>
<p>start_thread Start a new thread <br/> stop_thread Stop a previously started thread</p> <h3>ADVANCED</h3>
<p>get_PWM_real_range Get underlying PWM range for a GPIO</p>
<p>notify_open Request a notification handle <br/> notify_begin Start notifications for selected GPIO <br/> notify_pause Pause notifications <br/> notify_close Close a notification</p>
<p>bb_serial_read_open Opens a GPIO for bit bang serial reads <br/> bb_serial_read Reads bit bang serial data from a GPIO <br/> bb_serial_read_close Closes a GPIO for bit bang serial reads <br/> bb_serial_invert Invert serial logic (1 invert, 0 normal)</p>
<p>hardware_clock Start hardware clock on supported GPIO <br/> hardware_PWM Start hardware PWM on supported GPIO</p>
<p>set_glitch_filter Set a glitch filter on a GPIO <br/> set_noise_filter Set a noise filter on a GPIO</p> <h3>SCRIPTS</h3>
<p>store_script Store a script <br/> run_script Run a stored script <br/> script_status Get script status and parameters <br/> stop_script Stop a running script <br/> delete_script Delete a stored script</p> <h3>WAVES</h3>
<p>wave_clear Deletes all waveforms</p>
<p>wave_add_new Starts a new waveform <br/> wave_add_generic Adds a series of pulses to the waveform <br/> wave_add_serial Adds serial data to the waveform</p>
<p>wave_create Creates a waveform from added data <br/> wave_delete Deletes one or more waveforms</p>
<p>wave_send_once Transmits a waveform once <br/> wave_send_repeat Transmits a waveform repeatedly</p>
<p>wave_chain Transmits a chain of waveforms</p>
<p>wave_tx_busy Checks to see if the waveform has ended <br/> wave_tx_stop Aborts the current waveform</p>
<p>wave_get_micros Length in microseconds of the current waveform <br/> wave_get_high_micros Length of longest waveform so far <br/> wave_get_max_micros Absolute maximum allowed micros</p>
<p>wave_get_pulses Length in pulses of the current waveform <br/> wave_get_high_pulses Length of longest waveform so far <br/> wave_get_max_pulses Absolute maximum allowed pulses</p>
<p>wave_get_cbs Length in cbs of the current waveform <br/> wave_get_high_cbs Length of longest waveform so far <br/> wave_get_max_cbs Absolute maximum allowed cbs</p> <h3>I2C</h3>
<p>i2c_open Opens an I2C device <br/> i2c_close Closes an I2C device</p>
<p>i2c_write_quick smbus write quick <br/> i2c_write_byte smbus write byte <br/> i2c_read_byte smbus read byte <br/> i2c_write_byte_data smbus write byte data <br/> i2c_write_word_data smbus write word data <br/> i2c_read_byte_data smbus read byte data <br/> i2c_read_word_data smbus read word data <br/> i2c_process_call smbus process call <br/> i2c_write_block_data smbus write block data <br/> i2c_read_block_data smbus read block data <br/> i2c_block_process_call smbus block process call</p>
<p>i2c_write_i2c_block_data smbus write I2C block data <br/> i2c_read_i2c_block_data smbus read I2C block data</p>
<p>i2c_read_device Reads the raw I2C device <br/> i2c_write_device Writes the raw I2C device</p>
<p>i2c_zip Performs multiple I2C transactions</p>
<p>bb_i2c_open Opens GPIO for bit banging I2C <br/> bb_i2c_close Closes GPIO for bit banging I2C <br/> bb_i2c_zip Performs multiple bit banged I2C transactions</p> <h3>SPI</h3>
<p>spi_open Opens a SPI device <br/> spi_close Closes a SPI device</p>
<p>spi_read Reads bytes from a SPI device <br/> spi_write Writes bytes to a SPI device <br/> spi_xfer Transfers bytes with a SPI device</p> <h3>SERIAL</h3>
<p>serial_open Opens a serial device <br/> serial_close Closes a serial device</p>
<p>serial_write_byte Writes a byte to a serial device <br/> serial_read_byte Reads a byte from a serial device <br/> serial_write Writes bytes to a serial device <br/> serial_read Reads bytes from a serial device</p>
<p>serial_data_available Returns number of bytes ready to be read</p> <h3>CUSTOM</h3>
<p>custom_1 User custom function 1 <br/> custom_2 User custom function 2</p> <h3>UTILITIES</h3>
<p>get_current_tick Get current tick (microseconds)</p>
<p>get_hardware_revision Get hardware revision <br/> get_pigpio_version Get the pigpio version <br/> pigpiod_if_version Get the pigpiod_if version</p>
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
 
 
<dd>Return the pigpiod_if version.  </dd> 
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
    </pre>  </dd> 
<dt><b>void pigpio_stop(void)</b></dt> 
 
 
<dd>Terminates the connection to the pigpio daemon and releases resources used by the library.  </dd> 
<dt><b>int set_mode(unsigned gpio, unsigned mode)</b></dt> 
 
 
<dd>Set the GPIO mode.    <pre>gpio: 0-53.
mode: PI_INPUT, PI_OUTPUT, PI_ALT0, PI_ALT1,
      PI_ALT2, PI_ALT3, PI_ALT4, PI_ALT5.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_GPIO, PI_BAD_MODE, or PI_NOT_PERMITTED.</p>  </dd> 
<dt><b>int get_mode(unsigned gpio)</b></dt> 
 
 
<dd>Get the GPIO mode.    <pre>gpio: 0-53.
    </pre>  <p>Returns the GPIO mode if OK, otherwise PI_BAD_GPIO.</p>  </dd> 
<dt><b>int set_pull_up_down(unsigned gpio, unsigned pud)</b></dt> 
 
 
<dd>Set or clear the GPIO pull-up/down resistor.    <pre>gpio: 0-53.
 pud: PI_PUD_UP, PI_PUD_DOWN, PI_PUD_OFF.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_GPIO, PI_BAD_PUD, or PI_NOT_PERMITTED.</p>  </dd> 
<dt><b>int gpio_read(unsigned gpio)</b></dt> 
 
 
<dd>Read the GPIO level.    <pre>gpio:0-53.
    </pre>  <p>Returns the GPIO level if OK, otherwise PI_BAD_GPIO.</p>  </dd> 
<dt><b>int gpio_write(unsigned gpio, unsigned level)</b></dt> 
 
 
<dd>Write the GPIO level.    <pre> gpio: 0-53.
level: 0, 1.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_GPIO, PI_BAD_LEVEL, or PI_NOT_PERMITTED.</p>  <p>Notes</p>  <p>If PWM or servo pulses are active on the GPIO they are switched off.</p>  </dd> 
<dt><b>int set_PWM_dutycycle(unsigned user_gpio, unsigned dutycycle)</b></dt> 
 
 
<dd>Start (non-zero dutycycle) or stop (0) PWM pulses on the GPIO.    <pre>user_gpio: 0-31.
dutycycle: 0-range (range defaults to 255).
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_DUTYCYCLE, or PI_NOT_PERMITTED. Notes</p>  <p>The <b>set_PWM_range</b> function may be used to change the default range of 255.</p>  </dd> 
<dt><b>int get_PWM_dutycycle(unsigned user_gpio)</b></dt> 
 
 
<dd>Return the PWM dutycycle in use on a GPIO.    <pre>user_gpio: 0-31.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO or PI_NOT_PWM_GPIO.</p>  <p>For normal PWM the dutycycle will be out of the defined range for the GPIO (see <b>get_PWM_range</b>).</p>  <p>If a hardware clock is active on the GPIO the reported dutycycle will be 500000 (500k) out of 1000000 (1M).</p>  <p>If hardware PWM is active on the GPIO the reported dutycycle will be out of a 1000000 (1M).</p>  </dd> 
<dt><b>int set_PWM_range(unsigned user_gpio, unsigned range)</b></dt> 
 
 
<dd>Set the range of PWM values to be used on the GPIO.    <pre>user_gpio: 0-31.
    range: 25-40000.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_DUTYRANGE, or PI_NOT_PERMITTED.</p>  <p>Notes</p>  <p>If PWM is currently active on the GPIO its dutycycle will be scaled to reflect the new range.</p>  <p>The real range, the number of steps between fully off and fully on for each of the 18 available GPIO frequencies is</p>    <pre>  25(#1),    50(#2),   100(#3),   125(#4),    200(#5),    250(#6),
 400(#7),   500(#8),   625(#9),   800(#10),  1000(#11),  1250(#12),
2000(#13), 2500(#14), 4000(#15), 5000(#16), 10000(#17), 20000(#18)
    </pre>  <p>The real value set by set_PWM_range is (dutycycle * real range) / range.</p>  </dd> 
<dt><b>int get_PWM_range(unsigned user_gpio)</b></dt> 
 
 
<dd>Get the range of PWM values being used on the GPIO.    <pre>user_gpio: 0-31.
    </pre>  <p>Returns the dutycycle range used for the GPIO if OK, otherwise PI_BAD_USER_GPIO.</p>  <p>If a hardware clock or hardware PWM is active on the GPIO the reported range will be 1000000 (1M).</p>  </dd> 
<dt><b>int get_PWM_real_range(unsigned user_gpio)</b></dt> 
 
 
<dd>Get the real underlying range of PWM values being used on the GPIO.    <pre>user_gpio: 0-31.
    </pre>  <p>Returns the real range used for the GPIO if OK, otherwise PI_BAD_USER_GPIO.</p>  <p>If a hardware clock is active on the GPIO the reported real range will be 1000000 (1M).</p>  <p>If hardware PWM is active on the GPIO the reported real range will be approximately 250M divided by the set PWM frequency.</p>    </dd> 
<dt><b>int set_PWM_frequency(unsigned user_gpio, unsigned frequency)</b></dt> 
 
 
<dd>Set the frequency (in Hz) of the PWM to be used on the GPIO.    <pre>user_gpio: 0-31.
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
<dt><b>int get_PWM_frequency(unsigned user_gpio)</b></dt> 
 
 
<dd>Get the frequency of PWM being used on the GPIO.    <pre>user_gpio: 0-31.
    </pre>  <p>For normal PWM the frequency will be that defined for the GPIO by <b>set_PWM_frequency</b>.</p>  <p>If a hardware clock is active on the GPIO the reported frequency will be that set by <b>hardware_clock</b>.</p>  <p>If hardware PWM is active on the GPIO the reported frequency will be that set by <b>hardware_PWM</b>.</p>  <p>Returns the frequency (in hertz) used for the GPIO if OK, otherwise PI_BAD_USER_GPIO.</p>  </dd> 
<dt><b>int set_servo_pulsewidth(unsigned user_gpio, unsigned pulsewidth)</b></dt> 
 
 
<dd>Start (500-2500) or stop (0) servo pulses on the GPIO.    <pre> user_gpio: 0-31.
pulsewidth: 0 (off), 500 (anti-clockwise) - 2500 (clockwise).
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_PULSEWIDTH or PI_NOT_PERMITTED.</p>  <p>The selected pulsewidth will continue to be transmitted until changed by a subsequent call to set_servo_pulsewidth.</p>  <p>The pulsewidths supported by servos varies and should probably be determined by experiment. A value of 1500 should always be safe and represents the mid-point of rotation.</p>  <p>You can DAMAGE a servo if you command it to move beyond its limits.</p>  <p>OTHER UPDATE RATES:</p>  <p>This function updates servos at 50Hz. If you wish to use a different update frequency you will have to use the PWM functions.</p>    <pre>Update Rate (Hz)     50   100  200  400  500
1E6/Hz            20000 10000 5000 2500 2000
    </pre>  <p>Firstly set the desired PWM frequency using <b>set_PWM_frequency</b>.</p>  <p>Then set the PWM range using <b>set_PWM_range</b> to 1E6/Hz. Doing this allows you to use units of microseconds when setting the servo pulsewidth.</p>  <p>E.g. If you want to update a servo connected to GPIO 25 at 400Hz</p>    <pre>set_PWM_frequency(25, 400);
set_PWM_range(25, 2500);
    </pre>  <p>Thereafter use the <b>set_PWM_dutycycle</b> function to move the servo, e.g. set_PWM_dutycycle(25, 1500) will set a 1500 us pulse.</p>  </dd> 
<dt><b>int get_servo_pulsewidth(unsigned user_gpio)</b></dt> 
 
 
<dd>Return the servo pulsewidth in use on a GPIO.    <pre>user_gpio: 0-31.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO or PI_NOT_SERVO_GPIO.</p>  </dd> 
<dt><b>int notify_open(void)</b></dt> 
 
 
<dd>Get a free notification handle.  <p>Returns a handle greater than or equal to zero if OK, otherwise PI_NO_HANDLE.</p>  <p>A notification is a method for being notified of GPIO state changes via a pipe.</p>  <p>Pipes are only accessible from the local machine so this function serves no purpose if you are using the library from a remote machine. The in-built (socket) notifications provided by <b>callback</b> should be used instead.</p>  <p>Notifications for handle x will be available at the pipe named /dev/pigpiox (where x is the handle number). E.g. if the function returns 15 then the notifications must be read from /dev/pigpio15.</p>  </dd> 
<dt><b>int notify_begin(unsigned handle, uint32_t bits)</b></dt> 
 
 
<dd>Start notifications on a previously opened handle.    <pre>handle: 0-31 (as returned by <b>notify_open</b>)
  bits: a mask indicating the GPIO to be notified.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  <p>The notification sends state changes for each GPIO whose corresponding bit in bits is set.</p>  <p>Each notification occupies 12 bytes in the fifo as follows:</p>    <pre>typedef struct
{
   uint16_t seqno;
   uint16_t flags;
   uint32_t tick;
   uint32_t level;
} gpioReport_t;
    </pre>  <p>seqno: starts at 0 each time the handle is opened and then increments by one for each report.</p>  <p>flags: two flags are defined, PI_NTFY_FLAGS_WDOG and PI_NTFY_FLAGS_ALIVE.</p>  <p>PI_NTFY_FLAGS_WDOG, if bit 5 is set then bits 0-4 of the flags indicate a GPIO which has had a watchdog timeout.</p>  <p>PI_NTFY_FLAGS_ALIVE, if bit 6 is set this indicates a keep alive signal on the pipe/socket and is sent once a minute in the absence of other notification activity.</p>  <p>tick: the number of microseconds since system boot. It wraps around after 1h12m.</p>  <p>level: indicates the level of each GPIO. If bit 1&lt;&lt;x is set then GPIO x is high.</p>  </dd> 
<dt><b>int notify_pause(unsigned handle)</b></dt> 
 
 
<dd>Pause notifications on a previously opened handle.    <pre>handle: 0-31 (as returned by <b>notify_open</b>)
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  <p>Notifications for the handle are suspended until <b>notify_begin</b> is called again.</p>  </dd> 
<dt><b>int notify_close(unsigned handle)</b></dt> 
 
 
<dd>Stop notifications on a previously opened handle and release the handle for reuse.    <pre>handle: 0-31 (as returned by <b>notify_open</b>)
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  </dd> 
<dt><b>int set_watchdog(unsigned user_gpio, unsigned timeout)</b></dt> 
 
 
<dd>Sets a watchdog for a GPIO.    <pre>user_gpio: 0-31.
  timeout: 0-60000.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO or PI_BAD_WDOG_TIMEOUT.</p>  <p>The watchdog is nominally in milliseconds.</p>  <p>Only one watchdog may be registered per GPIO.</p>  <p>The watchdog may be cancelled by setting timeout to 0.</p>  <p>Once a watchdog has been started callbacks for the GPIO will be triggered every timeout interval after the last GPIO activity.</p>  <p>The callback will receive the special level PI_TIMEOUT.</p>  </dd> 
<dt><b>int set_glitch_filter(unsigned user_gpio, unsigned steady)</b></dt> 
 
 
<dd>Sets a glitch filter on a GPIO.  <p>Level changes on the GPIO are not reported unless the level has been stable for at least <b>steady</b> microseconds. The level is then reported. Level changes of less than <b>steady</b> microseconds are ignored.</p>    <pre>user_gpio: 0-31
   steady: 0-300000
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, or PI_BAD_FILTER.</p>  <p>This filter affects the GPIO samples returned to callbacks set up with <b>callback</b>, <b>callback_ex</b> and <b>wait_for_edge</b>.</p>  <p>It does not affect levels read by <b>gpio_read</b>, <b>read_bank_1</b>, or <b>read_bank_2</b>. Each (stable) edge will be timestamped <b>steady</b> microseconds after it was first detected.</p>  </dd> 
<dt><b>int set_noise_filter(unsigned user_gpio, unsigned steady, unsigned active)</b></dt> 
 
 
<dd>Sets a noise filter on a GPIO.  <p>Level changes on the GPIO are ignored until a level which has been stable for <b>steady</b> microseconds is detected. Level changes on the GPIO are then reported for <b>active</b> microseconds after which the process repeats.</p>    <pre>user_gpio: 0-31
   steady: 0-300000
   active: 0-1000000
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, or PI_BAD_FILTER.</p>  <p>This filter affects the GPIO samples returned to callbacks set up with <b>callback</b>, <b>callback_ex</b> and <b>wait_for_edge</b>.</p>  <p>It does not affect levels read by <b>gpio_read</b>, <b>read_bank_1</b>, or <b>read_bank_2</b>.</p>  <p>Level changes before and after the active period may be reported. Your software must be designed to cope with such reports.</p>  </dd> 
<dt><b>uint32_t read_bank_1(void)</b></dt> 
 
 
<dd>Read the levels of the bank 1 GPIO (GPIO 0-31).  <p>The returned 32 bit integer has a bit set if the corresponding GPIO is logic 1. GPIO n has bit value (1&lt;&lt;n).</p>  </dd> 
<dt><b>uint32_t read_bank_2(void)</b></dt> 
 
 
<dd>Read the levels of the bank 2 GPIO (GPIO 32-53).  <p>The returned 32 bit integer has a bit set if the corresponding GPIO is logic 1. GPIO n has bit value (1&lt;&lt;(n-32)).</p>  </dd> 
<dt><b>int clear_bank_1(uint32_t bits)</b></dt> 
 
 
<dd>Clears GPIO 0-31 if the corresponding bit in bits is set.    <pre>bits: a bit mask with 1 set if the corresponding GPIO is
      to be cleared.
    </pre>  <p>Returns 0 if OK, otherwise PI_SOME_PERMITTED.</p>  <p>A status of PI_SOME_PERMITTED indicates that the user is not allowed to write to one or more of the GPIO.</p>  </dd> 
<dt><b>int clear_bank_2(uint32_t bits)</b></dt> 
 
 
<dd>Clears GPIO 32-53 if the corresponding bit (0-21) in bits is set.    <pre>bits: a bit mask with 1 set if the corresponding GPIO is
      to be cleared.
    </pre>  <p>Returns 0 if OK, otherwise PI_SOME_PERMITTED.</p>  <p>A status of PI_SOME_PERMITTED indicates that the user is not allowed to write to one or more of the GPIO.</p>  </dd> 
<dt><b>int set_bank_1(uint32_t bits)</b></dt> 
 
 
<dd>Sets GPIO 0-31 if the corresponding bit in bits is set.    <pre>bits: a bit mask with 1 set if the corresponding GPIO is
      to be set.
    </pre>  <p>Returns 0 if OK, otherwise PI_SOME_PERMITTED.</p>  <p>A status of PI_SOME_PERMITTED indicates that the user is not allowed to write to one or more of the GPIO.</p>  </dd> 
<dt><b>int set_bank_2(uint32_t bits)</b></dt> 
 
 
<dd>Sets GPIO 32-53 if the corresponding bit (0-21) in bits is set.    <pre>bits: a bit mask with 1 set if the corresponding GPIO is
      to be set.
    </pre>  <p>Returns 0 if OK, otherwise PI_SOME_PERMITTED.</p>  <p>A status of PI_SOME_PERMITTED indicates that the user is not allowed to write to one or more of the GPIO.</p>  </dd> 
<dt><b>int hardware_clock(unsigned gpio, unsigned clkfreq)</b></dt> 
 
 
<dd>Starts a hardware clock on a GPIO at the specified frequency. Frequencies above 30MHz are unlikely to work.    <pre>     gpio: see description
frequency: 0 (off) or 4689-250000000 (250M)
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
<dt><b>int hardware_PWM(unsigned gpio, unsigned PWMfreq, uint32_t PWMduty)</b></dt> 
 
 
<dd>Starts hardware PWM on a GPIO at the specified frequency and dutycycle. Frequencies above 30MHz are unlikely to work.  <p>NOTE: Any waveform started by <b>wave_send_once</b>, <b>wave_send_repeat</b>, or <b>wave_chain</b> will be cancelled.</p>  <p>This function is only valid if the pigpio main clock is PCM. The main clock defaults to PCM but may be overridden when the pigpio daemon is started (option -t).</p>    <pre>   gpio: see descripton
PWMfreq: 0 (off) or 1-125000000 (125M)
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
    </pre>  </dd> 
<dt><b>uint32_t get_current_tick(void)</b></dt> 
 
 
<dd>Gets the current system tick.  <p>Tick is the number of microseconds since system boot.</p>  <p>As tick is an unsigned 32 bit quantity it wraps around after 2**32 microseconds, which is approximately 1 hour 12 minutes.</p>    </dd> 
<dt><b>uint32_t get_hardware_revision(void)</b></dt> 
 
 
<dd>Get the Pi's hardware revision number.  <p>The hardware revision is the last few characters on the Revision line of /proc/cpuinfo.</p>  <p>If the hardware revision can not be found or is not a valid hexadecimal number the function returns 0.</p>  <p>The revision number can be used to determine the assignment of GPIO to pins (see <b>gpio</b>).</p>  <p>There are at least three types of board.</p>  <p>Type 1 boards have hardware revision numbers of 2 and 3.</p>  <p>Type 2 boards have hardware revision numbers of 4, 5, 6, and 15.</p>  <p>Type 3 boards have hardware revision numbers of 16 or greater.</p>  </dd> 
<dt><b>uint32_t get_pigpio_version(void)</b></dt> 
 
 
<dd>Returns the pigpio version.  </dd> 
<dt><b>int wave_clear(void)</b></dt> 
 
 
<dd>This function clears all waveforms and any data added by calls to the <b>wave_add_*</b> functions.  <p>Returns 0 if OK.</p>  </dd> 
<dt><b>int wave_add_new(void)</b></dt> 
 
 
<dd>This function starts a new empty waveform. You wouldn't normally need to call this function as it is automatically called after a waveform is created with the <b>wave_create</b> function.  <p>Returns 0 if OK.</p>  </dd> 
<dt><b>int wave_add_generic(unsigned numPulses, gpioPulse_t *pulses)</b></dt> 
 
 
<dd>This function adds a number of pulses to the current waveform.    <pre>numPulses: the number of pulses.
   pulses: an array of pulses.
    </pre>  <p>Returns the new total number of pulses in the current waveform if OK, otherwise PI_TOO_MANY_PULSES.</p>  <p>The pulses are interleaved in time order within the existing waveform (if any).</p>  <p>Merging allows the waveform to be built in parts, that is the settings for GPIO#1 can be added, and then GPIO#2 etc.</p>  <p>If the added waveform is intended to start after or within the existing waveform then the first pulse should consist solely of a delay.</p>  </dd> 
<dt><b>int wave_add_serial(unsigned user_gpio, unsigned baud, unsigned data_bits, unsigned stop_bits, unsigned offset, unsigned numBytes, char *str)</b></dt> 
 
 
<dd>This function adds a waveform representing serial data to the existing waveform (if any). The serial data starts offset microseconds from the start of the waveform.    <pre>user_gpio: 0-31.
     baud: 50-1000000
data_bits: number of data bits (1-32)
stop_bits: number of stop half bits (2-8)
   offset: &gt;=0
 numBytes: &gt;=1
      str: an array of chars.
    </pre>  <p>Returns the new total number of pulses in the current waveform if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_WAVE_BAUD, PI_BAD_DATABITS, PI_BAD_STOP_BITS, PI_TOO_MANY_CHARS, PI_BAD_SER_OFFSET, or PI_TOO_MANY_PULSES.</p>  <p>NOTES:</p>  <p>The serial data is formatted as one start bit, <b>data_bits</b> data bits, and <b>stop_bits</b>/2 stop bits.</p>  <p>It is legal to add serial data streams with different baud rates to the same waveform.</p>  <p><b>numBytes</b> is the number of bytes of data in str.</p>  <p>The bytes required for each character depend upon <b>data_bits</b>.</p>  <p>For <b>data_bits</b> 1-8 there will be one byte per character. <br/> For <b>data_bits</b> 9-16 there will be two bytes per character. <br/> For <b>data_bits</b> 17-32 there will be four bytes per character.</p>  </dd> 
<dt><b>int wave_create(void)</b></dt> 
 
 
<dd>This function creates a waveform from the data provided by the prior calls to the <b>wave_add_*</b> functions. Upon success a wave id greater than or equal to 0 is returned, otherwise PI_EMPTY_WAVEFORM, PI_TOO_MANY_CBS, PI_TOO_MANY_OOL, or PI_NO_WAVEFORM_ID.  <p>The data provided by the <b>wave_add_*</b> functions is consumed by this function.</p>  <p>As many waveforms may be created as there is space available. The wave id is passed to <b>wave_send_*</b> to specify the waveform to transmit.</p>  <p>Normal usage would be</p>  <p>Step 1. <b>wave_clear</b> to clear all waveforms and added data.</p>  <p>Step 2. <b>wave_add_*</b> calls to supply the waveform data.</p>  <p>Step 3. <b>wave_create</b> to create the waveform and get a unique id</p>  <p>Repeat steps 2 and 3 as needed.</p>  <p>Step 4. <b>wave_send_*</b> with the id of the waveform to transmit.</p>  <p>A waveform comprises one or more pulses. Each pulse consists of a <b>gpioPulse_t</b> structure.</p>    <pre>typedef struct
{
   uint32_t gpioOn;
   uint32_t gpioOff;
   uint32_t usDelay;
} gpioPulse_t;
    </pre>  <p>The fields specify</p>  <p>1) the GPIO to be switched on at the start of the pulse. <br/> 2) the GPIO to be switched off at the start of the pulse. <br/> 3) the delay in microseconds before the next pulse.</p>  <p>Any or all the fields can be zero. It doesn't make any sense to set all the fields to zero (the pulse will be ignored).</p>  <p>When a waveform is started each pulse is executed in order with the specified delay between the pulse and the next.</p>  <p>Returns the new waveform id if OK, otherwise PI_EMPTY_WAVEFORM, PI_NO_WAVEFORM_ID, PI_TOO_MANY_CBS, or PI_TOO_MANY_OOL.</p>  </dd> 
<dt><b>int wave_delete(unsigned wave_id)</b></dt> 
 
 
<dd>This function deletes the waveform with id wave_id.    <pre>wave_id: &gt;=0, as returned by <b>wave_create</b>.
    </pre>  <p>Wave ids are allocated in order, 0, 1, 2, etc.</p>  <p>The wave is flagged for deletion. The resources used by the wave will only be reused when either of the following apply.</p>  <p>- all waves with higher numbered wave ids have been deleted or have been flagged for deletion.</p>  <p>- a new wave is created which uses exactly the same resources as the current wave (see the C source for gpioWaveCreate for details).</p>  <p>Returns 0 if OK, otherwise PI_BAD_WAVE_ID.</p>  </dd> 
<dt><b>int wave_send_once(unsigned wave_id)</b></dt> 
 
 
<dd>This function transmits the waveform with id wave_id. The waveform is sent once.  <p>NOTE: Any hardware PWM started by <b>hardware_PWM</b> will be cancelled.</p>    <pre>wave_id: &gt;=0, as returned by <b>wave_create</b>.
    </pre>  <p>Returns the number of DMA control blocks in the waveform if OK, otherwise PI_BAD_WAVE_ID, or PI_BAD_WAVE_MODE.</p>  </dd> 
<dt><b>int wave_send_repeat(unsigned wave_id)</b></dt> 
 
 
<dd>This function transmits the waveform with id wave_id. The waveform cycles until cancelled (either by the sending of a new waveform or by <b>wave_tx_stop</b>).  <p>NOTE: Any hardware PWM started by <b>hardware_PWM</b> will be cancelled.</p>    <pre>wave_id: &gt;=0, as returned by <b>wave_create</b>.
    </pre>  <p>Returns the number of DMA control blocks in the waveform if OK, otherwise PI_BAD_WAVE_ID, or PI_BAD_WAVE_MODE.</p>  </dd> 
<dt><b>int wave_chain(char *buf, unsigned bufSize)</b></dt> 
 
 
<dd>This function transmits a chain of waveforms.  <p>NOTE: Any hardware PWM started by <b>hardware_PWM</b> will be cancelled.</p>  <p>The waves to be transmitted are specified by the contents of buf which contains an ordered list of <b>wave_id</b>s and optional command codes and related data.</p>    <pre>    buf: pointer to the wave_ids and optional command codes
bufSize: the number of bytes in buf
    </pre>  <p>Returns 0 if OK, otherwise PI_CHAIN_NESTING, PI_CHAIN_LOOP_CNT, PI_BAD_CHAIN_LOOP, PI_BAD_CHAIN_CMD, PI_CHAIN_COUNTER, PI_BAD_CHAIN_DELAY, PI_CHAIN_TOO_BIG, or PI_BAD_WAVE_ID.</p>  <p>Each wave is transmitted in the order specified. A wave may occur multiple times per chain.</p>  <p>A blocks of waves may be transmitted multiple times by using the loop commands. The block is bracketed by loop start and end commands. Loops may be nested.</p>  <p>Delays between waves may be added with the delay command.</p>  <p>The following command codes are supported:</p>  <p>Name Cmd &amp; Data Meaning <br/> Loop Start 255 0 Identify start of a wave block <br/> Loop Repeat 255 1 x y loop x + y*256 times <br/> Delay 255 2 x y delay x + y*256 microseconds <br/> Loop Forever 255 3 loop forever</p>  <p>If present Loop Forever must be the last entry in the chain.</p>  <p>The code is currently dimensioned to support a chain with roughly 600 entries and 20 loop counters.</p>  <p><b>Example</b></p>  <pre>#include &lt;stdio.h&gt;
#include &lt;pigpiod_if.h&gt;

#define WAVES 5
#define GPIO 4

int main(int argc, char *argv[])
{
   int i, wid[WAVES];

   if (pigpio_start(0, 0)&lt;0) return -1;

   set_mode(GPIO, PI_OUTPUT);

   for (i=0; i&lt;WAVES; i++)
   {
      wave_add_generic(2, (gpioPulse_t[])
         {{1&lt;&lt;GPIO, 0,        20},
          {0, 1&lt;&lt;GPIO, (i+1)*200}});

      wid[i] = wave_create();
   }

   wave_chain((char []) {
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

   while (wave_tx_busy()) time_sleep(0.1);

   for (i=0; i&lt;WAVES; i++) wave_delete(wid[i]);

   pigpio_stop();
}
    </pre>  </dd> 
<dt><b>int wave_tx_busy(void)</b></dt> 
 
 
<dd>This function checks to see if a waveform is currently being transmitted.  <p>Returns 1 if a waveform is currently being transmitted, otherwise 0.</p>  </dd> 
<dt><b>int wave_tx_stop(void)</b></dt> 
 
 
<dd>This function stops the transmission of the current waveform.  <p>Returns 0 if OK.</p>  <p>This function is intended to stop a waveform started with the repeat mode.</p>  </dd> 
<dt><b>int wave_get_micros(void)</b></dt> 
 
 
<dd>This function returns the length in microseconds of the current waveform.  </dd> 
<dt><b>int wave_get_high_micros(void)</b></dt> 
 
 
<dd>This function returns the length in microseconds of the longest waveform created since the pigpio daemon was started.  </dd> 
<dt><b>int wave_get_max_micros(void)</b></dt> 
 
 
<dd>This function returns the maximum possible size of a waveform in <br/> microseconds.  </dd> 
<dt><b>int wave_get_pulses(void)</b></dt> 
 
 
<dd>This function returns the length in pulses of the current waveform.  </dd> 
<dt><b>int wave_get_high_pulses(void)</b></dt> 
 
 
<dd>This function returns the length in pulses of the longest waveform created since the pigpio daemon was started.  </dd> 
<dt><b>int wave_get_max_pulses(void)</b></dt> 
 
 
<dd>This function returns the maximum possible size of a waveform in pulses.  </dd> 
<dt><b>int wave_get_cbs(void)</b></dt> 
 
 
<dd>This function returns the length in DMA control blocks of the current waveform.  </dd> 
<dt><b>int wave_get_high_cbs(void)</b></dt> 
 
 
<dd>This function returns the length in DMA control blocks of the longest waveform created since the pigpio daemon was started.  </dd> 
<dt><b>int wave_get_max_cbs(void)</b></dt> 
 
 
<dd>This function returns the maximum possible size of a waveform in DMA control blocks.  </dd> 
<dt><b>int gpio_trigger(unsigned user_gpio, unsigned pulseLen, unsigned level)</b></dt> 
 
 
<dd>This function sends a trigger pulse to a GPIO. The GPIO is set to level for pulseLen microseconds and then reset to not level.    <pre>user_gpio: 0-31.
 pulseLen: 1-100.
    level: 0,1.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_LEVEL, PI_BAD_PULSELEN, or PI_NOT_PERMITTED.</p>  </dd> 
<dt><b>int store_script(char *script)</b></dt> 
 
 
<dd>This function stores a script for later execution.  <p>See <b>http://abyz.me.uk/rpi/pigpio/pigs.html#Scripts</b> for details.</p>    <pre>script: the text of the script.
    </pre>  <p>The function returns a script id if the script is valid, otherwise PI_BAD_SCRIPT.</p>  </dd> 
<dt><b>int run_script(unsigned script_id, unsigned numPar, uint32_t *param)</b></dt> 
 
 
<dd>This function runs a stored script.    <pre>script_id: &gt;=0, as returned by <b>store_script</b>.
   numPar: 0-10, the number of parameters.
    param: an array of parameters.
    </pre>  <p>The function returns 0 if OK, otherwise PI_BAD_SCRIPT_ID, or PI_TOO_MANY_PARAM</p>  <p>param is an array of up to 10 parameters which may be referenced in the script as p0 to p9.</p>  </dd> 
<dt><b>int script_status(unsigned script_id, uint32_t *param)</b></dt> 
 
 
<dd>This function returns the run status of a stored script as well as the current values of parameters 0 to 9.    <pre>script_id: &gt;=0, as returned by <b>store_script</b>.
    param: an array to hold the returned 10 parameters.
    </pre>  <p>The function returns greater than or equal to 0 if OK, otherwise PI_BAD_SCRIPT_ID.</p>  <p>The run status may be</p>    <pre>PI_SCRIPT_INITING
PI_SCRIPT_HALTED
PI_SCRIPT_RUNNING
PI_SCRIPT_WAITING
PI_SCRIPT_FAILED
    </pre>  <p>The current value of script parameters 0 to 9 are returned in param.</p>  </dd> 
<dt><b>int stop_script(unsigned script_id)</b></dt> 
 
 
<dd>This function stops a running script.    <pre>script_id: &gt;=0, as returned by <b>store_script</b>.
    </pre>  <p>The function returns 0 if OK, otherwise PI_BAD_SCRIPT_ID.</p>  </dd> 
<dt><b>int delete_script(unsigned script_id)</b></dt> 
 
 
<dd>This function deletes a stored script.    <pre>script_id: &gt;=0, as returned by <b>store_script</b>.
    </pre>  <p>The function returns 0 if OK, otherwise PI_BAD_SCRIPT_ID.</p>  </dd> 
<dt><b>int bb_serial_read_open(unsigned user_gpio, unsigned baud, unsigned data_bits)</b></dt> 
 
 
<dd>This function opens a GPIO for bit bang reading of serial data.    <pre>user_gpio: 0-31.
     baud: 50-250000
data_bits: 1-32
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_WAVE_BAUD, or PI_GPIO_IN_USE.</p>  <p>The serial data is returned in a cyclic buffer and is read using bb_serial_read.</p>  <p>It is the caller's responsibility to read data from the cyclic buffer in a timely fashion.</p>  </dd> 
<dt><b>int bb_serial_read(unsigned user_gpio, void *buf, size_t bufSize)</b></dt> 
 
 
<dd>This function copies up to bufSize bytes of data read from the bit bang serial cyclic buffer to the buffer starting at buf.    <pre>user_gpio: 0-31, previously opened with <b>bb_serial_read_open</b>.
      buf: an array to receive the read bytes.
  bufSize: &gt;=0
    </pre>  <p>Returns the number of bytes copied if OK, otherwise PI_BAD_USER_GPIO or PI_NOT_SERIAL_GPIO.</p>  <p>The bytes returned for each character depend upon the number of data bits <b>data_bits</b> specified in the <b>bb_serial_read_open</b> command.</p>  <p>For <b>data_bits</b> 1-8 there will be one byte per character. <br/> For <b>data_bits</b> 9-16 there will be two bytes per character. <br/> For <b>data_bits</b> 17-32 there will be four bytes per character.</p>  </dd> 
<dt><b>int bb_serial_read_close(unsigned user_gpio)</b></dt> 
 
 
<dd>This function closes a GPIO for bit bang reading of serial data.    <pre>user_gpio: 0-31, previously opened with <b>bb_serial_read_open</b>.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, or PI_NOT_SERIAL_GPIO.</p>  </dd> 
<dt><b>int bb_serial_invert(unsigned user_gpio, unsigned invert)</b></dt> 
 
 
<dd>This function inverts serial logic for big bang serial reads.    <pre>user_gpio: 0-31, previously opened with <b>bb_serial_read_open</b>.
   invert: 0-1, 1 invert, 0 normal.
    </pre>  <p>Returns 0 if OK, otherwise PI_NOT_SERIAL_GPIO or PI_BAD_SER_INVERT.</p>  </dd> 
<dt><b>int i2c_open(unsigned i2c_bus, unsigned i2c_addr, unsigned i2c_flags)</b></dt> 
 
 
<dd>This returns a handle for the device at address i2c_addr on bus i2c_bus.    <pre>  i2c_bus: &gt;=0.
 i2c_addr: 0-0x7F.
i2c_flags: 0.
    </pre>  <p>No flags are currently defined. This parameter should be set to zero.</p>  <p>Physically buses 0 and 1 are available on the Pi. Higher numbered buses will be available if a kernel supported bus multiplexor is being used.</p>  <p>The GPIO used are given in the following table.</p>  <p> <br/> SDA SCL <br/> I2C 0 0 1 <br/> I2C 1 2 3</p>  <p>Returns a handle (&gt;=0) if OK, otherwise PI_BAD_I2C_BUS, PI_BAD_I2C_ADDR, PI_BAD_FLAGS, PI_NO_HANDLE, or PI_I2C_OPEN_FAILED.</p>  <p>For the SMBus commands the low level transactions are shown at the end of the function description. The following abbreviations are used.</p>    <pre>S     (1 bit) : Start bit
P     (1 bit) : Stop bit
Rd/Wr (1 bit) : Read/Write bit. Rd equals 1, Wr equals 0.
A, NA (1 bit) : Accept and not accept bit.
Addr  (7 bits): I2C 7 bit address.
Comm  (8 bits): Command byte, a data byte which often selects a register.
Data  (8 bits): A data byte.
Count (8 bits): A data byte containing the length of a block operation.

[..]: Data sent by the device.
    </pre>  </dd> 
<dt><b>int i2c_close(unsigned handle)</b></dt> 
 
 
<dd>This closes the I2C device associated with the handle.    <pre>handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  </dd> 
<dt><b>int i2c_write_quick(unsigned handle, unsigned bit)</b></dt> 
 
 
<dd>This sends a single bit (in the Rd/Wr bit) to the device associated with handle.    <pre>handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
   bit: 0-1, the value to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>  <p>Quick command. SMBus 2.0 5.5.1</p>  <pre>S Addr Rd/Wr [A] P
    </pre>  </dd> 
<dt><b>int i2c_write_byte(unsigned handle, unsigned bVal)</b></dt> 
 
 
<dd>This sends a single byte to the device associated with handle.    <pre>handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
  bVal: 0-0xFF, the value to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>  <p>Send byte. SMBus 2.0 5.5.2</p>  <pre>S Addr Wr [A] Data [A] P
    </pre>  </dd> 
<dt><b>int i2c_read_byte(unsigned handle)</b></dt> 
 
 
<dd>This reads a single byte from the device associated with handle.    <pre>handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
    </pre>  <p>Returns the byte read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, or PI_I2C_READ_FAILED.</p>  <p>Receive byte. SMBus 2.0 5.5.3</p>  <pre>S Addr Rd [A] [Data] NA P
    </pre>  </dd> 
<dt><b>int i2c_write_byte_data(unsigned handle, unsigned i2c_reg, unsigned bVal)</b></dt> 
 
 
<dd>This writes a single byte to the specified register of the device associated with handle.    <pre> handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to write.
   bVal: 0-0xFF, the value to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>  <p>Write byte. SMBus 2.0 5.5.4</p>  <pre>S Addr Wr [A] Comm [A] Data [A] P
    </pre>  </dd> 
<dt><b>int i2c_write_word_data(unsigned handle, unsigned i2c_reg, unsigned wVal)</b></dt> 
 
 
<dd>This writes a single 16 bit word to the specified register of the device associated with handle.    <pre> handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to write.
   wVal: 0-0xFFFF, the value to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>  <p>Write word. SMBus 2.0 5.5.4</p>  <pre>S Addr Wr [A] Comm [A] DataLow [A] DataHigh [A] P
    </pre>  </dd> 
<dt><b>int i2c_read_byte_data(unsigned handle, unsigned i2c_reg)</b></dt> 
 
 
<dd>This reads a single byte from the specified register of the device associated with handle.    <pre> handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to read.
    </pre>  <p>Returns the byte read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>  <p>Read byte. SMBus 2.0 5.5.5</p>  <pre>S Addr Wr [A] Comm [A] S Addr Rd [A] [Data] NA P
    </pre>  </dd> 
<dt><b>int i2c_read_word_data(unsigned handle, unsigned i2c_reg)</b></dt> 
 
 
<dd>This reads a single 16 bit word from the specified register of the device associated with handle.    <pre> handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to read.
    </pre>  <p>Returns the word read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>  <p>Read word. SMBus 2.0 5.5.5</p>  <pre>S Addr Wr [A] Comm [A] S Addr Rd [A] [DataLow] A [DataHigh] NA P
    </pre>  </dd> 
<dt><b>int i2c_process_call(unsigned handle, unsigned i2c_reg, unsigned wVal)</b></dt> 
 
 
<dd>This writes 16 bits of data to the specified register of the device associated with handle and and reads 16 bits of data in return.    <pre> handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to write/read.
   wVal: 0-0xFFFF, the value to write.
    </pre>  <p>Returns the word read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>  <p>Process call. SMBus 2.0 5.5.6</p>  <pre>S Addr Wr [A] Comm [A] DataLow [A] DataHigh [A]
   S Addr Rd [A] [DataLow] A [DataHigh] NA P
    </pre>  </dd> 
<dt><b>int i2c_write_block_data(unsigned handle, unsigned i2c_reg, char *buf, unsigned count)</b></dt> 
 
 
<dd>This writes up to 32 bytes to the specified register of the device associated with handle.    <pre> handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to write.
    buf: an array with the data to send.
  count: 1-32, the number of bytes to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>  <p>Block write. SMBus 2.0 5.5.7</p>  <pre>S Addr Wr [A] Comm [A] Count [A] Data [A] Data [A] ... [A] Data [A] P
    </pre>  </dd> 
<dt><b>int i2c_read_block_data(unsigned handle, unsigned i2c_reg, char *buf)</b></dt> 
 
 
<dd>This reads a block of up to 32 bytes from the specified register of the device associated with handle.    <pre> handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to read.
    buf: an array to receive the read data.
    </pre>  <p>The amount of returned data is set by the device.</p>  <p>Returns the number of bytes read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>  <p>Block read. SMBus 2.0 5.5.7</p>  <pre>S Addr Wr [A] Comm [A]
   S Addr Rd [A] [Count] A [Data] A [Data] A ... A [Data] NA P
    </pre>  </dd> 
<dt><b>int i2c_block_process_call(unsigned handle, unsigned i2c_reg, char *buf, unsigned count)</b></dt> 
 
 
<dd>This writes data bytes to the specified register of the device associated with handle and reads a device specified number of bytes of data in return.    <pre> handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to write/read.
    buf: an array with the data to send and to receive the read data.
  count: 1-32, the number of bytes to write.
    </pre>    <p>Returns the number of bytes read (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>  <p>The smbus 2.0 documentation states that a minimum of 1 byte may be sent and a minimum of 1 byte may be received. The total number of bytes sent/received must be 32 or less.</p>  <p>Block write-block read. SMBus 2.0 5.5.8</p>  <pre>S Addr Wr [A] Comm [A] Count [A] Data [A] ...
   S Addr Rd [A] [Count] A [Data] ... A P
    </pre>  </dd> 
<dt><b>int i2c_read_i2c_block_data(unsigned handle, unsigned i2c_reg, char *buf, unsigned count)</b></dt> 
 
 
<dd>This reads count bytes from the specified register of the device associated with handle . The count may be 1-32.    <pre> handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to read.
    buf: an array to receive the read data.
  count: 1-32, the number of bytes to read.
    </pre>  <p>Returns the number of bytes read (&gt;0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>    <pre>S Addr Wr [A] Comm [A]
   S Addr Rd [A] [Data] A [Data] A ... A [Data] NA P
    </pre>  </dd> 
<dt><b>int i2c_write_i2c_block_data(unsigned handle, unsigned i2c_reg, char *buf, unsigned count)</b></dt> 
 
 
<dd>This writes 1 to 32 bytes to the specified register of the device associated with handle.    <pre> handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
i2c_reg: 0-255, the register to write.
    buf: the data to write.
  count: 1-32, the number of bytes to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>    <pre>S Addr Wr [A] Comm [A] Data [A] Data [A] ... [A] Data [A] P
    </pre>  </dd> 
<dt><b>int i2c_read_device(unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This reads count bytes from the raw device into buf.    <pre>handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
   buf: an array to receive the read data bytes.
 count: &gt;0, the number of bytes to read.
    </pre>  <p>Returns count (&gt;0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_READ_FAILED.</p>  </dd> 
<dt><b>int i2c_write_device(unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This writes count bytes from buf to the raw device.    <pre>handle: &gt;=0, as returned by a call to <b>i2c_open</b>.
   buf: an array containing the data bytes to write.
 count: &gt;0, the number of bytes to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_I2C_WRITE_FAILED.</p>  </dd> 
<dt><b>int i2c_zip(unsigned handle, char *inBuf, unsigned inLen, char *outBuf, unsigned outLen)</b></dt> 
 
 
<dd>This function executes a sequence of I2C operations. The operations to be performed are specified by the contents of inBuf which contains the concatenated command codes and associated data.    <pre>handle: &gt;=0, as returned by a call to <b>i2cOpen</b>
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
<dt><b>int bb_i2c_open(unsigned SDA, unsigned SCL, unsigned baud)</b></dt> 
 
 
<dd>This function selects a pair of GPIO for bit banging I2C at a specified baud rate.  <p>Bit banging I2C allows for certain operations which are not possible with the standard I2C driver.</p>  <p>o baud rates as low as 50 <br/> o repeated starts <br/> o clock stretching <br/> o I2C on any pair of spare GPIO</p>    <pre> SDA: 0-31
 SCL: 0-31
baud: 50-500000
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, PI_BAD_I2C_BAUD, or PI_GPIO_IN_USE.</p>  <p>NOTE:</p>  <p>The GPIO used for SDA and SCL must have pull-ups to 3V3 connected. As a guide the hardware pull-ups on pins 3 and 5 are 1k8 in value.</p>  </dd> 
<dt><b>int bb_i2c_close(unsigned SDA)</b></dt> 
 
 
<dd>This function stops bit banging I2C on a pair of GPIO previously opened with <b>bb_i2c_open</b>.    <pre>SDA: 0-31, the SDA GPIO used in a prior call to <b>bb_i2c_open</b>
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_USER_GPIO, or PI_NOT_I2C_GPIO.</p>  </dd> 
<dt><b>int bb_i2c_zip(unsigned SDA, char *inBuf, unsigned inLen, char *outBuf, unsigned outLen)</b></dt> 
 
 
<dd>This function executes a sequence of bit banged I2C operations. The operations to be performed are specified by the contents of inBuf which contains the concatenated command codes and associated data.    <pre>   SDA: 0-31 (as used in a prior call to <b>bb_i2c_open</b>)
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
<dt><b>int spi_open(unsigned spi_channel, unsigned baud, unsigned spi_flags)</b></dt> 
 
 
<dd>This function returns a handle for the SPI device on the channel. Data will be transferred at baud bits per second. The flags may be used to modify the default behaviour of 4-wire operation, mode 0, active low chip select.  <p>The Pi has two SPI peripherals: main and auxiliary.</p>  <p>The main SPI has two chip selects (channels), the auxiliary has three.</p>  <p>The auxiliary SPI is available on all models but the A and B.</p>  <p>The GPIO used are given in the following table.</p>  <p> <br/> MISO MOSI SCLK CE0 CE1 CE2 <br/> Main SPI 9 10 11 8 7 - <br/> Aux SPI 19 20 21 18 17 16</p>    <pre>spi_channel: 0-1 (0-2 for the auxiliary SPI).
       baud: 32K-125M (values above 30M are unlikely to work).
  spi_flags: see below.
    </pre>  <p>Returns a handle (&gt;=0) if OK, otherwise PI_BAD_SPI_CHANNEL, PI_BAD_SPI_SPEED, PI_BAD_FLAGS, PI_NO_AUX_SPI, or PI_SPI_OPEN_FAILED.</p>  <p>spi_flags consists of the least significant 22 bits.</p>    <pre>21 20 19 18 17 16 15 14 13 12 11 10  9  8  7  6  5  4  3  2  1  0
 b  b  b  b  b  b  R  T  n  n  n  n  W  A u2 u1 u0 p2 p1 p0  m  m
    </pre>  <p>mm defines the SPI mode.</p>  <p>Warning: modes 1 and 3 do not appear to work on the auxiliary SPI.</p>    <pre>Mode POL PHA
 0    0   0
 1    0   1
 2    1   0
 3    1   1
    </pre>  <p>px is 0 if CEx is active low (default) and 1 for active high.</p>  <p>ux is 0 if the CEx GPIO is reserved for SPI (default) and 1 otherwise.</p>  <p>A is 0 for the main SPI, 1 for the auxiliary SPI.</p>  <p>W is 0 if the device is not 3-wire, 1 if the device is 3-wire. Main SPI only.</p>  <p>nnnn defines the number of bytes (0-15) to write before switching the MOSI line to MISO to read data. This field is ignored if W is not set. Main SPI only.</p>  <p>T is 1 if the least significant bit is transmitted on MOSI first, the default (0) shifts the most significant bit out first. Auxiliary SPI only.</p>  <p>R is 1 if the least significant bit is received on MISO first, the default (0) receives the most significant bit first. Auxiliary SPI only.</p>  <p>bbbbbb defines the word size in bits (0-32). The default (0) sets 8 bits per word. Auxiliary SPI only.</p>  <p>The <b>spi_read</b>, <b>spi_write</b>, and <b>spi_xfer</b> functions transfer data packed into 1, 2, or 4 bytes according to the word size in bits.</p>  <p>For bits 1-8 there will be one byte per word. <br/> For bits 9-16 there will be two bytes per word. <br/> For bits 17-32 there will be four bytes per word.</p>  <p>Multi-byte transfers are made in least significant byte first order.</p>  <p>E.g. to transfer 32 11-bit words buf should contain 64 bytes and count should be 64.</p>  <p>E.g. to transfer the 14 bit value 0x1ABC send the bytes 0xBC followed by 0x1A.</p>  <p>The other bits in flags should be set to zero.</p>  </dd> 
<dt><b>int spi_close(unsigned handle)</b></dt> 
 
 
<dd>This functions closes the SPI device identified by the handle.    <pre>handle: &gt;=0, as returned by a call to <b>spi_open</b>.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  </dd> 
<dt><b>int spi_read(unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This function reads count bytes of data from the SPI device associated with the handle.    <pre>handle: &gt;=0, as returned by a call to <b>spi_open</b>.
   buf: an array to receive the read data bytes.
 count: the number of bytes to read.
    </pre>  <p>Returns the number of bytes transferred if OK, otherwise PI_BAD_HANDLE, PI_BAD_SPI_COUNT, or PI_SPI_XFER_FAILED.</p>  </dd> 
<dt><b>int spi_write(unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This function writes count bytes of data from buf to the SPI device associated with the handle.    <pre>handle: &gt;=0, as returned by a call to <b>spi_open</b>.
   buf: the data bytes to write.
 count: the number of bytes to write.
    </pre>  <p>Returns the number of bytes transferred if OK, otherwise PI_BAD_HANDLE, PI_BAD_SPI_COUNT, or PI_SPI_XFER_FAILED.</p>  </dd> 
<dt><b>int spi_xfer(unsigned handle, char *txBuf, char *rxBuf, unsigned count)</b></dt> 
 
 
<dd>This function transfers count bytes of data from txBuf to the SPI device associated with the handle. Simultaneously count bytes of data are read from the device and placed in rxBuf.    <pre>handle: &gt;=0, as returned by a call to <b>spi_open</b>.
 txBuf: the data bytes to write.
 rxBuf: the received data bytes.
 count: the number of bytes to transfer.
    </pre>  <p>Returns the number of bytes transferred if OK, otherwise PI_BAD_HANDLE, PI_BAD_SPI_COUNT, or PI_SPI_XFER_FAILED.</p>  </dd> 
<dt><b>int serial_open(char *ser_tty, unsigned baud, unsigned ser_flags)</b></dt> 
 
 
<dd>This function opens a serial device at a specified baud rate with specified flags. The device name must start with /dev/tty or /dev/serial.    <pre>  ser_tty: the serial device to open.
     baud: the baud rate in bits per second, see below.
ser_flags: 0.
    </pre>  <p>Returns a handle (&gt;=0) if OK, otherwise PI_NO_HANDLE, or PI_SER_OPEN_FAILED.</p>  <p>The baud rate must be one of 50, 75, 110, 134, 150, 200, 300, 600, 1200, 1800, 2400, 4800, 9600, 19200, 38400, 57600, 115200, or 230400.</p>  <p>No flags are currently defined. This parameter should be set to zero.</p>  </dd> 
<dt><b>int serial_close(unsigned handle)</b></dt> 
 
 
<dd>This function closes the serial device associated with handle.    <pre>handle: &gt;=0, as returned by a call to <b>serial_open</b>.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE.</p>  </dd> 
<dt><b>int serial_write_byte(unsigned handle, unsigned bVal)</b></dt> 
 
 
<dd>This function writes bVal to the serial port associated with handle.    <pre>handle: &gt;=0, as returned by a call to <b>serial_open</b>.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_SER_WRITE_FAILED.</p>  </dd> 
<dt><b>int serial_read_byte(unsigned handle)</b></dt> 
 
 
<dd>This function reads a byte from the serial port associated with handle.    <pre>handle: &gt;=0, as returned by a call to <b>serial_open</b>.
    </pre>  <p>Returns the read byte (&gt;=0) if OK, otherwise PI_BAD_HANDLE, PI_SER_READ_NO_DATA, or PI_SER_READ_FAILED.</p>  <p>If no data is ready PI_SER_READ_NO_DATA is returned.</p>  </dd> 
<dt><b>int serial_write(unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This function writes count bytes from buf to the the serial port associated with handle.    <pre>handle: &gt;=0, as returned by a call to <b>serial_open</b>.
   buf: the array of bytes to write.
 count: the number of bytes to write.
    </pre>  <p>Returns 0 if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, or PI_SER_WRITE_FAILED.</p>  </dd> 
<dt><b>int serial_read(unsigned handle, char *buf, unsigned count)</b></dt> 
 
 
<dd>This function reads up to count bytes from the the serial port associated with handle and writes them to buf.    <pre>handle: &gt;=0, as returned by a call to <b>serial_open</b>.
   buf: an array to receive the read data.
 count: the maximum number of bytes to read.
    </pre>  <p>Returns the number of bytes read (&gt;0) if OK, otherwise PI_BAD_HANDLE, PI_BAD_PARAM, PI_SER_READ_NO_DATA, or PI_SER_WRITE_FAILED.</p>  <p>If no data is ready zero is returned.</p>  </dd> 
<dt><b>int serial_data_available(unsigned handle)</b></dt> 
 
 
<dd>Returns the number of bytes available to be read from the device associated with handle.    <pre>handle: &gt;=0, as returned by a call to <b>serial_open</b>.
    </pre>  <p>Returns the number of bytes of data available (&gt;=0) if OK, otherwise PI_BAD_HANDLE.</p>  </dd> 
<dt><b>int custom_1(unsigned arg1, unsigned arg2, char *argx, unsigned argc)</b></dt> 
 
 
<dd>This function is available for user customisation.  <p>It returns a single integer value.</p>    <pre>arg1: &gt;=0
arg2: &gt;=0
argx: extra (byte) arguments
argc: number of extra arguments
    </pre>  <p>Returns &gt;= 0 if OK, less than 0 indicates a user defined error.</p>  </dd> 
<dt><b>int custom_2(unsigned arg1, char *argx, unsigned argc, char *retBuf, unsigned retMax)</b></dt> 
 
 
<dd>This function is available for user customisation.  <p>It differs from custom_1 in that it returns an array of bytes rather than just an integer.</p>  <p>The return value is an integer indicating the number of returned bytes.</p>  <pre>  arg1: &gt;=0
  argc: extra (byte) arguments
 count: number of extra arguments
retBuf: buffer for returned data
retMax: maximum number of bytes to return
    </pre>  <p>Returns &gt;= 0 if OK, less than 0 indicates a user defined error.</p>  <p>Note, the number of returned bytes will be retMax or less.</p>  </dd> 
<dt><b>int callback(unsigned user_gpio, unsigned edge, CBFunc_t f)</b></dt> 
 
 
<dd>This function initialises a new callback.    <pre>user_gpio: 0-31.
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
    </pre>  </dd> 
<dt><b>int callback_ex(unsigned user_gpio, unsigned edge, CBFuncEx_t f, void *userdata)</b></dt> 
 
 
<dd>This function initialises a new callback.    <pre>user_gpio: 0-31.
     edge: RISING_EDGE, FALLING_EDGE, or EITHER_EDGE.
        f: the callback function.
 userdata: a pointer to arbitrary user data.
    </pre>  <p>The function returns a callback id if OK, otherwise pigif_bad_malloc, pigif_duplicate_callback, or pigif_bad_callback.</p>  <p>The callback is called with the GPIO, edge, tick, and user, whenever the GPIO has the identified edge.</p>    <pre>Parameter   Value    Meaning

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
<dt><b>int wait_for_edge(unsigned user_gpio, unsigned edge, double timeout)</b></dt> 
 
 
<dd>This function waits for edge on the GPIO for up to timeout seconds.    <pre>user_gpio: 0-31.
     edge: RISING_EDGE, FALLING_EDGE, or EITHER_EDGE.
  timeout: &gt;=0.
    </pre>  <p>The function returns 1 if the edge occurred, otherwise 0.</p>  <p>The function returns when the edge occurs or after the timeout.</p> </dd>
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
<dt><b>*buf</b></dt> 
<dd>A buffer to hold data being sent or being received.    </dd> 
<dt><b>bufSize</b></dt> 
<dd>The size in bytes of a buffer.      </dd> 
<dt><b>bVal</b>: 0-255 (Hex 0x0-0xFF, Octal 0-0377)</dt> 
<dd>An 8-bit byte value.    </dd> 
<dt><b>callback_id</b></dt> 
<dd>A &gt;=0, as returned by a call to <b>callback</b> or <b>callback_ex</b>. This is passed to <b>callback_cancel</b> to cancel the callback.    </dd> 
<dt><b>CBFunc_t</b></dt> 
<dd>  <pre>typedef void (*CBFunc_t)
   (unsigned user_gpio, unsigned level, uint32_t tick);
    </pre>    </dd> 
<dt><b>CBFuncEx_t</b></dt> 
<dd>  <pre>typedef void (*CBFuncEx_t)
   (unsigned user_gpio, unsigned level, uint32_t tick, void * user);
    </pre>    </dd> 
<dt><b>char</b></dt> 
<dd>A single character, an 8 bit quantity able to store 0-255.    </dd> 
<dt><b>clkfreq</b>: 4689-250000000 (250M)</dt> 
<dd>The hardware clock frequency.    </dd> 
<dt><b>count</b></dt> 
<dd>The number of bytes to be transferred in an I2C, SPI, or Serial command.    </dd> 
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
<dt><b>f</b></dt> 
<dd>A function.    </dd> 
<dt><b>frequency</b>: &gt;=0</dt> 
<dd>The number of times a GPIO is swiched on and off per second. This can be set per GPIO and may be as little as 5Hz or as much as 40KHz. The GPIO will be on for a proportion of the time as defined by its dutycycle.      </dd> 
<dt><b>gpio</b></dt> 
<dd>A Broadcom numbered GPIO, in the range 0-53.  <p>There are 54 General Purpose Input Outputs (GPIO) named gpio0 through gpio53.</p>  <p>They are split into two banks. Bank 1 consists of gpio0 through gpio31. Bank 2 consists of gpio32 through gpio53.</p>  <p>All the GPIO which are safe for the user to read and write are in bank 1. Not all GPIO in bank 1 are safe though. Type 1 boards have 17 safe GPIO. Type 2 boards have 21. Type 3 boards have 26.</p>  <p>See <b>get_hardware_revision</b>.</p>  <p>The user GPIO are marked with an X in the following table.</p>    <pre>          0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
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
<dd>A number referencing an object opened by one of <b>i2c_open</b>, <b>notify_open</b>, <b>serial_open</b>, and <b>spi_open</b>.    </dd> 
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
<dt><b>mode</b>: 0-7</dt> 
<dd>The operational mode of a GPIO, normally INPUT or OUTPUT.    <pre>PI_INPUT 0
PI_OUTPUT 1
PI_ALT0 4
PI_ALT1 5
PI_ALT2 6
PI_ALT3 7
PI_ALT4 3
PI_ALT5 2
    </pre>    </dd> 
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
<dt><b>*param</b></dt> 
<dd>An array of script parameters.    </dd> 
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
<dt><b>PWMfreq</b>: 1-125000000 (125M)</dt> 
<dd>The hardware PWM frequency.    <pre>#define PI_HW_PWM_MIN_FREQ 1
#define PI_HW_PWM_MAX_FREQ 125000000
    </pre>    </dd> 
<dt><b>range</b>: 25-40000</dt> 
<dd>The permissible dutycycle values are 0-range.  <pre>PI_MIN_DUTYCYCLE_RANGE 25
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
<dt><b>*script</b></dt> 
<dd>A pointer to the text of a script.    </dd> 
<dt><b>script_id</b></dt> 
<dd>An id of a stored script as returned by <b>store_script</b>.    </dd> 
<dt><b>SDA</b></dt> 
<dd>The user GPIO to use for data when bit banging I2C.    </dd> 
<dt><b>seconds</b></dt> 
<dd>The number of seconds.    </dd> 
<dt><b>ser_flags</b></dt> 
<dd>Flags which modify a serial open command. None are currently defined.    </dd> 
<dt><b>*ser_tty</b></dt> 
<dd>The name of a serial tty device, e.g. /dev/ttyAMA0, /dev/ttyUSB0, /dev/tty1.    </dd> 
<dt><b>size_t</b></dt> 
<dd>A standard type used to indicate the size of an object in bytes.    </dd> 
<dt><b>spi_channel</b></dt> 
<dd>A SPI channel, 0-2.    </dd> 
<dt><b>spi_flags</b></dt> 
<dd>See <b>spi_open</b>.    </dd> 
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
<dd>A GPIO watchdog timeout in milliseconds.  <pre>PI_MIN_WDOG_TIMEOUT 0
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
<dd>A pointer to arbitrary user data. This may be used to identify the instance.    </dd> 
<dt><b>void</b></dt> 
<dd>Denoting no parameter is required    </dd> 
<dt><b>wave_add_*</b></dt> 
<dd>One of <b>wave_add_new</b>, <b>wave_add_generic</b>, <b>wave_add_serial</b>.    </dd> 
<dt><b>wave_id</b></dt> 
<dd>A number representing a waveform created by <b>wave_create</b>.    </dd> 
<dt><b>wave_send_*</b></dt> 
<dd>One of <b>wave_send_once</b>, <b>wave_send_repeat</b>.    </dd> 
<dt><b>wVal</b>: 0-65535 (Hex 0x0-0xFFFF, Octal 0-0177777)</dt> 
<dd>A 16-bit word value.   </dd>
</dl> <h2>pigpiod_if Error Codes</h2>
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
} pigifError_t;

</pre>
 <h2>SEE ALSO</h2>
<p>pigpiod(1), pig2vcd(1), pigs(1), pigpio(3), pigpiod_if2(3)</p> <h2>AUTHOR</h2>
<p>joan@abyz.me.uk</p>
