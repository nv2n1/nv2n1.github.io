---
title: "VisualBoyAdvance(1)"
name: "visualboyadvance"
section: "1"
letter: "v"
url: "/docs/linux/man/1-visualboyadvance/"
description: "VisualBoyAdvance – VisualBoyAdvance"
---

<p>VisualBoyAdvance – VisualBoyAdvance</p> <h2>DESCRIPTION</h2>
<p>VisualBoyAdvance [option ...] file</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-1</b>, <b>--video-1x</b></dt> 
<dd>1x</dd> 
<dt><b>-2</b>, <b>--video-2x</b></dt> 
<dd>2x</dd> 
<dt><b>-3</b>, <b>--video-3x</b></dt> 
<dd>3x</dd> 
<dt><b>-4</b>, <b>--video-4x</b></dt> 
<dd>4x</dd> 
<dt><b>-F</b>, <b>--fullscreen</b></dt> 
<dd>Full screen</dd> 
<dt><b>-G</b>, <b>--gdb</b>=<i>PROTOCOL</i></dt> 
<dd>GNU Remote Stub mode: tcp - use TCP at port 55555 tcp:PORT - use TCP at port PORT pipe - use pipe transport</dd> 
<dt><b>-N</b>, <b>--no-debug</b></dt> 
<dd>Don't parse debug information</dd> 
<dt><b>-S</b>, <b>--flash-size</b>=<i>SIZE</i></dt> 
<dd>Set the Flash size</dd> 
<dt><b>--flash-64k</b></dt> 
<dd>0 - 64K Flash</dd> 
<dt><b>--flash-128k</b></dt> 
<dd>1 - 128K Flash</dd> 
<dt><b>-T</b>, <b>--throttle</b>=<i>THROTTLE</i></dt> 
<dd>Set the desired throttle (5...1000)</dd> 
<dt><b>-Y</b>, <b>--yuv</b>=<i>TYPE</i></dt> 
<dd>Use YUV overlay for drawing: 0 - YV12 1 - UYVY 2 - YVYU 3 - YUY2 4 - IYUV</dd> 
<dt><b>-b</b>, <b>--bios</b>=<i>BIOS</i></dt> 
<dd>Use given bios file</dd> 
<dt><b>-c</b>, <b>--config</b>=<i>FILE</i></dt> 
<dd>Read the given configuration file</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enter debugger</dd> 
<dt><b>-f</b>, <b>--filter</b>=<i>FILTER</i></dt> 
<dd>Select filter:</dd> 
<dt><b>--filter-normal</b></dt> 
<dd>0 - normal mode</dd> 
<dt><b>--filter-tv-mode</b></dt> 
<dd>1 - TV Mode</dd> 
<dt><b>--filter-2xsai</b></dt> 
<dd>2 - 2xSaI</dd> 
<dt><b>--filter-super-2xsai</b></dt> 
<dd>3 - Super 2xSaI</dd> 
<dt><b>--filter-super-eagle</b></dt> 
<dd>4 - Super Eagle</dd> 
<dt><b>--filter-pixelate</b></dt> 
<dd>5 - Pixelate</dd> 
<dt><b>--filter-motion-blur</b></dt> 
<dd>6 - Motion Blur</dd> 
<dt><b>--filter-advmame</b></dt> 
<dd>7 - AdvanceMAME Scale2x</dd> 
<dt><b>--filter-simple2x</b></dt> 
<dd>8 - Simple2x</dd> 
<dt><b>--filter-bilinear</b></dt> 
<dd>9 - Bilinear</dd> 
<dt><b>--filter-bilinear</b>+</dt> 
<dd>10 - Bilinear Plus</dd> 
<dt><b>--filter-scanlines</b></dt> 
<dd>11 - Scanlines</dd> 
<dt><b>--filter-hq2x</b></dt> 
<dd>12 - hq2x</dd> 
<dt><b>--filter-lq2x</b></dt> 
<dd>13 - lq2x</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help</dd> 
<dt><b>-i</b>, <b>--ips</b>=<i>PATCH</i></dt> 
<dd>Apply given IPS patch</dd> 
<dt><b>-p</b>, <b>--profile</b>=<i>[HERTZ]</i></dt> 
<dd>Enable profiling</dd> 
<dt><b>-s</b>, <b>--frameskip</b>=<i>FRAMESKIP</i></dt> 
<dd>Set frame skip (0...9)</dd> 
<dt><b>-t</b>, <b>--save-type</b>=<i>TYPE</i></dt> 
<dd>Set the available save type</dd> 
<dt><b>--save-auto</b></dt> 
<dd>0 - Automatic (EEPROM, SRAM, FLASH)</dd> 
<dt><b>--save-eeprom</b></dt> 
<dd>1 - EEPROM</dd> 
<dt><b>--save-sram</b></dt> 
<dd>2 - SRAM</dd> 
<dt><b>--save-flash</b></dt> 
<dd>3 - FLASH</dd> 
<dt><b>--save-sensor</b></dt> 
<dd>4 - EEPROM+Sensor</dd> 
<dt><b>--save-none</b></dt> 
<dd>5 - NONE</dd> 
<dt><b>-v</b>, <b>--verbose</b>=<i>VERBOSE</i></dt> 
<dd>Set verbose logging (trace.log) 1 - SWI 2 - Unaligned memory access 4 - Illegal memory write 8 - Illegal memory read</dd> 
<dt>16 - DMA 0</dt> 
<dd>32 - DMA 1 64 - DMA 2</dd> 
<dt>128 - DMA 3</dt> 
<dd>256 - Undefined instruction 512 - AGBPrint messages</dd>
</dl> <h3>Long options only:</h3>
<dl> 
<dt><b>--agb-print</b></dt> 
<dd>Enable AGBPrint support</dd> 
<dt><b>--auto-frameskip</b></dt> 
<dd>Enable auto frameskipping</dd> 
<dt><b>--ifb-none</b></dt> 
<dd>No interframe blending</dd> 
<dt><b>--ifb-motion-blur</b></dt> 
<dd>Interframe motion blur</dd> 
<dt><b>--ifb-smart</b></dt> 
<dd>Smart interframe blending</dd> 
<dt><b>--no-agb-print</b></dt> 
<dd>Disable AGBPrint support</dd> 
<dt><b>--no-auto-frameskip</b></dt> 
<dd>Disable auto frameskipping</dd> 
<dt><b>--no-ips</b></dt> 
<dd>Do not apply IPS patch</dd> 
<dt><b>--no-mmx</b></dt> 
<dd>Disable MMX support</dd>
</dl>
<p><b>--no-pause-when-inactive</b> Don't pause when inactive</p>
<dl> 
<dt><b>--no-rtc</b></dt> 
<dd>Disable RTC support</dd> 
<dt><b>--no-show-speed</b></dt> 
<dd>Don't show emulation speed</dd> 
<dt><b>--no-throttle</b></dt> 
<dd>Disable thrrotle</dd> 
<dt><b>--pause-when-inactive</b></dt> 
<dd>Pause when inactive</dd> 
<dt><b>--rtc</b></dt> 
<dd>Enable RTC support</dd> 
<dt><b>--show-speed-normal</b></dt> 
<dd>Show emulation speed</dd> 
<dt><b>--show-speed-detailed</b></dt> 
<dd>Show detailed speed data</dd> 
<dt><b>-1</b>, <b>--video-1x</b></dt> 
<dd>1x</dd> 
<dt><b>-2</b>, <b>--video-2x</b></dt> 
<dd>2x</dd> 
<dt><b>-3</b>, <b>--video-3x</b></dt> 
<dd>3x</dd> 
<dt><b>-4</b>, <b>--video-4x</b></dt> 
<dd>4x</dd> 
<dt><b>-F</b>, <b>--fullscreen</b></dt> 
<dd>Full screen</dd> 
<dt><b>-G</b>, <b>--gdb</b>=<i>PROTOCOL</i></dt> 
<dd>GNU Remote Stub mode: tcp - use TCP at port 55555 tcp:PORT - use TCP at port PORT pipe - use pipe transport</dd> 
<dt><b>-N</b>, <b>--no-debug</b></dt> 
<dd>Don't parse debug information</dd> 
<dt><b>-S</b>, <b>--flash-size</b>=<i>SIZE</i></dt> 
<dd>Set the Flash size</dd> 
<dt><b>--flash-64k</b></dt> 
<dd>0 - 64K Flash</dd> 
<dt><b>--flash-128k</b></dt> 
<dd>1 - 128K Flash</dd> 
<dt><b>-T</b>, <b>--throttle</b>=<i>THROTTLE</i></dt> 
<dd>Set the desired throttle (5...1000)</dd> 
<dt><b>-Y</b>, <b>--yuv</b>=<i>TYPE</i></dt> 
<dd>Use YUV overlay for drawing: 0 - YV12 1 - UYVY 2 - YVYU 3 - YUY2 4 - IYUV</dd> 
<dt><b>-b</b>, <b>--bios</b>=<i>BIOS</i></dt> 
<dd>Use given bios file</dd> 
<dt><b>-c</b>, <b>--config</b>=<i>FILE</i></dt> 
<dd>Read the given configuration file</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enter debugger</dd> 
<dt><b>-f</b>, <b>--filter</b>=<i>FILTER</i></dt> 
<dd>Select filter:</dd> 
<dt><b>--filter-normal</b></dt> 
<dd>0 - normal mode</dd> 
<dt><b>--filter-tv-mode</b></dt> 
<dd>1 - TV Mode</dd> 
<dt><b>--filter-2xsai</b></dt> 
<dd>2 - 2xSaI</dd> 
<dt><b>--filter-super-2xsai</b></dt> 
<dd>3 - Super 2xSaI</dd> 
<dt><b>--filter-super-eagle</b></dt> 
<dd>4 - Super Eagle</dd> 
<dt><b>--filter-pixelate</b></dt> 
<dd>5 - Pixelate</dd> 
<dt><b>--filter-motion-blur</b></dt> 
<dd>6 - Motion Blur</dd> 
<dt><b>--filter-advmame</b></dt> 
<dd>7 - AdvanceMAME Scale2x</dd> 
<dt><b>--filter-simple2x</b></dt> 
<dd>8 - Simple2x</dd> 
<dt><b>--filter-bilinear</b></dt> 
<dd>9 - Bilinear</dd> 
<dt><b>--filter-bilinear</b>+</dt> 
<dd>10 - Bilinear Plus</dd> 
<dt><b>--filter-scanlines</b></dt> 
<dd>11 - Scanlines</dd> 
<dt><b>--filter-hq2x</b></dt> 
<dd>12 - hq2x</dd> 
<dt><b>--filter-lq2x</b></dt> 
<dd>13 - lq2x</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this help</dd> 
<dt><b>-i</b>, <b>--ips</b>=<i>PATCH</i></dt> 
<dd>Apply given IPS patch</dd> 
<dt><b>-p</b>, <b>--profile</b>=<i>[HERTZ]</i></dt> 
<dd>Enable profiling</dd> 
<dt><b>-s</b>, <b>--frameskip</b>=<i>FRAMESKIP</i></dt> 
<dd>Set frame skip (0...9)</dd> 
<dt><b>-t</b>, <b>--save-type</b>=<i>TYPE</i></dt> 
<dd>Set the available save type</dd> 
<dt><b>--save-auto</b></dt> 
<dd>0 - Automatic (EEPROM, SRAM, FLASH)</dd> 
<dt><b>--save-eeprom</b></dt> 
<dd>1 - EEPROM</dd> 
<dt><b>--save-sram</b></dt> 
<dd>2 - SRAM</dd> 
<dt><b>--save-flash</b></dt> 
<dd>3 - FLASH</dd> 
<dt><b>--save-sensor</b></dt> 
<dd>4 - EEPROM+Sensor</dd> 
<dt><b>--save-none</b></dt> 
<dd>5 - NONE</dd> 
<dt><b>-v</b>, <b>--verbose</b>=<i>VERBOSE</i></dt> 
<dd>Set verbose logging (trace.log) 1 - SWI 2 - Unaligned memory access 4 - Illegal memory write 8 - Illegal memory read</dd> 
<dt>16 - DMA 0</dt> 
<dd>32 - DMA 1 64 - DMA 2</dd> 
<dt>128 - DMA 3</dt> 
<dd>256 - Undefined instruction 512 - AGBPrint messages</dd>
</dl> <h3>Long options only:</h3>
<dl> 
<dt><b>--agb-print</b></dt> 
<dd>Enable AGBPrint support</dd> 
<dt><b>--auto-frameskip</b></dt> 
<dd>Enable auto frameskipping</dd> 
<dt><b>--ifb-none</b></dt> 
<dd>No interframe blending</dd> 
<dt><b>--ifb-motion-blur</b></dt> 
<dd>Interframe motion blur</dd> 
<dt><b>--ifb-smart</b></dt> 
<dd>Smart interframe blending</dd> 
<dt><b>--no-agb-print</b></dt> 
<dd>Disable AGBPrint support</dd> 
<dt><b>--no-auto-frameskip</b></dt> 
<dd>Disable auto frameskipping</dd> 
<dt><b>--no-ips</b></dt> 
<dd>Do not apply IPS patch</dd> 
<dt><b>--no-mmx</b></dt> 
<dd>Disable MMX support</dd>
</dl>
<p><b>--no-pause-when-inactive</b> Don't pause when inactive</p>
<dl> 
<dt><b>--no-rtc</b></dt> 
<dd>Disable RTC support</dd> 
<dt><b>--no-show-speed</b></dt> 
<dd>Don't show emulation speed</dd> 
<dt><b>--no-throttle</b></dt> 
<dd>Disable thrrotle</dd> 
<dt><b>--pause-when-inactive</b></dt> 
<dd>Pause when inactive</dd> 
<dt><b>--rtc</b></dt> 
<dd>Enable RTC support</dd> 
<dt><b>--show-speed-normal</b></dt> 
<dd>Show emulation speed</dd> 
<dt><b>--show-speed-detailed</b></dt> 
<dd>Show detailed speed data</dd>
</dl>
