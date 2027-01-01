---
title: "clock_prescale_get(3)"
name: "clock_prescale_get"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clock_prescale_get/"
description: "avr_power – <avr/power.h>: Power Reduction Management"
---

<p>avr_power – &lt;avr/power.h&gt;: Power Reduction Management</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define clock_prescale_get()</code></pre><h3>Functions</h3><pre><code>static void power_all_enable ()
static void power_all_disable ()
void clock_prescale_set (clock_div_t __x)</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;avr/power.h&gt;
</pre>
<p>Many AVRs contain a Power Reduction Register (PRR) or Registers (PRRx) that allow you to reduce power consumption by disabling or enabling various on-board peripherals as needed. Some devices have the XTAL Divide Control Register (XDIV) which offer similar functionality as System Clock Prescale Register (CLKPR).</p>

<p>There are many macros in this header file that provide an easy interface to enable or disable on-board peripherals to reduce power. See the table below.</p>

<p><b>Note</b></p>
<p>Not all AVR devices have a Power Reduction Register (for example the ATmega8). On those devices without a Power Reduction Register, the power reduction macros are not available..</p>
<p>Not all AVR devices contain the same peripherals (for example, the LCD interface), or they will be named differently (for example, USART and USART0). Please consult your device's datasheet, or the header file, to find out which macros are applicable to your device.</p>

<p>For device using the XTAL Divide Control Register (XDIV), when prescaler is used, Timer/Counter0 can only be used in asynchronous mode. Keep in mind that Timer/Counter0 source shall be less than ¼th of peripheral clock. Therefore, when using a typical 32.768 kHz crystal, one shall not scale the clock below 131.072 kHz.</p> <p> <br/> Power Macro Description power_aca_disable() Disable the Analog Comparator on PortApower_aca_enable() Enable the Analog Comparator on PortApower_adc_enable() Enable the Analog to Digital Converter modulepower_adc_disable() Disable the Analog to Digital Converter modulepower_adca_disable() Disable the Analog to Digital Converter module on PortApower_adca_enable() Enable the Analog to Digital Converter module on PortApower_evsys_disable() Disable the EVSYS modulepower_evsys_enable() Enable the EVSYS modulepower_hiresc_disable() Disable the HIRES module on PortCpower_hiresc_enable() Enable the HIRES module on PortCpower_lcd_enable() Enable the LCD modulepower_lcd_disable() Disable the LCD modulepower_pga_enable() Enable the Programmable Gain Amplifier modulepower_pga_disable() Disable the Programmable Gain Amplifier modulepower_pscr_enable() Enable the Reduced Power Stage Controller modulepower_pscr_disable() Disable the Reduced Power Stage Controller modulepower_psc0_enable() Enable the Power Stage Controller 0 modulepower_psc0_disable() Disable the Power Stage Controller 0 modulepower_psc1_enable() Enable the Power Stage Controller 1 modulepower_psc1_disable() Disable the Power Stage Controller 1 modulepower_psc2_enable() Enable the Power Stage Controller 2 modulepower_psc2_disable() Disable the Power Stage Controller 2 modulepower_ram0_enable() Enable the SRAM block 0power_ram0_disable() Disable the SRAM block 0power_ram1_enable() Enable the SRAM block 1power_ram1_disable() Disable the SRAM block 1power_ram2_enable() Enable the SRAM block 2power_ram2_disable() Disable the SRAM block 2power_ram3_enable() Enable the SRAM block 3power_ram3_disable() Disable the SRAM block 3power_rtc_disable() Disable the RTC modulepower_rtc_enable() Enable the RTC modulepower_spi_enable() Enable the Serial Peripheral Interface modulepower_spi_disable() Disable the Serial Peripheral Interface modulepower_spic_disable() Disable the SPI module on PortCpower_spic_enable() Enable the SPI module on PortCpower_spid_disable() Disable the SPI module on PortDpower_spid_enable() Enable the SPI module on PortDpower_tc0c_disable() Disable the TC0 module on PortCpower_tc0c_enable() Enable the TC0 module on PortCpower_tc0d_disable() Disable the TC0 module on PortDpower_tc0d_enable() Enable the TC0 module on PortDpower_tc0e_disable() Disable the TC0 module on PortEpower_tc0e_enable() Enable the TC0 module on PortEpower_tc0f_disable() Disable the TC0 module on PortFpower_tc0f_enable() Enable the TC0 module on PortFpower_tc1c_disable() Disable the TC1 module on PortCpower_tc1c_enable() Enable the TC1 module on PortCpower_twic_disable() Disable the Two Wire Interface module on PortCpower_twic_enable() Enable the Two Wire Interface module on PortCpower_twie_disable() Disable the Two Wire Interface module on PortEpower_twie_enable() Enable the Two Wire Interface module on PortEpower_timer0_enable() Enable the Timer 0 modulepower_timer0_disable() Disable the Timer 0 modulepower_timer1_enable() Enable the Timer 1 modulepower_timer1_disable() Disable the Timer 1 modulepower_timer2_enable() Enable the Timer 2 modulepower_timer2_disable() Disable the Timer 2 modulepower_timer3_enable() Enable the Timer 3 modulepower_timer3_disable() Disable the Timer 3 modulepower_timer4_enable() Enable the Timer 4 modulepower_timer4_disable() Disable the Timer 4 modulepower_timer5_enable() Enable the Timer 5 modulepower_timer5_disable() Disable the Timer 5 modulepower_twi_enable() Enable the Two Wire Interface modulepower_twi_disable() Disable the Two Wire Interface modulepower_usart_enable() Enable the USART modulepower_usart_disable() Disable the USART modulepower_usart0_enable() Enable the USART 0 modulepower_usart0_disable() Disable the USART 0 modulepower_usart1_enable() Enable the USART 1 modulepower_usart1_disable() Disable the USART 1 modulepower_usart2_enable() Enable the USART 2 modulepower_usart2_disable() Disable the USART 2 modulepower_usart3_enable() Enable the USART 3 modulepower_usart3_disable() Disable the USART 3 modulepower_usartc0_disable() Disable the USART0 module on PortCpower_usartc0_enable() Enable the USART0 module on PortCpower_usartd0_disable() Disable the USART0 module on PortDpower_usartd0_enable() Enable the USART0 module on PortDpower_usarte0_disable() Disable the USART0 module on PortEpower_usarte0_enable() Enable the USART0 module on PortEpower_usartf0_disable() Disable the USART0 module on PortFpower_usartf0_enable() Enable the USART0 module on PortFpower_usb_enable() Enable the USB modulepower_usb_disable() Disable the USB modulepower_usi_enable() Enable the Universal Serial Interface modulepower_usi_disable() Disable the Universal Serial Interface modulepower_vadc_enable() Enable the Voltage ADC modulepower_vadc_disable() Disable the Voltage ADC module<b>power_all_enable()</b><b> Enable all modules</b><b>power_all_disable()</b><b> Disable all modules</b></p>

<p>Some of the newer AVRs contain a System Clock Prescale Register (CLKPR) that allows you to decrease the system clock frequency and the power consumption when the need for processing power is low. On some earlier AVRs (ATmega103, ATmega64, ATmega128), similar functionality can be achieved through the XTAL Divide Control Register. Below are two macros and an enumerated type that can be used to interface to the Clock Prescale Register or XTAL Divide Control Register.</p>

<p><b>Note</b></p>
<p>Not all AVR devices have a clock prescaler. On those devices without a Clock Prescale Register or XTAL Divide Control Register, these macros are not available.</p>

<pre>typedef enum
{
    clock_div_1 = 0,
    clock_div_2 = 1,
    clock_div_4 = 2,
    clock_div_8 = 3,
    clock_div_16 = 4,
    clock_div_32 = 5,
    clock_div_64 = 6,
    clock_div_128 = 7,
    clock_div_256 = 8,
    clock_div_1_rc = 15, // ATmega128RFA1 only
} clock_div_t;</pre>
<p> <br/> Clock prescaler setting enumerations for device using System Clock Prescale Register.</p>

<pre>typedef enum
{
    clock_div_1 = 1,
    clock_div_2 = 2,
    clock_div_4 = 4,
    clock_div_8 = 8,
    clock_div_16 = 16,
    clock_div_32 = 32,
    clock_div_64 = 64,
    clock_div_128 = 128
} clock_div_t;</pre>
<p> <br/> Clock prescaler setting enumerations for device using XTAL Divide Control Register.</p> <h2>Macro Definition Documentation</h2> <h3>#define clock_prescale_get()</h3>
<p><b>Value:</b></p>
<pre>(clock_div_t)(CLKPR &amp; (uint8_t)((1&lt;&lt;CLKPS0)|(1&lt;&lt;CLKPS1)|(1&lt;&lt;CLKPS2)|(1&lt;&lt;CLKPS3)))</pre>

<p>Gets and returns the clock prescaler register setting. The return type is clock_div_t.</p>

<p><b>Note</b></p>
<p>For device with XTAL Divide Control Register (XDIV), return can actually range from 1 to 129. Care should be taken has the return value could differ from the typedef enum clock_div_t. This should only happen if clock_prescale_set was previously called with a value other than those defined by clock_div_t.</p> <h2>Function Documentation</h2> <h3>void clock_prescale_set (clock_div_t x)</h3>
<p>Set the clock prescaler register select bits, selecting a system clock division setting. This function is inlined, even if compiler optimizations are disabled.</p>

<p>The type of x is clock_div_t.</p>

<p><b>Note</b></p>
<p>For device with XTAL Divide Control Register (XDIV), x can actually range from 1 to 129. Thus, one does not need to use clock_div_t type as argument.</p> <h3>void power_all_disable () [inline], [static]</h3>
<p>Disable all modules.</p> <h3>void power_all_enable () [inline], [static]</h3>
<p>Enable all modules.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
