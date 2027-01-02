---
title: "Tickit::RenderBuffer(3)"
name: "tickit-renderbuffer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-renderbuffer/"
description: "\"Tickit::RenderBuffer\" – efficiently render text and line-drawing"
---

<p>&quot;Tickit::RenderBuffer&quot; – efficiently render text and line-drawing</p> <h2>SYNOPSIS</h2>
<pre><code> package Tickit::Widget::Something;
 ...
 sub render_to_rb
 {
    my $self = shift;
    my ( $rb, $rect ) = @_;
    $rb-&gt;eraserect( $rect );
    $rb-&gt;text_at( 2, 2, "Hello, world!", $self-&gt;pen );
 }
 $win-&gt;set_on_expose( sub {
    my ( $win, $rb, $rect ) = @_;
    $rb-&gt;eraserect( $rect );
    $rb-&gt;text_at( 2, 2, "Hello, world!" );
 });</code></pre><h2>DESCRIPTION</h2>
<p>Provides a buffer of pending rendering operations to apply to the terminal. The buffer is modified by rendering operations performed by widgets or other code, and flushed to the terminal when complete.</p>
<p>This provides the following advantages:</p>
<ul> <li>Changes can be made in any order, and will be flushed in top-to-bottom, left-to-right order, minimising cursor movements.</li> <li>Buffered content can be overwritten or partly erased once stored, simplifying some styles of drawing operation. Large areas can be erased, and then redrawn with text or lines, without causing a double-drawing flicker on the output terminal.</li> <li>The buffer supports line-drawing, complete with merging of line segments that meet in a character cell. Boxes, grids, and other shapes can be easily formed by drawing separate line segments, and the &quot;RenderBuffer&quot; will handle the corners and other junctions formed.</li> <li>A single buffer can be passed around all of the windows or widgets to properly combine line segments and layering effects, making it possible to create many kinds of sub-divided or layered output.</li>
</ul>
<p>Drawing methods come in two forms; absolute, and cursor-relative:</p>
<ul> <li>Absolute methods, identified by their name having a suffixed &quot;_at&quot;, operate on a position within the buffer specified by their argument.</li> <li>Cursor-relative methods, identified by their lack of &quot;_at&quot; suffix, operate at and update the position of the &quot;virtual cursor&quot;. This is a position within the buffer that can be set using the &quot;goto&quot; method. The position of the virtual cursor is not affected by the absolute-position methods.</li>
</ul> <h3>State Stack</h3>
<p>The &quot;RenderBuffer&quot; stores a stack of saved state. The state of the buffer can be stored using the &quot;save&quot; method, so that changes can be made, before finally restoring back to that state using &quot;restore&quot;. The following items of state are saved:</p>
<ul> <li>The virtual cursor position</li> <li>The clipping rectangle</li> <li>The render pen</li> <li>The translation offset</li> <li>The set of masked regions</li>
</ul>
<p>When the state is saved to the stack, the render pen is remembered and merged with any pen set using the &quot;setpen&quot; method.</p>
<p>The queued content to render is not part of the state stack. It is intended that the state stack be used to implement recursive delegation of drawing operations down a tree of code, allowing child contexts to be created by saving state and modifying it, to later restore it again afterwards.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $rb = Tickit::RenderBuffer-&gt;new( %args )
</pre>
<p>Returns a new instance of a &quot;Tickit::RenderBuffer&quot;.</p>
<p>Takes the following named arguments:</p>
<dl> 
<dt>lines =&gt; INT</dt> 
 
<dt>cols =&gt; INT</dt> 
<dd>The size of the buffer area.</dd>
</dl> <h2>METHODS</h2> <h3>lines</h3> <h3>cols</h3>
<pre>   $lines = $rb-&gt;lines
   $cols = $rb-&gt;cols
</pre>
<p>Returns the size of the buffer area</p> <h3>line</h3> <h3>col</h3>
<pre>   $line = $rb-&gt;line
   $col = $rb-&gt;col
</pre>
<p>Returns the current position of the virtual cursor, or &quot;undef&quot; if it is not set.</p> <h3>save</h3>
<pre>   $rb-&gt;save
</pre>
<p>Pushes a new state-saving context to the stack, which can later be returned to by the &quot;restore&quot; method.</p> <h3>savepen</h3>
<pre>   $rb-&gt;savepen
</pre>
<p>Pushes a new state-saving context to the stack that only stores the pen. This can later be returned to by the &quot;restore&quot; method, but will only restore the pen. Other attributes such as the virtual cursor position will be unaffected.</p>
<p>This may be more efficient for rendering runs of text in a different pen, than multiple calls to &quot;text&quot; or &quot;erase&quot; using the same pen. For a single call it is better just to pass a different pen directly.</p> <h3>restore</h3>
<pre>   $rb-&gt;restore
</pre>
<p>Pops and restores a saved state previously created with &quot;save&quot;.</p> <h3>clip</h3>
<pre>   $rb-&gt;clip( $rect )
</pre>
<p>Restricts the clipping rectangle of drawing operations to be no further than the limits of the given rectangle. This will apply to subsequent rendering operations but does not affect existing content, nor the actual rendering to the terminal.</p>
<p>Clipping rectangles cumulative; each call further restricts the drawing region. To revert back to a larger drawing area, use the &quot;save&quot; and &quot;restore&quot; stack.</p> <h3>mask</h3>
<pre>   $rb-&gt;mask( $rect )
</pre>
<p>Masks off the given area against any further changes. This will apply to subsequent rendering operations but does not affect the existing content, nor the actual rendering to the terminal.</p>
<p>Areas within the clipping region may be arbitrarily masked. Masks are scoped to the depth of the stack they are applied at; once the &quot;restore&quot; method is invoked, any masks applied since its corresponding &quot;save&quot; will be removed.</p> <h3>translate</h3>
<pre>   $rb-&gt;translate( $downward, $rightward )
</pre>
<p>Applies a translation to the coordinate system used by &quot;goto&quot; and the absolute-position methods *_at. After this call, all positions used will be offset by the given amount.</p> <h3>reset</h3>
<pre>   $rb-&gt;reset
</pre>
<p>Removes any pending changes and reverts the &quot;RenderBuffer&quot; to its default empty state. Undefines the virtual cursor position, resets the clipping rectangle, and clears the stack of saved state.</p> <h3>clear</h3>
<pre>   $rb-&gt;clear( $pen )
</pre>
<p>Resets every cell in the buffer to an erased state. A shortcut to calling &quot;erase_at&quot; for every line.</p> <h3>goto</h3>
<pre>   $rb-&gt;goto( $line, $col )
</pre>
<p>Sets the position of the virtual cursor.</p> <h3>setpen</h3>
<pre>   $rb-&gt;setpen( $pen )
</pre>
<p>Sets the rendering pen to use for drawing operations. If a pen is set then a $pen argument is optional to any of the drawing methods. If a pen argument is supplied as well as having a stored pen, then the attributes are merged, with the directly-applied pen taking precedence.</p>
<p>Successive calls to this method will replace the active pen used, but if there is a saved state on the stack it will be merged with the rendering pen of the most recent saved state.</p>
<p>This method may be preferable to passing pens into multiple &quot;text&quot; or &quot;erase&quot; calls as it may be more efficient than merging the same pen on every call. If the original pen is still required afterwards, the &quot;savepen&quot; / &quot;restore&quot; pair may be useful.</p> <h3>skip_at</h3>
<pre>   $rb-&gt;skip_at( $line, $col, $len )
</pre>
<p>Sets the range of cells given to a skipped state. No content will be drawn here, nor will any content existing on the terminal be erased.</p>
<p>Initially, or after calling &quot;reset&quot;, all cells are set to this state.</p> <h3>skip</h3>
<pre>   $rb-&gt;skip( $len )
</pre>
<p>Sets the range of cells at the virtual cursor position to a skipped state, and updates the position.</p> <h3>skip_to</h3>
<pre>   $rb-&gt;skip_to( $col )
</pre>
<p>Sets the range of cells from the virtual cursor position until before the given column to a skipped state, and updates the position to the column.</p>
<p>If the position is already past this column then the cursor is moved backwards and no buffer changes are made.</p> <h3>skiprect</h3>
<pre>   $rb-&gt;skiprect( $rect )
</pre>
<p>Sets the range of cells given by the rectangle to skipped state.</p> <h3>text_at</h3>
<pre>   $cols = $rb-&gt;text_at( $line, $col, $text, $pen )
</pre>
<p>Sets the range of cells starting at the given position, to render the given text in the given pen.</p>
<p>Returns the number of columns wide the actual $text is (which may be more than was actually printed).</p> <h3>text</h3>
<pre>   $cols = $rb-&gt;text( $text, $pen )
</pre>
<p>Sets the range of cells at the virtual cursor position to render the given text in the given pen, and updates the position.</p>
<p>Returns the number of columns wide the actual $text is (which may be more than was actually printed).</p> <h3>erase_at</h3>
<pre>   $rb-&gt;erase_at( $line, $col, $len, $pen )
</pre>
<p>Sets the range of cells given to erase with the given pen.</p> <h3>erase</h3>
<pre>   $rb-&gt;erase( $len, $pen )
</pre>
<p>Sets the range of cells at the virtual cursor position to erase with the given pen, and updates the position.</p> <h3>erase_to</h3>
<pre>   $rb-&gt;erase_to( $col, $pen )
</pre>
<p>Sets the range of cells from the virtual cursor position until before the given column to erase with the given pen, and updates the position to the column.</p>
<p>If the position is already past this column then the cursor is moved backwards and no buffer changes are made.</p> <h3>eraserect</h3>
<pre>   $rb-&gt;eraserect( $rect, $pen )
</pre>
<p>Sets the range of cells given by the rectangle to erase with the given pen.</p> <h2>LINE DRAWING</h2>
<p>The &quot;RenderBuffer&quot; supports storing line-drawing characters in cells, and can merge line segments where they meet, attempting to draw the correct character for the segments that meet in each cell.</p>
<p>There are three exported constants giving supported styles of line drawing:</p>
<ul> <li>LINE_SINGLE <p>A single, thin line</p> </li> <li>LINE_DOUBLE <p>A pair of double, thin lines</p> </li> <li>LINE_THICK <p>A single, thick line</p> </li>
</ul>
<p>Note that linedrawing is performed by Unicode characters, and not every possible combination of line segments of differing styles meeting in a cell is supported by Unicode. The following sets of styles may be relied upon:</p>
<ul> <li>Any possible combination of only &quot;SINGLE&quot; segments, &quot;THICK&quot; segments, or both.</li> <li>Any combination of only &quot;DOUBLE&quot; segments, except cells that only have one of the four borders occupied.</li> <li>Any combination of &quot;SINGLE&quot; and &quot;DOUBLE&quot; segments except where the style changes between &quot;SINGLE&quot; to &quot;DOUBLE&quot; on a vertical or horizontal run.</li>
</ul>
<p>Other combinations are not directly supported (i.e. any combination of &quot;DOUBLE&quot; and &quot;THICK&quot; in the same cell, or any attempt to change from &quot;SINGLE&quot; to &quot;DOUBLE&quot; in either the vertical or horizontal direction). To handle these cases, a cell may be rendered with a substitution character which replaces a &quot;DOUBLE&quot; or &quot;THICK&quot; segment with a &quot;SINGLE&quot; one within that cell. The effect will be the overall shape of the line is retained, but close to the edge or corner it will have the wrong segment type.</p>
<p>Conceptually, every cell involved in line drawing has a potential line segment type at each of its four borders to its neighbours. Horizontal lines are drawn though the vertical centre of each cell, and vertical lines are drawn through the horizontal centre.</p>
<p>There is a choice of how to handle the ends of line segments, as to whether the segment should go to the centre of each cell, or should continue through the entire body of the cell and stop at the boundary. By default line segments will start and end at the centre of the cells, so that horizontal and vertical lines meeting in a cell will form a neat corner. When drawing isolated lines such as horizontal or vertical rules, it is preferable that the line go right through the cells at the start and end. To control this behaviour, the $caps bitmask is used. &quot;CAP_START&quot; and &quot;CAP_END&quot; state that the line should consume the whole of the start or end cell, respectively; &quot;CAP_BOTH&quot; is a convenient shortcut specifying both behaviours.</p>
<p>A rectangle may be formed by combining two &quot;hline_at&quot; and two &quot;vline_at&quot; calls, without end caps:</p>

<pre> $rb-&gt;hline_at( $top,    $left, $right, $style, $pen );
 $rb-&gt;hline_at( $bottom, $left, $right, $style, $pen );
 $rb-&gt;vline_at( $top, $bottom, $left,  $style, $pen );
 $rb-&gt;vline_at( $top, $bottom, $right, $style, $pen );
</pre> <h3>hline_at</h3>
<pre>   $rb-&gt;hline_at( $line, $startcol, $endcol, $style, $pen, $caps )
</pre>
<p>Draws a horizontal line between the given columns (both are inclusive), in the given line style, with the given pen.</p> <h3>vline_at</h3>
<pre>   $rb-&gt;vline_at( $startline, $endline, $col, $style, $pen, $caps )
</pre>
<p>Draws a vertical line between the centres of the given lines (both are inclusive), in the given line style, with the given pen.</p> <h3>linebox_at</h3>
<pre>   $rb-&gt;linebox_at( $startline, $endline, $startcol, $endcol, $style, $pen )
</pre>
<p>A convenient shortcut to calling two &quot;hline_at&quot; and two &quot;vline_at&quot; in order to draw a rectangular box.</p> <h3>char_at</h3>
<pre>   $rb-&gt;char_at( $line, $col, $codepoint, $pen )
</pre>
<p>Sets the given cell to render the given Unicode character (as given by codepoint number, not character string) in the given pen.</p> <h3>char</h3>
<pre>   $rb-&gt;char( $codepoint, $pen )
</pre>
<p>Sets the cell at the virtual cursor position to render the given Unicode character (as given by codepoint number, not character string) in the given pen, and updates the position.</p>
<p>While this is also achieveable by the &quot;text&quot; and &quot;text_at&quot; methods, these methods are implemented without storing a text segment, so can be more efficient than many single-column wide &quot;text_at&quot; calls.</p> <h3>copyrect</h3> <h3>moverect</h3>
<pre>   $rb-&gt;copyrect( $dest, $src )
   $rb-&gt;moverect( $dest, $src )
</pre>
<p>Copies (or moves) buffered content from one rectangular region to another. The two regions may overlap.</p>
<p>The move operation is identical to the copy operation followed by setting the vacated areas of the source rectangle not covered by the destination to skipping state.</p> <h3>get_cell</h3>
<pre>   $cell = $rb-&gt;get_cell( $line, $col )
</pre>
<p>Returns a structure containing the content stored in the given cell. The $cell structure responds to the following methods:</p>
<dl> 
<dt>$cell-&gt;char</dt> 
<dd>On a skipped cell, returns &quot;undef&quot;. On a text or char cell, returns the unicode codepoint number. On a line or erased cell, returns 0.</dd> 
<dt>$cell-&gt;linemask</dt> 
<dd>On a line cell, returns a representation of the line segments in the cell. This is a sub-structure with four fields; &quot;north&quot;, &quot;south&quot;, &quot;east&quot;, &quot;west&quot; to represent the four cell borders; the value of each is either zero, or one of the &quot;LINE_&quot; constants. <p>On any other kind of cell, returns &quot;undef&quot;.</p> </dd> 
<dt>$cell-&gt;pen</dt> 
<dd>Returns the &quot;Tickit::Pen&quot; for non-skipped cells, or &quot;undef&quot; for skipped cells.</dd>
</dl> <h3>flush_to_term</h3>
<pre>   $rb-&gt;flush_to_term( $term )
</pre>
<p>Renders the stored content to the given Tickit::Term. After this, the buffer will be cleared and reset back to initial state.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
