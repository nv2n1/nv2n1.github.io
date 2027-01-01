---
title: "libcaca-ruby-api(3)"
name: "libcaca-ruby-api"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcaca-ruby-api/"
description: "libcaca-ruby-api – Libcaca Ruby API"
---

<p>libcaca-ruby-api – Libcaca Ruby API</p> <h2>Classes</h2>
<p>The classes available for libcaca are :</p>

<ul> <li><b>Caca::Canvas</b> : functions that have a caca_canvas_t* as first argument</li> <li><b>Caca::Dither</b> : functions that have a caca_dither_t* as first argument</li> <li><b>Caca::Font</b> : functions that have a caca_font_t* as first argument (The constructor can currently only accept the name of a builtin font)</li> <li><b>Caca::Display</b></li> <li><b>Caca::Event</b></li> <li><b>Caca::Event::Key</b></li> <li><b>Caca::Event::Key::Press</b></li> <li><b>Caca::Event::Key::Release</b></li> <li><b>Caca::Event::Mouse</b></li> <li><b>Caca::Event::Mouse::Press</b></li> <li><b>Caca::Event::Mouse::Release</b></li> <li><b>Caca::Event::Mouse::Motion</b></li> <li><b>Caca::Event::Resize</b></li> <li><b>Caca::Event::Quit</b></li>
</ul>
<p>The character set conversion functions are not available yet in the binding.</p>

<pre>$ irb -rcaca
irb(main):001:0&gt; class Object
irb(main):002:1&gt; def Object.my_instance_methods
irb(main):003:2&gt; instance_methods.sort - ancestors[1].instance_methods
irb(main):004:2&gt; end
irb(main):005:1&gt; def Object.my_methods
irb(main):006:2&gt; methods.sort - ancestors[1].methods
irb(main):007:2&gt; end
irb(main):008:1&gt; end</pre>

<pre>irb(main):009:0&gt; Caca.constants
=&gt; [&quot;BROWN&quot;, &quot;BOLD&quot;, &quot;GREEN&quot;, &quot;LIGHTMAGENTA&quot;, &quot;LIGHTBLUE&quot;, &quot;BLINK&quot;,
&quot;MAGENTA&quot;, &quot;DEFAULT&quot;, &quot;TRANSPARENT&quot;, &quot;BLUE&quot;, &quot;LIGHTRED&quot;, &quot;DARKGRAY&quot;,
&quot;UNDERLINE&quot;, &quot;RED&quot;, &quot;WHITE&quot;, &quot;BLACK&quot;, &quot;LIGHTCYAN&quot;, &quot;LIGHTGRAY&quot;,
&quot;ITALICS&quot;, &quot;CYAN&quot;, &quot;YELLOW&quot;, &quot;LIGHTGREEN&quot;, &quot;Canvas&quot;, &quot;Dither&quot;, &quot;Font&quot;]</pre>

<pre>irb(main):010:0&gt; Caca.my_methods
=&gt; [&quot;version&quot;]</pre>

<pre>irb(main):011:0&gt; Caca::Canvas.my_methods
=&gt; [&quot;export_list&quot;, &quot;import_list&quot;]</pre>

<pre>irb(main):012:0&gt; Caca::Canvas.my_instance_methods
=&gt; [&quot;attr=&quot;, &quot;blit&quot;, &quot;clear&quot;, &quot;create_frame&quot;,
&quot;dither_bitmap&quot;, &quot;draw_box&quot;, &quot;draw_circle&quot;, &quot;draw_cp437_box&quot;, &quot;draw_ellipse&quot;,
&quot;draw_line&quot;, &quot;draw_polyline&quot;, &quot;draw_thin_box&quot;, &quot;draw_thin_ellipse&quot;,
&quot;draw_thin_line&quot;, &quot;draw_thin_polyline&quot;, &quot;draw_thin_triangle&quot;,
&quot;draw_triangle&quot;, &quot;export_to_memory&quot;, &quot;fill_box&quot;, &quot;fill_ellipse&quot;,
&quot;fill_triangle&quot;, &quot;flip&quot;, &quot;flop&quot;, &quot;frame=&quot;, &quot;frame_count&quot;, &quot;frame_name&quot;,
&quot;frame_name=&quot;, &quot;free_frame&quot;, &quot;get_attr&quot;, &quot;get_char&quot;, &quot;gotoxy&quot;,
&quot;handle_x&quot;, &quot;handle_y&quot;, &quot;height&quot;, &quot;height=&quot;, &quot;import_file&quot;,
&quot;import_from_memory&quot;, &quot;invert&quot;, &quot;printf&quot;, &quot;put_attr&quot;, &quot;put_char&quot;, &quot;put_str&quot;,
&quot;rotate_180&quot;, &quot;rotate_left&quot;, &quot;rotate_right&quot;, &quot;set_attr&quot;,
&quot;set_boundaries&quot;, &quot;set_color_ansi&quot;, &quot;set_color_argb&quot;, &quot;set_frame&quot;,
&quot;set_frame_name&quot;, &quot;set_handle&quot;, &quot;set_height&quot;, &quot;set_size&quot;, &quot;set_width&quot;,
&quot;stretch_left&quot;, &quot;stretch_right&quot;, &quot;wherex&quot;, &quot;wherey&quot;, &quot;width&quot;, &quot;width=&quot;]</pre>

<pre>irb(main):013:0&gt; Caca::Font.my_methods
=&gt; [&quot;list&quot;]</pre>

<pre>irb(main):014:0&gt; Caca::Font.my_instance_methods
=&gt; [&quot;blocks&quot;, &quot;height&quot;, &quot;width&quot;]</pre>

<pre>irb(main):015:0&gt; Caca::Dither.my_instance_methods
=&gt; [&quot;algorithm=&quot;, &quot;algorithm_list&quot;, &quot;antialias=&quot;, &quot;antialias_list&quot;,
&quot;brightness=&quot;, &quot;charset=&quot;, &quot;charset_list&quot;, &quot;color=&quot;, &quot;color_list&quot;,
&quot;contrast=&quot;, &quot;gamma=&quot;, &quot;palette=&quot;, &quot;set_algorithm&quot;, &quot;set_antialias&quot;,
&quot;set_brightness&quot;, &quot;set_charset&quot;, &quot;set_color&quot;, &quot;set_contrast&quot;,
&quot;set_gamma&quot;, &quot;set_palette&quot;]</pre>

<pre>irb(main):010:0&gt; Caca::Display.my_instance_methods
=&gt; [&quot;canvas&quot;, &quot;get_event&quot;, &quot;height&quot;, &quot;mouse=&quot;, &quot;mouse_x&quot;, &quot;mouse_y&quot;, &quot;refresh&quot;,
&quot;set_mouse&quot;, &quot;set_time&quot;, &quot;set_title&quot;, &quot;time&quot;, &quot;time=&quot;, &quot;title=&quot;, &quot;width&quot;]</pre>

<pre>irb(main):011:0&gt; Caca::Event.constants
=&gt; [&quot;Key&quot;, &quot;Quit&quot;, &quot;TYPE&quot;, &quot;Mouse&quot;, &quot;Resize&quot;]</pre>

<pre>irb(main):012:0&gt; Caca::Event.my_instance_methods
=&gt; [&quot;quit?&quot;]</pre>

<pre>irb(main):013:0&gt; Caca::Event::Key.my_instance_methods
=&gt; [&quot;ch&quot;, &quot;utf32&quot;, &quot;utf8&quot;]</pre>

<pre>irb(main):014:0&gt; Caca::Event::Mouse.my_instance_methods
=&gt; [&quot;button&quot;, &quot;x&quot;, &quot;y&quot;]</pre>

<pre>irb(main):015:0&gt; Caca::Event::Resize.my_instance_methods
=&gt; [&quot;w&quot;, &quot;h&quot;]</pre> <h2>Samples</h2>
<pre>$ ruby -rcaca -e 'c=Caca::Canvas.new(6, 3).fill_box(0,0,2,2,&quot;#&quot;[0]);
c2=Caca::Canvas.new(1,1).put_str(0,0,&quot;x&quot;); c.blit(1,1,c2); puts
c.export_to_memory(&quot;irc&quot;)'
###
#x#
###</pre>

<pre>$ ruby -e 'puts Caca::Canvas.new(6,3).draw_thin_polyline([[0,0], [0,2],
[5,2],[0,0]]).export_to_memory(&quot;irc&quot;)'
-.
| `.
----`-</pre>

<pre>$ ruby -rcaca -e 'p Caca::Canvas.export_list'
[[&quot;caca&quot;, &quot;native libcaca format&quot;], [&quot;ansi&quot;, &quot;ANSI&quot;], [&quot;utf8&quot;, &quot;UTF-8
withANSI escape codes&quot;], [&quot;utf8cr&quot;, &quot;UTF-8 with ANSI escape codes and
MS-DOS\\r&quot;], [&quot;html&quot;, &quot;HTML&quot;], [&quot;html3&quot;, &quot;backwards-compatible HTML&quot;],
[&quot;irc&quot;, &quot;IRC with mIRC colours&quot;], [&quot;ps&quot;, &quot;PostScript document&quot;], [&quot;svg&quot;,
&quot;SVGvector image&quot;], [&quot;tga&quot;, &quot;TGA image&quot;]]</pre>

<pre>$ ruby -rcaca -e 'p Caca::Font.list'
[&quot;Monospace9&quot;, &quot;Monospace Bold 12&quot;]</pre>

<pre>require 'caca'
c = Caca::Canvas.new(20,10)
c.put_str(2,3, &quot;plop!&quot;)
c.draw_thin_polyline([[0,0],[0,2], [5,2], [0,0]])
d = Caca::Display.new(c)
d.title= &quot;Test !&quot;
d.refresh
#Redefine Event::Key#quit? so that q, Q, and Esc become exit keys
module Caca
  class Event::Key
    def quit?
      &quot;qQ^[&quot;.split('').member?(@ch.chr)
    end
  end
end
while((e= d.get_event(Caca::Event, -1)) &amp;&amp; ! e.quit?)
  p e
  d.refresh
end</pre>
