---
title: "Remind::PDF(3)"
name: "remind-pdf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remind-pdf/"
description: "Remind::PDF::Multi – A container for multiple months' worth of calendar data"
---

<p>Remind::PDF – Render a month's worth of Remind data to PDF</p> <h2>CLASS METHODS</h2> <h3>Remind::PDF-&gt;create_from_stream($in, $specials_accepted)</h3>
<p>This method reads data from an open file handle $in. $specials_accepted is a hashref of SPECIAL reminder types to accept; the key is the name of the SPECIAL (all lower-case) and the value should be 1. Any SPECIAL reminders not in the hash are ignored.</p>
<p>This function returns a two-element array: &quot;($obj, $err)&quot;. On success, $obj will be a &quot;Remind::PDF&quot; object and $err will be undef. On failure, $obj will be undef and $err will be an error message.</p> <h3>Remind::PDF-&gt;create_from_hash($hash, $specials_accepted)</h3>
<p>This method takes data from a hash $hash, which must be one month's worth of data from &quot;remind -ppp&quot; output. $specials_accepted is a hashref of SPECIAL reminder types to accept; the key is the name of the SPECIAL (all lower-case) and the value should be 1. Any SPECIAL reminders not in the hash are ignored.</p>
<p>This function returns a two-element array: &quot;($obj, $err)&quot;. On success, $obj will be a &quot;Remind::PDF&quot; object and $err will be undef. On failure, $obj will be undef and $err will be an error message.</p> <h2>INSTANCE METHODS</h2> <h3>read_one_month($in, $first_line, $specials_accepted)</h3>
<p>This function reads one month's worth of data from the file handle $in. $first_line is the line that was read from $in just before calling this function. $specials_accepted is a hashref as documented above.</p>
<p>The return value is the same &quot;($obj, $err)&quot; two-element array as &quot;create_from_stream&quot; returns.</p> <h3>read_one_month_p($in, $specials_accepted)</h3>
<p>This function reads one month's worth of data from the file handle $in, assuming the original &quot;remind -p&quot; format. $specials_accepted is a hashref as documented above.</p>
<p>The return value is the same &quot;($obj, $err)&quot; two-element array as &quot;create_from_stream&quot; returns.</p> <h3>parse_oldstyle_line ($line)</h3>
<p>This method parses an old-style &quot;remind -p&quot; line and returns a hashref containing some or all of the hash keys found in the newer &quot;remind -pp&quot; JSON output.</p> <h3>setup_daymap</h3>
<p>Set up the array that maps ($row, $col) to day number (or -1 for rows/cols out of range.)</p> <h3>read_one_month_pp($in, $specials_accepted)</h3>
<p>This function reads one month's worth of data from the file handle $in, assuming the &quot;remind -pp&quot; partial-JSON format. $specials_accepted is a hashref as documented above.</p>
<p>The return value is the same &quot;($obj, $err)&quot; two-element array as &quot;create_from_stream&quot; returns.</p> <h3>accept_special($hash, $specials_accepted)</h3>
<p>Given a hashref $hash consisting of one entry parsed from the &quot;remind -p&quot; stream and a $specials_accepted hash, return 1 if we should include this entry in the calendar or 0 if not.</p> <h3>find_last_special($special, $entries)</h3>
<p>Given an array of Reminder entries, find the last $special-type SPECIAL in the array. Return the entry if one was found or undef if not.</p> <h3>render($cr, $settings)</h3>
<p>Render a calendar for one month. $cr is a Cairo drawing context, and $settings is a settings hash passed in by the caller. See the source code of &quot;rem2pdf&quot; for the contents of $settings</p> <h3>draw_row($cr, $settings, $so_far, $row, $start_day, $start_col)</h3>
<p>Draw a single row in the calendar. $cr is a Cairo drawing context and $settings is the settings hash passed to &quot;render&quot;. $so_far is the Y-coordinate of the top of the row; drawing starts at this coordinate. $start_day is the day of the month at which the row starts and $start col is the column number (0-6) at which to start drawing from $start_day</p>
<p>Returns the Y coordinate at which to start drawing the <i>next</i> calendar row.</p> <h3>col_box_coordinates($so_far, $col, $height, $settings)</h3>
<p>Returns a four-element array &quot;($x1, $y1, $x2, $y2)&quot; representing the bounding box of the calendar box at column $col (0-6). $height is the height of the box and $settings is the settings hashref passed to &quot;render&quot;.</p> <h3>draw_day($cr, $settings, $so_far, $day, $col, $height)</h3>
<p>Renders a single day's worth of reminders. $cr is a Cairo drawing context and $settings is the settings hash passed to &quot;render&quot;. $so_far is the Y-coordinate of the top of the box and $col is the column number.</p>
<p>$height is the height of the box. If $height is passed in as zero, then do not actually render anything... instead, compute how high the box should be. If $height is non-zero, then it is the height of the box.</p>
<p>Returns the height required for the calendar box.</p> <h3>draw_daynames($cr, $settings, $so_far)</h3>
<p>Draw the weekday names heading. $cr is a Cairo drawing context and $settings is the settings hash passed to &quot;render&quot;. $so_far is the Y-coordinate of the top of the row; drawing starts at this coordinate.</p>
<p>Returns the Y coordinate at which to start drawing the first calendar row.</p> <h3>draw_title($cr, $settings)</h3>
<p>Draw the title (&quot;Monthname Year&quot;) at the top of the calendar. $cr is a Cairo drawing context and $settings is the settings hash passed to &quot;render&quot;.</p>
<p>Returns the Y coordinate at which to start drawing the row containing the weekday names.</p> <h3>get_rgb($color)</h3>
<p>Parses a 3- or 6-hex-digit color value and returns [red, green, blue]. If color could not be parsed, returns undef</p> <h3>draw_small_calendar($cr, $x, $y, $width, $height, $settings, $month, $days, $start_wkday)</h3>
<p>Draw a small calendar on the Cairo context $cr. The top left-hand corner of the box is at &quot;($x, $y)&quot; and the size of the box is &quot;($width, $height&quot;). $settings is the settings hashref passed to &quot;render&quot;. $month is the name of the month to draw and $days is the number of days in the month. Finally, $start_wkday is the weekday (0=Sunday, 6=Saturday) on which the month starts</p> <h2>NAME</h2>
<p>Remind::PDF::Multi - A container for multiple months' worth of calendar data</p> <h2>DESCRIPTION</h2>
<p>The &quot;remind -ppp&quot; output consists of a JSON array with each element representing one month's worth of reminders. &quot;Remind::PDF::Multi&quot; reads this output and returns an instance of itself containing an array of &quot;Remind::PDF&quot; objects, one object for each month.</p> <h2>CLASS METHODS</h2> <h3>Remind::PDF::Multi-&gt;create_from_stream($in, $specials_accepted)</h3>
<p>This method reads data from an open file handle $in. $specials_accepted is a hashref of SPECIAL reminder types to accept; the key is the name of the SPECIAL (all lower-case) and the value should be 1. Any SPECIAL reminders not in the hash are ignored.</p>
<p>This function returns a two-element array: &quot;($obj, $err)&quot;. On success, $obj will be a &quot;Remind::PDF::Multi&quot; object and $err will be undef. On failure, $obj will be undef and $err will be an error message.</p> <h3>Remind::PDF::Multi-&gt;create_from_json($json, $specials_accepted)</h3>
<p>This method takes data from a JSON string &lt;$json&gt;. $specials_accepted is a hashref of SPECIAL reminder types to accept; the key is the name of the SPECIAL (all lower-case) and the value should be 1. Any SPECIAL reminders not in the hash are ignored.</p>
<p>This function returns a two-element array: &quot;($obj, $err)&quot;. On success, $obj will be a &quot;Remind::PDF::Multi&quot; object and $err will be undef. On failure, $obj will be undef and $err will be an error message.</p> <h2>INSTANCE METHODS</h2> <h3>render($cr, $settings)</h3>
<p>Iterate through all the &quot;Remind::PDF&quot; objects and call their &quot;render&quot; methods. This method renders as many months worth of calendar data as were read from the &quot;remind -ppp&quot; stream</p> <h2>NAME</h2>
<p>Remind::PDF::Weekly - render a weekly calendar</p>
