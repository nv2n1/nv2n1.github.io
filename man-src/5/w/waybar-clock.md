---
title: "waybar-clock(5)"
name: "waybar-clock"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-clock/"
description: "waybar – clock module"
---

<p>waybar – clock module</p> <h2>DESCRIPTION</h2>
<p><b>clock</b> module displays current date and time</p> <h2>FILES</h2>
<p>$XDG_CONFIG_HOME/waybar/config <br/> Per user configuration file</p> <h2>CONFIGURATION</h2>
<p>1. Addressed by <b>clock</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Option</b></td> <td style="text-align: center;"><b>Typeof</b></td> <td style="text-align: center;"><b>Default</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td><b>interval</b></td> <td>integer</td> <td>60</td> <td>The interval in which the information gets polled</td> </tr> <tr> <td><b>format</b></td> <td>string</td> <td><b>{:%H:%M}</b></td> <td>The format, how the date and time should be displayed. See format options below</td> </tr> <tr> <td><b>timezone</b></td> <td>string</td> <td></td> <td>The timezone to display the time in, e.g. America/New_York. &quot;&quot; represents the system's local timezone. See Wikipedia's unofficial list of timezones &lt;https://en.wikipedia.org/wiki/List_of_tz_database_time_zones&gt;</td> </tr> <tr> <td><b>timezones</b></td> <td>list of strings</td> <td></td> <td>A list of timezones (as in <b>timezone</b>) to use for time display, changed using the scroll wheel. Do not specify <b>timezone</b> option when <b>timezones</b> is specified. &quot;&quot; represents the system's local timezone</td> </tr> <tr> <td><b>timezone-tooltip-format</b></td> <td>string</td> <td></td> <td>Format to use for displaying timezones in the tooltip. When set, this allows showing timezone information (like timezone abbreviations) in the tooltip while keeping the main display clean. Uses the same format options as <b>format</b></td> </tr> <tr> <td><b>locale</b></td> <td>string</td> <td></td> <td>A locale to be used to display the time. Intended to render times in custom timezones with the proper language and format</td> </tr> <tr> <td><b>max-length</b></td> <td>integer</td> <td></td> <td>The maximum length in character the module should display</td> </tr> <tr> <td><b>rotate</b></td> <td>integer</td> <td></td> <td>Positive value to rotate the text label (in 90 degree increments)</td> </tr> <tr> <td><b>on-click</b></td> <td>string</td> <td></td> <td>Command to execute when clicked on the module</td> </tr> <tr> <td><b>on-click-middle</b></td> <td>string</td> <td></td> <td>Command to execute when you middle clicked on the module using mousewheel</td> </tr> <tr> <td><b>on-click-right</b></td> <td>string</td> <td></td> <td>Command to execute when you right-click on the module</td> </tr> <tr> <td><b>on-scroll-up</b></td> <td>string</td> <td></td> <td>Command to execute when scrolling up on the module</td> </tr> <tr> <td><b>on-scroll-down</b></td> <td>string</td> <td></td> <td>Command to execute when scrolling down on the module</td> </tr> <tr> <td><b>smooth-scrolling-threshold</b></td> <td>double</td> <td></td> <td>Threshold to be used when scrolling</td> </tr> <tr> <td><b>tooltip</b></td> <td>bool</td> <td>true</td> <td>Option to enable tooltip on hover</td> </tr> <tr> <td><b>tooltip-format</b></td> <td>string</td> <td>same as format</td> <td>Tooltip on hover</td> </tr> <tr> <td><b>menu</b></td> <td>string</td> <td></td> <td>Action that popups the menu.</td> </tr> <tr> <td><b>menu-file</b></td> <td>string</td> <td></td> <td>Location of the menu descriptor file. There need to be an element of type GtkMenu with id <b>menu</b></td> </tr> <tr> <td><b>menu-actions</b></td> <td>array</td> <td></td> <td>The actions corresponding to the buttons of the menu.</td> </tr> <tr> <td><b>expand</b>:</td> <td>bool</td> <td>false</td> <td>Enables this module to consume all left over space dynamically.</td> </tr>
</table>
<p>View all valid format options in <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> or have a look https://en.cppreference.com/w/cpp/chrono/duration/formatter</p>
<p>2. Addressed by <b>clock: calendar</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Option</b></td> <td style="text-align: center;"><b>Typeof</b></td> <td style="text-align: center;"><b>Default</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td><b>mode</b></td> <td>string</td> <td>month</td> <td>Calendar view mode. Possible values: year|month</td> </tr> <tr> <td><b>mode-mon-col</b></td> <td>integer</td> <td>3</td> <td>Relevant for <b>mode=year</b>. Count of months per row</td> </tr> <tr> <td><b>weeks-pos</b></td> <td>string</td> <td></td> <td>The position where week numbers should be displayed. Disabled when is empty. Possible values: left|right</td> </tr> <tr> <td><b>on-scroll</b></td> <td>integer</td> <td>1</td> <td>Value to scroll months/years forward/backward. Can be negative. Is configured under <b>on-scroll</b> option</td> </tr> <tr> <td><b>iso8601</b></td> <td>bool</td> <td>false</td> <td>When enabled, the calendar follows the ISO 8601 standard: weeks begin on Monday, and the first week of the year is numbered 1. The default week format is '{:%V}'.</td> </tr>
</table>
<p>3. Addressed by <b>clock: calendar: format</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Option</b></td> <td style="text-align: center;"><b>Typeof</b></td> <td style="text-align: center;"><b>Default</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td><b>months</b></td> <td>string</td> <td></td> <td>Format is applied to months header(January, February,...etc.)</td> </tr> <tr> <td><b>days</b></td> <td>string</td> <td></td> <td>Format is applied to days</td> </tr> <tr> <td><b>weeks</b></td> <td>string</td> <td><b>{:%U}</b></td> <td>Format is applied to week numbers. When weekday format is not provided then is used default format: '{:%W}' when week starts with Monday, '{:%U}' otherwise</td> </tr> <tr> <td><b>weekdays</b></td> <td>string</td> <td></td> <td>Format is applied to weeks header(Su,Mo,...etc.)</td> </tr> <tr> <td><b>today</b></td> <td>string</td> <td><b>&lt;b&gt;&lt;u&gt;{}&lt;/u&gt;&lt;/b&gt;</b></td> <td>Format is applied to Today</td> </tr>
</table>
 <h3>Actions</h3>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>String</b></td> <td style="text-align: center;"><b>Action</b></td> </tr> <tr> <td><b>mode</b></td> <td>Switch calendar mode between year/month</td> </tr> <tr> <td><b>tz_up</b></td> <td>Switch to the next provided time zone</td> </tr> <tr> <td><b>tz_down</b></td> <td>Switch to the previously provided time zone</td> </tr> <tr> <td><b>shift_up</b></td> <td>Switch to the next calendar month/year</td> </tr> <tr> <td><b>shift_down</b></td> <td>Switch to the previous calendar month/year</td> </tr>
</table>
 <h2>FORMAT REPLACEMENTS</h2>
<ul> <li><b>{calendar}</b>: Current month calendar</li> <li><b>{tz_list}</b>: List of time in the rest timezones, if more than one timezone is set in the config</li> <li><b>{ordinal_date}</b>: The current day in (English) ordinal form, e.g. 21st</li>
</ul> <h2>EXAMPLES</h2>
<p>1. General</p>
 <pre>&quot;clock&quot;: {
	&quot;interval&quot;: 60,
	&quot;format&quot;: &quot;{:%H:%M}&quot;,
	&quot;max-length&quot;: 25
}</pre> <p>2. Calendar</p>
 <pre>&quot;clock&quot;: {
	&quot;format&quot;: &quot;{:%H:%M}  &quot;,
	&quot;format-alt&quot;: &quot;{:%A, %B %d, %Y (%R)}  &quot;,
	&quot;tooltip-format&quot;: &quot;&lt;tt&gt;&lt;small&gt;{calendar}&lt;/small&gt;&lt;/tt&gt;&quot;,
	&quot;calendar&quot;: {
		&quot;mode&quot;          : &quot;year&quot;,
		&quot;mode-mon-col&quot;  : 3,
		&quot;weeks-pos&quot;     : &quot;right&quot;,
		&quot;on-scroll&quot;     : 1,
		&quot;on-click-right&quot;: &quot;mode&quot;,
		&quot;format&quot;: {
			&quot;months&quot;:     &quot;&lt;span color='#ffead3'&gt;&lt;b&gt;{}&lt;/b&gt;&lt;/span&gt;&quot;,
			&quot;days&quot;:       &quot;&lt;span color='#ecc6d9'&gt;&lt;b&gt;{}&lt;/b&gt;&lt;/span&gt;&quot;,
			&quot;weeks&quot;:      &quot;&lt;span color='#99ffdd'&gt;&lt;b&gt;W{}&lt;/b&gt;&lt;/span&gt;&quot;,
			&quot;weekdays&quot;:   &quot;&lt;span color='#ffcc66'&gt;&lt;b&gt;{}&lt;/b&gt;&lt;/span&gt;&quot;,
			&quot;today&quot;:      &quot;&lt;span color='#ff6699'&gt;&lt;b&gt;&lt;u&gt;{}&lt;/u&gt;&lt;/b&gt;&lt;/span&gt;&quot;
		}
	},
	&quot;actions&quot;: {
		&quot;on-click-right&quot;: &quot;mode&quot;,
		&quot;on-click-forward&quot;: &quot;tz_up&quot;,
		&quot;on-click-backward&quot;: &quot;tz_down&quot;,
		&quot;on-scroll-up&quot;: &quot;shift_up&quot;,
		&quot;on-scroll-down&quot;: &quot;shift_down&quot;
	}
},</pre> <p>3. Full date on hover</p>
 <pre>&quot;clock&quot;: {
	&quot;interval&quot;: 60,
	&quot;tooltip&quot;: true,
	&quot;format&quot;: &quot;{:%H.%M}&quot;,
	&quot;tooltip-format&quot;: &quot;{:%Y-%m-%d}&quot;,
}</pre> <p>4. Show timezone in tooltip only</p>
 <pre>&quot;clock&quot;: {
	&quot;interval&quot;: 60,
	&quot;format&quot;: &quot;{:%H:%M}&quot;,
	&quot;timezone-tooltip-format&quot;: &quot;{:%H:%M %Z}&quot;,
	&quot;timezones&quot;: [
		&quot;&quot;,
		&quot;America/Chicago&quot;,
		&quot;America/Los_Angeles&quot;,
		&quot;Europe/Paris&quot;,
		&quot;UTC&quot;
	],
	&quot;tooltip&quot;: true,
	&quot;tooltip-format&quot;: &quot;{tz_list}&quot;
}</pre> <h2>STYLE</h2>
<dl> 
<dt>•</dt> 
<dd><b>#clock</b></dd>
</dl> <h2>Troubleshooting</h2>
<p>If clock module is disabled at startup with locale::facet::_S_create_c_locale <br/> name not valid error message try one of the following:</p>

<ul> <li>check if LC_TIME is set properly (glibc)</li> <li>set locale to C in the config file (musl)</li>
</ul>
<p>The locale option must be set for {calendar} to use the correct start-of-week, regardless of system locale.</p> <h3>Calendar in Chinese. Alignment</h3>
<p>In order to have aligned Chinese calendar there are some useful recommendations:</p>

<dl> 
<dt>1.</dt> 
<dd>Use &quot;WenQuanYi Zen Hei Mono&quot; which is provided in most Linux distributions</dd> 
<dt>2.</dt> 
<dd>Try different font sizes and find best for you. size = 9pt should be fine</dd> 
<dt>3.</dt> 
<dd>In case when &quot;WenQuanYi Zen Hei Mono&quot; font is used disable monospace font pango tag</dd>
</dl>
<p>Example of working config</p>
 <pre>&quot;clock&quot;: {
	&quot;format&quot;: &quot;{:%H:%M}  &quot;,
	&quot;format-alt&quot;: &quot;{:%A, %B %d, %Y (%R)}  &quot;,
	&quot;tooltip-format&quot;: &quot;n&lt;span size='9pt' font='WenQuanYi Zen Hei Mono'&gt;{calendar}&lt;/span&gt;&quot;,
	&quot;calendar&quot;: {
		&quot;mode&quot;          : &quot;year&quot;,
		&quot;mode-mon-col&quot;  : 3,
		&quot;weeks-pos&quot;     : &quot;right&quot;,
		&quot;on-scroll&quot;     : 1,
		&quot;on-click-right&quot;: &quot;mode&quot;,
		&quot;format&quot;: {
			&quot;months&quot;:     &quot;&lt;span color='#ffead3'&gt;&lt;b&gt;{}&lt;/b&gt;&lt;/span&gt;&quot;,
			&quot;days&quot;:       &quot;&lt;span color='#ecc6d9'&gt;&lt;b&gt;{}&lt;/b&gt;&lt;/span&gt;&quot;,
			&quot;weeks&quot;:      &quot;&lt;span color='#99ffdd'&gt;&lt;b&gt;W{}&lt;/b&gt;&lt;/span&gt;&quot;,
			&quot;weekdays&quot;:   &quot;&lt;span color='#ffcc66'&gt;&lt;b&gt;{}&lt;/b&gt;&lt;/span&gt;&quot;,
			&quot;today&quot;:      &quot;&lt;span color='#ff6699'&gt;&lt;b&gt;&lt;u&gt;{}&lt;/u&gt;&lt;/b&gt;&lt;/span&gt;&quot;
		}
	},
	&quot;actions&quot;: {
		&quot;on-click-right&quot;: &quot;mode&quot;,
		&quot;on-click-forward&quot;: &quot;tz_up&quot;,
		&quot;on-click-backward&quot;: &quot;tz_down&quot;,
		&quot;on-scroll-up&quot;: &quot;shift_up&quot;,
		&quot;on-scroll-down&quot;: &quot;shift_down&quot;
	}
},</pre> <h2>AUTHOR</h2>
<p>Alexis Rouillard &lt;contact@arouillard.fr&gt;</p>
