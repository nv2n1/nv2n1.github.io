---
title: "Wx::Scintilla(3)"
name: "wx-scintilla"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wx-scintilla/"
description: "Wx::Scintilla – Scintilla source code editing component for wxWidgets"
---

<p>Wx::Scintilla – Scintilla source code editing component for wxWidgets</p> <h2>SYNOPSIS</h2>
<pre><code>    #----&gt; My first scintilla Wx editor :)
    package My::Scintilla::Editor;
    use strict;
    use warnings;
    # Load Wx::Scintilla
    use Wx::Scintilla ();    # replaces use Wx::STC
    use base 'Wx::Scintilla::TextCtrl';    # replaces Wx::StyledTextCtrl
    use Wx qw(:everything);
    use Wx::Event;
    # Override the constructor to Enable Perl support in the editor
    sub new {
        my ( $class, $parent ) = @_;
        my $self = $class-&gt;SUPER::new( $parent, -1, [ -1, -1 ], [ 750, 700 ] );
        # Set the font
        my $font = Wx::Font-&gt;new( 10, wxTELETYPE, wxNORMAL, wxNORMAL );
        $self-&gt;SetFont($font);
        $self-&gt;StyleSetFont( Wx::Scintilla::STYLE_DEFAULT, $font );
        $self-&gt;StyleClearAll();
        # Set the various Perl lexer colors
        $self-&gt;StyleSetForeground( 0,  Wx::Colour-&gt;new( 0x00, 0x00, 0x7f ) );
        $self-&gt;StyleSetForeground( 1,  Wx::Colour-&gt;new( 0xff, 0x00, 0x00 ) );
        $self-&gt;StyleSetForeground( 2,  Wx::Colour-&gt;new( 0x00, 0x7f, 0x00 ) );
        $self-&gt;StyleSetForeground( 3,  Wx::Colour-&gt;new( 0x7f, 0x7f, 0x7f ) );
        $self-&gt;StyleSetForeground( 4,  Wx::Colour-&gt;new( 0x00, 0x7f, 0x7f ) );
        $self-&gt;StyleSetForeground( 5,  Wx::Colour-&gt;new( 0x00, 0x00, 0x7f ) );
        $self-&gt;StyleSetForeground( 6,  Wx::Colour-&gt;new( 0xff, 0x7f, 0x00 ) );
        $self-&gt;StyleSetForeground( 7,  Wx::Colour-&gt;new( 0x7f, 0x00, 0x7f ) );
        $self-&gt;StyleSetForeground( 8,  Wx::Colour-&gt;new( 0x00, 0x00, 0x00 ) );
        $self-&gt;StyleSetForeground( 9,  Wx::Colour-&gt;new( 0x7f, 0x7f, 0x7f ) );
        $self-&gt;StyleSetForeground( 10, Wx::Colour-&gt;new( 0x00, 0x00, 0x7f ) );
        $self-&gt;StyleSetForeground( 11, Wx::Colour-&gt;new( 0x00, 0x00, 0xff ) );
        $self-&gt;StyleSetForeground( 12, Wx::Colour-&gt;new( 0x7f, 0x00, 0x7f ) );
        $self-&gt;StyleSetForeground( 13, Wx::Colour-&gt;new( 0x40, 0x80, 0xff ) );
        $self-&gt;StyleSetForeground( 17, Wx::Colour-&gt;new( 0xff, 0x00, 0x7f ) );
        $self-&gt;StyleSetForeground( 18, Wx::Colour-&gt;new( 0x7f, 0x7f, 0x00 ) );
        $self-&gt;StyleSetBold( 12, 1 );
        $self-&gt;StyleSetSpec( Wx::Scintilla::SCE_H_TAG, "fore:#0000ff" );
        # set the lexer to Perl 5
        $self-&gt;SetLexer(Wx::Scintilla::SCLEX_PERL);
        return $self;
    }
    #----&gt; DEMO EDITOR APPLICATION
    # First, define an application object class to encapsulate the application itself
    package DemoEditorApp;
    use strict;
    use warnings;
    use Wx;
    use base 'Wx::App';
    # We must override OnInit to build the window
    sub OnInit {
        my $self = shift;
        my $frame = Wx::Frame-&gt;new(
        undef,                           # no parent window
        -1,                              # no window id
        'My First Scintilla Editor!',    # Window title
        );
        my $editor = My::Scintilla::Editor-&gt;new(
        $frame,                          # Parent window
        );
        $frame-&gt;Show(1);
        return 1;
    }
    # Create the application object, and pass control to it.
    package main;
    my $app = DemoEditorApp-&gt;new;
    $app-&gt;MainLoop;</code></pre><h2>DESCRIPTION</h2>
<p>While we already have a good scintilla editor component support via Wx::StyledTextCtrl in Perl, we already suffer from an older scintilla package and thus lagging Perl support in the popular Wx Scintilla component. wxWidgets &lt;http://wxwidgets.org&gt; has a *very slow* release timeline. Scintilla is a contributed project which means it will not be the latest by the time a new wxWidgets distribution is released. And on the scintilla front, the Perl 5 lexer is not 100% bug free even and we do not have any kind of Perl 6 support in Scintilla.</p>
<p>The ambitious goal of this project is to provide fresh Perl 5 and maybe 6 support in Wx while preserving compatibility with Wx::StyledTextCtrl and continually contribute it back to Scintilla project.</p>
<p>Note: You cannot load Wx::STC and Wx::Scintilla in the same application. They are mutually exclusive. The wxSTC_... events are handled by one library or the other.</p>
<p>Scintilla 2.28 is now bundled and enabled by default.</p> <h2>MANUAL</h2>
<p>If you are looking for more API documentation, please consult Wx::Scintilla::Manual</p> <h2>PLATFORMS</h2>
<p>At the moment, Linux (Debian, Ubuntu, Fedora, CentOS) and Windows (Strawberry and ActivePerl) are supported platforms. My next goal is to support more platforms. Please let me know if you can help out :)</p>
<p>On Debian/Ubuntu, you need to install the following via:</p>

<pre>    sudo apt-get install libgtk2.0-dev
</pre>
<p>On MacOS 64-bit by default you need to install a 32-bit Perl in order to install wxWidgets 2.8.x. Please refer to &lt;http://wiki.wxperl.info/w/index.php/Mac_OS_X_Platform_Notes&gt; for more information.</p> <h2>HISTORY</h2>
<p>wxWidgets 2.9.1 and development have Scintilla 2.03 so far. I searched for Perl lexer changes in scintilla history and here is what we will be getting when we upgrade to 2.26+.</p>
<dl> 
<dt>Release 2.26</dt> 
<dd>Perl folding folds &quot;here doc&quot;s and adds options fold.perl.at.else and fold.perl.comment.explicit. Fold structure for Perl fixed.</dd> 
<dt>Release 2.20</dt> 
<dd>Perl folder works for array blocks, adjacent package statements, nested PODs, and terminates package folding at DATA, D and Z.</dd> 
<dt>Release 1.79</dt> 
<dd>Perl lexer bug fixed where previous lexical states persisted causing &quot;/&quot; special case styling and subroutine prototype styling to not be correct.</dd> 
<dt>Release 1.78</dt> 
<dd>Perl lexer fixes problem with string matching caused by line endings.</dd> 
<dt>Release 1.77</dt> 
<dd>Perl lexer update.</dd> 
<dt>Release 1.76</dt> 
<dd>Perl lexer handles defined-or operator &quot;&quot;.</dd> 
<dt>Release 1.75</dt> 
<dd>Perl lexer enhanced for handling minus-prefixed barewords, underscores in numeric literals and vector/version strings, D and Z similar to END, subroutine prototypes as a new lexical class, formats and format blocks as new lexical classes, and '/' suffixed keywords and barewords.</dd> 
<dt>Release 1.71</dt> 
<dd>Perl lexer allows UTF-8 identifiers and has some other small improvements.</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Neil Hudgson for creating and maintaining the excellent Scintilla project &lt;http://scintilla.org&gt;. Thanks!</p>
<p>Robin Dunn &lt;http://alldunn.com/robin/&gt; for the excellent scintilla contribution that he made to wxWidgets. This work is based on his codebase. Thanks!</p>
<p>Mark dootson &lt;http://search.cpan.org/~mdootson/&gt; for his big effort to make Wx::Scintilla compilable on various platforms. Big thanks!</p>
<p>Heiko Jansen and Gabor Szabo &lt;http://szabgab.com&gt; for the idea to backport Perl lexer for wxWidgets 2.8.10 &lt;http://padre.perlide.org/trac/ticket/257&gt; and all of #padre members for the continuous support and testing. Thanks!</p> <h2>SUPPORT</h2>
<p>Bugs should always be submitted via the CPAN bug tracker</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Wx-Scintilla&gt;</p>
<p>For other issues, contact the maintainer.</p> <h2>AUTHOR</h2>
<p>Ahmad M. Zawawi &lt;ahmad.zawawi@gmail.com&gt;</p>
<p>Mark Dootson &lt;http://www.wxperl.co.uk&gt;</p> <h2>SEE ALSO</h2>
<p>Wx::Scintilla Manual Wx::Scintilla::Manual</p>
<p>wxStyledTextCtrl Documentation &lt;http://www.yellowbrain.com/stc/index.html&gt;</p>
<p>Scintilla edit control for Win32::GUI Win32::GUI::Scintilla</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2011 Ahmad M. Zawawi.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>License for Scintilla</p>
<p>Included Scintilla source is copyrighted 1998-2011 by Neil Hodgson &lt;neilh@scintilla.org&gt;</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p>
<p>NEIL HODGSON DISCLAIMS ALL WARRANTIES WITH REGARD TO THIS SOFTWARE, INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS, IN NO EVENT SHALL NEIL HODGSON BE LIABLE FOR ANY SPECIAL, INDIRECT OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.</p>
