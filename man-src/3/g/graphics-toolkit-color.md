---
title: "Graphics::Toolkit::Color(3)"
name: "graphics-toolkit-color"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-toolkit-color/"
description: "Graphics::Toolkit::Color – calculate color (sets), IO many spaces and formats"
---

<p>Graphics::Toolkit::Color – calculate color (sets), IO many spaces and formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graphics::Toolkit::Color qw/color/;
    my $red = Graphics::Toolkit::Color-&gt;new('red');  # create color object
    say $red-&gt;add_value( 'blue' =&gt; 255 )-&gt;name;      # red + blue = 'magenta'
    my @blue = color( 0, 0, 255)-&gt;values('HSL');     # 240, 100, 50 = blue
    $red-&gt;mix( to =&gt; [HSL =&gt; 0,0,80], amount =&gt; 10); # mix red with a little grey
    $red-&gt;gradient( to =&gt; '#0000FF', steps =&gt; 10);   # 10 colors from red to blue
    my @base_triadic = $red-&gt;complement( 3 );        # get fitting red green and blue
    my @reds = $red-&gt;cluster( radius =&gt; 4, distance =&gt; 1 );</code></pre><h2>DEPRECATION WARNING</h2>
<p>Methods of the old API ( <i>string</i>, <i>rgb</i>, <i>red</i>, <i>green</i>, <i>blue</i>, <i>rgb_hex</i>, <i>rgb_hash</i>, <i>hsl</i>, <i>hue</i>, <i>saturation</i>, <i>lightness</i>, <i>hsl_hash</i>, <i>add</i>, <i>set</i>, <i>blend</i>, <i>blend_with</i>, <i>gradient_to</i>, <i>rgb_gradient_to</i>, <i>hsl_gradient_to</i>, <i>complementary</i>) will be removed with release of version 2.0.</p> <h2>DESCRIPTION</h2>
<p>Graphics::Toolkit::Color, for short <b>GTC</b>, is the top level API of this release and the only package a regular user should be concerned with. Its main purpose is the creation of related colors or sets of them, such as gradients, complements and others. But you can use it also to convert and/or reformat color definitions.</p>
<p>GTC are read only, one color representing objects with no additional dependencies. Create them in many different ways (see &quot;CONSTRUCTOR&quot;). Access its values via methods from section &quot;GETTER&quot;. Measure differences with the &quot;distance&quot; method. &quot;SINGLE-COLOR&quot; methods create one new object that is related to the current one and &quot;COLOR-SETS&quot; methods will create a group of colors, that are not only related to the current color but also have relations between each other. Error messages will appear as return values instead of the expected result.</p>
<p>While this module can understand and output color values to many color spaces, RGB is the (internal) primal one, because GTC is about colors that can be shown on the screen, and these are usually encoded in <i>RGB</i>. Humans access colors on hardware level (eye) in <i>RGB</i>, on cognition level in <i>HSL</i> (brain) and on cultural level (language) with names. Having easy access to all of those plus some color math and many formats should enable you to get the color palette you desire quickly.</p> <h2>CONSTRUCTOR</h2>
<p>There are many options to create a color object. In short you can either use the name of a constant (see &quot;name&quot;) or provide values, which are coordinates in one of several color spaces. The latter are also understood in many formats. From now on any input that the constructor method &quot;new&quot; accepts, is called a <b>color definition</b>.</p> <h3>new({ r =&gt; $r, g =&gt; $g, b =&gt; $b })</h3>
<p>Most clear, flexible and longest input format: a hash with long or short axis names as keys with fitting values. This can be &quot;red&quot;, &quot;green&quot; and &quot;blue&quot; or &quot;r&quot;, &quot;g&quot; and &quot;b&quot; or names from any other color space. Upper or lower case doesn't matter.</p>

<pre>    my $red = Graphics::Toolkit::Color-&gt;new( r =&gt; 255, g =&gt; 0, b =&gt; 0 );
    my $red = Graphics::Toolkit::Color-&gt;new({r =&gt; 255, g =&gt; 0, b =&gt; 0}); # works too
                        ... -&gt;new( Red =&gt; 255, Green =&gt; 0, Blue =&gt; 0);   # also fine
              ... -&gt;new( Hue =&gt; 0, Saturation =&gt; 100, Lightness =&gt; 50 ); # same color
                  ... -&gt;new( Hue =&gt; 0, whiteness =&gt; 0, blackness =&gt; 0 ); # still the same
</pre> <h3>new( [$r, $g, $b] )</h3>
<p>takes a triplet of integer <i>RGB</i> values (red, green and blue : 0 .. 255). They can, but don't have to be put into an ARRAY reference (square brackets). If you want to define a color by values from another color space, you have to prepend the values with the name of a supported color space. Out of range values will be corrected (clamped).</p>

<pre>    my $red = Graphics::Toolkit::Color-&gt;new(         255, 0, 0 );
    my $red = Graphics::Toolkit::Color-&gt;new(        [255, 0, 0]); # does the same
    my $red = Graphics::Toolkit::Color-&gt;new( 'RGB',  255, 0, 0 ); # named ARRAY syntax
    my $red = Graphics::Toolkit::Color-&gt;new(  RGB =&gt; 255, 0, 0 ); # with fat comma
    my $red = Graphics::Toolkit::Color-&gt;new([ RGB =&gt; 255, 0, 0]); # and brackets
    my $red = Graphics::Toolkit::Color-&gt;new(  RGB =&gt;[255, 0, 0]); # separate name and values
    my $red = Graphics::Toolkit::Color-&gt;new(  YUV =&gt;.299,-0.168736, .5); # same color in YUV
</pre> <h3>new('rgb($r,$g,$b)')</h3>
<p>String format that is supported by CSS (<i>css_string</i> format): it starts with the case insensitive color space name (lower case is default), followed by the (optionally with) comma separated values in round braces. The value suffixes that are defined by the color space (<i>'%'</i> in case of <i>HSV</i>) are optional.</p>

<pre>    my $red = Graphics::Toolkit::Color-&gt;new( 'rgb(255 0 0)' );
    my $blue = Graphics::Toolkit::Color-&gt;new( 'hsv(240, 100%, 100%)' );
</pre> <h3>new('rgb: $r, $g, $b')</h3>
<p>String format <i>named_string</i> (good for serialisation) that maximizes readability.</p>

<pre>    my $red = Graphics::Toolkit::Color-&gt;new( 'rgb: 255, 0, 0' );
    my $blue = Graphics::Toolkit::Color-&gt;new( 'HSV: 240, 100, 100' );
</pre> <h3>new('#rgb')</h3>
<p>Color definitions in hexadecimal format as widely used in the web, are also acceptable (<i>RGB</i> only).</p>

<pre>    my $color = Graphics::Toolkit::Color-&gt;new('#FF0000');
    my $color = Graphics::Toolkit::Color-&gt;new('#f00');    # short works too
</pre> <h3>new('name')</h3>
<p>Get a color object by providing a name from the X11, HTML (CSS) or SVG scheme or a Pantone report. UPPER or CamelCase will be normalized to lower case and inserted underscore letters ('_') will be ignored as perl does in numbers (1_000 == 1000). All available names are listed here .</p>

<pre>    my $color = Graphics::Toolkit::Color-&gt;new('Emerald');
    my @names = Graphics::Toolkit::Color::Name::all(); # select from these
</pre> <h3>new('scheme:color')</h3>
<p>Get a color by name from a specific scheme or standard as provided by an external module Graphics::ColorNames::* , which has to be installed separately or with Bundle::Graphics::ColorNames. See all scheme names here . The color name will be normalized as above.</p>

<pre>    my $color = Graphics::Toolkit::Color-&gt;new('SVG:green');
    my @schemes = Graphics::ColorNames::all_schemes();      # look up the installed
</pre> <h3>color</h3>
<p>If writing</p>

<pre>    Graphics::Toolkit::Color-&gt;new( ...);
</pre>
<p>is too much typing work for you or takes up to much space in the code file, import the subroutine &quot;color&quot;, which accepts all the same arguments as &quot;new&quot;.</p>

<pre>    use Graphics::Toolkit::Color qw/color/;
    my $green = color('green');
    my $darkblue = color([20, 20, 250]);
</pre> <h2>GETTER</h2>
<p>giving access to different parts of the objects data.</p> <h3>values</h3>
<p>Returns the numeric values of the color, held by the object. The method accepts five optional, named arguments: &quot;in&quot; (color space), &quot;as&quot; (format), &quot;range&quot;, &quot;precision&quot; and &quot;suffix&quot;. In most cases, only the first one is needed.</p>
<p>When given no arguments, the method returns a list with the integer values: &quot;red&quot;, &quot;green&quot; and &quot;blue&quot; in 0 .. 255 range, since <i>RGB</i> is the default color space of this module.</p>
<p>If one positional argument is provided, the values get converted into the color space of the given name. The same is done when using the named argument &quot;in&quot; (full explanation behind the link). The named argument &quot;range&quot; is also explained in its own section. Please note you have to use the &quot;range&quot; argument only, if you like to deviate from the value ranges defined by the chosen color space.</p>
<p>The maybe most characteristic argument for this method is &quot;as&quot;, which enables all the same formats the constructor method &quot;new&quot; accepts. <i>GTC</i> is built with the design principle of total serialisation. This means: every contructor input format can be reproduced by a getter method and vice versa. These formats are: &quot;list&quot; (default), &quot;named_array&quot;, &quot;hash&quot;, &quot;char_hash&quot;, &quot;named_string&quot;, &quot;css_string&quot;, &quot;array&quot; (RGB only) and &quot;hex_string&quot; (RGB only). The remaining two. &quot;name&quot; and &quot;full:name&quot; are produce by the method &quot;name&quot;. Format names are case insensitive. For more explanations, please see: formats section in GTC::Space::Hub.</p>
<p>&quot;precision&quot; is more exotic argument, but sometimes you need to escape the numeric precision, set by a color spaces definition. For instance &quot;LAB&quot; values will have maximally three decimals, no matter how precise the input was. In case you prefer 4 decimals, just use &quot;precision =&gt; 4&quot;. A zero means no decimals and -1 stands for maximal precision - which can spit out more decimals than you prefer. Different precisions per axis are possible via an ARRAY ref: &quot;precision =&gt; [1,2,3]&quot;.</p>
<p>In same way you can atach a little strings per value by ussing the &quot;suffix&quot; argument. Normally these are percentage signs but in some spaces, where they appear by default you can surpress them by adding &quot;suffix =&gt; ''&quot;</p>

<pre>    $blue-&gt;values();                                    # 0, 0, 255
    $blue-&gt;values( in =&gt; 'RGB', as =&gt; 'list');          # 0, 0, 255 # explicit arguments
    $blue-&gt;values(              as =&gt; 'array');         # [0, 0, 255] - RGB only
    $blue-&gt;values( in =&gt; 'RGB', as =&gt; 'named_array');   # ['RGB', 0, 0, 255]
    $blue-&gt;values( in =&gt; 'RGB', as =&gt; 'hash');          # { red =&gt; 0, green =&gt; 0, blue =&gt; 255}
    $blue-&gt;values( in =&gt; 'RGB', as =&gt; 'char_hash');     # { r =&gt; 0, g =&gt; 0, b =&gt; 255}
    $blue-&gt;values( in =&gt; 'RGB', as =&gt; 'named_string');  # 'rgb: 0, 0, 255'
    $blue-&gt;values( in =&gt; 'RGB', as =&gt; 'css_string');    # 'rgb( 0, 0, 255)'
    $blue-&gt;values(              as =&gt; 'hex_string');    # '#0000ff' - RGB only
    $blue-&gt;values(           range =&gt; 2**16 );          # 0, 0, 65536
    $blue-&gt;values('HSL');                               # 240, 100, 50
    $blue-&gt;values( in =&gt; 'HSL',suffix =&gt; ['', '%','%']);# 240, '100%', '50%'
    $blue-&gt;values( in =&gt; 'HSB',  as =&gt; 'hash')-&gt;{'hue'};# 240
   ($blue-&gt;values( 'HSB'))[0];                          # 240
    $blue-&gt;values( in =&gt; 'XYZ', range =&gt; 1, precision =&gt; 2);# normalized, 2 decimals max.
</pre> <h3>name</h3>
<p>Returns the normalized name string (lower case, without <i>'_'</i>) that represents the <i>RGB</i> values of this color in the default color scheme, which is <i>X11</i> + <i>HTML</i> (<i>SVG</i>) + <i>Pantone report</i> (see all names). These are the same which can be used with &quot;new('name')&quot;.</p>
<p>Alternatively you may provide named arguments or one positional argument, which is the same as the named argument &quot;from&quot;. That required a name of a color schemes, as listed here. You also can submit a list thereof inside a ARRRAY ref which also dictates the order of resulting color names. Please note that all color schemes, except the default one, depend on external modules, which have to be installed separately or via Bundle::Graphics::ColorNames. If you try to use a scheme from a not installed module your will get an error message instead of a color name. You can also create your custom color naming scheme via Graphics::Toolkit::Color::Name::Scheme.</p>
<p>The second named argument is &quot;all&quot;, which needs to be a perly boolean. It defaults to false. But if set to 1, you will get a list of all names that are associated with the current values. There will be no duplicates, when several schemes are searched.</p>
<p>A third named argument is &quot;full&quot; - also needing a perly boolean that defaults to false. When set &quot;true&quot; (1), the schema name becomes part of the returned color name as in 'SVG:red'. These full names are also accepted by the constructor.</p>
<p>The fourth named argument is &quot;distance&quot;, which means the same thing as in &quot;distance&quot; and it defaults to zero. It is most useful in combinataion with &quot;all&quot; to get all color names that are within a certain distance.</p>

<pre>    $blue-&gt;name();                                   # 'blue'
    $blue-&gt;name('SVG');                              # 'blue'
    $blue-&gt;name( from =&gt; [qw/CSS X/], all =&gt; 1);     # 'blue', 'blue1'
    $blue-&gt;name( from =&gt; 'CSS', full =&gt; 1);          # 'CSS:blue'
    $blue-&gt;name( distance =&gt; 3, all =&gt; 1) ;          # all names within the distance
</pre> <h3>closest_name</h3>
<p>Returns in scalar context a color name, which has the shortest &quot;distance&quot; in <i>RGB</i>nto the current color. In list context, you get additionally the just mentioned distance as a second return value. This method works almost identically as method &quot;name&quot;, but guarantees a none empty result, unless invoking a unusually empty color scheme.</p>
<p>All arguments work as mentioned above, only here is no &quot;distance&quot; argument. The only difference is (due to the second return value), multiple names (when requested) have to come in the form of an ARRAY as the first return value.</p>

<pre>    my $name = $red_like-&gt;closest_name;              # closest name in default scheme
    my $name = $red_like-&gt;closest_name('HTML');      # closest HTML constant
    ($red_name, $distance) = $red_like-&gt;closest_name( from =&gt; 'Pantone', all =&gt; 1 );
</pre> <h3>distance</h3>
<p>Is a floating point number that measures the Euclidean distance between two colors, which represent two points in a color space. One color is the calling object itself and the second one has to be provided as either the only argument or the named argument &quot;to&quot;, which is the only required one.</p>
<p>The &quot;distance&quot; is measured in <i>RGB</i> color space unless told otherwise by the argument &quot;in&quot;. Please use the <i>OKLAB</i> or <i>CIELUV</i> space, if you are interested in getting a result that matches the human perception.</p>
<p>The third argument is named &quot;select&quot;. It's useful if you want to regard only certain dimensions (axis - long and short axis names are accepted). For instance if you want to know only the difference in brightness between two colors, you type &quot;select =&gt; 'lightness'&quot; or &quot;select =&gt; 'l'&quot;. This naturally works only if you did also choose <i>HSL</i> as a color space or something similar that has a &quot;lightness&quot; axis like <i>LAB</i> or <i>OKLAB</i>. The &quot;select&quot; argument accepts a string or an ARRAY with several axis names, which can also repeat. For instance there is a formula to compute distances in RGB that weights the squared value delta's: &quot;$distance = sqrt( 3 * delta_red**2 + 4 * delta_green**2 + 2 * delta_blue**2)&quot;. You can recreate that formula by typing &quot;select =&gt; [qw/ r r r g g g g b b/]&quot;</p>
<p>The last argument is named &quot;range&quot;, which can change the result drasticly.</p>

<pre>    my $d = $blue-&gt;distance( 'lapisblue' );                 # how close is blue to lapis?
    $d = $blue-&gt;distance( to =&gt; 'airyblue', select =&gt; 'b'); # have they the same amount of blue?
    $d = $color-&gt;distance( to =&gt; $c2, in =&gt; 'HSL', select =&gt; 'hue' );  # same hue?
    $d = $color-&gt;distance( to =&gt; $c2, range =&gt; 'normal' );  # distance with values in 0 .. 1 range
    $d = $color-&gt;distance( to =&gt; $c2, select =&gt; [qw/r g b b/]); # double the weight of blue value differences
</pre> <h2>SINGLE COLOR</h2>
<p>These methods generate one new color object that is related to the calling object (invocant). You might expect that methods like &quot;set_value&quot; change the values of the invocant, but GTC objects are as mentioned in the &quot;DESCRIPTION&quot; read only. That supports a more functional programming style as well as method stacking like:</p>

<pre>    $color-&gt;add_value( saturation =&gt; 5)-&gt;invert-&gt;mix( to =&gt; 'green');
</pre> <h3>set_value</h3>
<p>Creates a new GTC color object that shares some values with the current one, but differs in others. The altered values are provided as absoltue numbers. If the resulting color will be outside of the given color space, the values will be clamped so it will become a regular color of that space.</p>
<p>The axis of all supported color spaces have long and short names. For instance <i>HSL</i> has <i>hue</i>, <i>sturation</i> and <i>lightness</i>. The short equivalents are <i>h</i>, <i>s</i> and <i>l</i>. This method accepts these axis names as named arguments and disregards if characters are written upper or lower case. This method can not work, if you mix axis names from different spaces or choose one axis more than once. One solvable issue is when axis in different spaces have the same name. For instance <i>HSL</i> and <i>HSV</i> have a <i>saturation</i> axis. To disambiguate you can add the named argument &quot;in&quot;.</p>

<pre>    my $blue = $black-&gt;set_value( blue =&gt; 255 );              # same as #0000ff
    my $pale_blue = $blue-&gt;set_value( saturation =&gt; 50 );        # -&gt;( s =&gt; 50) works too
    my $color = $blue-&gt;set_value( saturation =&gt; 50, in =&gt; 'HSV' );  # previous was HSL
</pre> <h3>add_value</h3>
<p>Creates a new GTC color object that shares some values with the current one, but differs in others. The altered values are provided relative to the current ones. The rest works as described in &quot;set_value&quot;. This method was mainly created to get lighter, darker or more saturated colors by using it like:</p>

<pre>    my $blue = Graphics::Toolkit::Color-&gt;new('blue');
    my $darkblue = $blue-&gt;add_value( Lightness =&gt; -25 );  # get a darker tone
    my $blue2 = $blue-&gt;add_value( blue =&gt; 10 );           # bluer than blue ?
    my $blue3 = $blue-&gt;add_value( l =&gt; 10, in =&gt; 'LAB' ); # lighter color according CIELAB
</pre> <h3>mix</h3>
<p>Create a new GTC object, that has the average values between the calling object and another color (or several colors). It accepts three named arguments: &quot;to&quot;, &quot;amount&quot; and &quot;in&quot;, but only the first one is required.</p>
<p>&quot;to&quot; works like in other methods, with the exception that it also accepts an ARRAY ref (square brackets) with several color definitions.</p>
<p>Per default <i>mix</i> computes a 50-50 (1:1) mix. In order to change that, employ the &quot;amount&quot; argument, which is the weight the mixed in color(s) get, counted in percentages. The remaining percentage to 100 is the weight of the color, held by the caller object. This would be naturally nothing, if the &quot;amount&quot; is greater than hundret, which is especially something to consider, if mixing more than two colors. Then both &quot;to&quot; and &quot;amount&quot; have to get an array of colors and respectively their amounts (same order). Obviously both arrays MUST have the same length. If the sum of amounts is greater than 100 the original color is ignored but the weight ratios will be kept. You may actually give &quot;amount&quot; a scalar value while mixing a list of colors. Then the amount is applied to every color mentioned under the &quot;to&quot; argument. In this case you go over the sum of 100% very quickly.</p>

<pre>    $blue-&gt;mix( 'silver');                                         # 50% silver, 50% blue
    $blue-&gt;mix( to =&gt; 'silver', amount =&gt; 60 );                    # 60% silver, 40% blue
    $blue-&gt;mix( to =&gt; [qw/silver green/], amount =&gt; [10, 20]);     # 10% silver, 20% green, 70% blue
    $blue-&gt;mix( to =&gt; [qw/silver green/] );                        # 50% silver, 50% green
    $blue-&gt;mix( to =&gt; {H =&gt; 240, S =&gt;100, L =&gt; 50}, in =&gt; 'RGB' ); # teal
</pre> <h3>invert</h3>
<p>Computes the a new color object, where all values are inverted according to the ranges of the chosen color space (see &quot;in&quot;). It takes only one optional, positional argument, a space name.</p>

<pre>    my $black = $white-&gt;invert();         # to state the obvious
    my $blue = $yellow-&gt;invert( 'LUV' );  # invert in LUV space
    $yellow-&gt;invert( in =&gt; 'LUV' );       # would work too
</pre> <h2>COLOR SETS</h2>
<p>construct several interrelated color objects at once.</p> <h3>complement</h3>
<p>Creates a set of complementary colors (GTC objects), which will be computed in <i>HSL</i> color space. The method accepts three optional, named arguments: &quot;steps&quot; and &quot;tilt&quot; and &quot;target&quot;. But if none are provided, THE (one) complementary color will be produced.</p>
<p>One singular, positional argument defines the number of produced colors, same as the named argument &quot;steps&quot; would have. If you want to get 'triadic' colors, choose 3 as an argument for &quot;steps&quot; - 4 would get you the 'tetradic' colors, .... and so on. The given color is always the last in the row of produced complementary colors.</p>
<p>If you need split-complementary colors, just use the &quot;tilt&quot; argument, which defaults to zero. Without any tilt, complementary colors are equally distanced dots on a horizontal circle around the vertical, central column in <i>HSL</i> space. In other words: complementary colors have all the same 'saturation' (distance from the column) and 'lightness' (height). They differ only in 'hue' (position on the circle). The given color and its (THE) complement sit on opposite sides of the circle. The greater the &quot;tilt&quot; amount, the more these colors (minus the given one) will move on the circle toward THE complement and vice versa. What is traditionally meant by split-complementary colors you will get here with a &quot;tilt&quot; factor of around 3.42 and three &quot;steps&quot; or a &quot;tilt&quot; of 1.585 and four &quot;steps&quot; (depending on if you need THE complement also in your set).</p>
<p>To get an even greater variety of complementary colors, you can use &quot;target&quot; argument and move around THE complement and thus shape the circle in all three directions. &quot;hue&quot; (or &quot;h&quot;) values move it circularly &quot;saturation&quot; (or &quot;s&quot;) move it away or negative values toward the central column and &quot;lightness&quot; (or &quot;l&quot;) move it up and down.</p>

<pre>    my @colors = $c-&gt;complement( 4 );                       # 'tetradic' colors
    my @colors = $c-&gt;complement( steps =&gt; 4, tilt =&gt; 4 );   # split-complementary colors
    my @colors = $c-&gt;complement( steps =&gt; 3, tilt =&gt; { move =&gt; 2, target =&gt; {l =&gt; -10}} );
    my @colors = $c-&gt;complement( steps =&gt; 3, tilt =&gt; { move =&gt; 2,
                                                     target =&gt; { h =&gt; 20, s=&gt; -5, l =&gt; -10 } });
</pre> <h3>gradient</h3>
<p>Creates a gradient (a list of color objects that build a transition) between the current color held by the object and a second color, provided by the named argument &quot;to&quot;, which is required. Optionally &quot;to&quot; accepts an ARRAY ref (square braces) with a list of colors in order to create the most fancy, custom and nonlinear gradients.</p>
<p>Also required is the named argument &quot;steps&quot;, which is the gradient length or count of colors, which are part of this gradient. Included in there are the start color (given by this object) and end color (given with &quot;to&quot;).</p>
<p>The optional, floating point valued argument &quot;tilt&quot; makes the gradient skewed toward one or the other end. Default is zero, which results in a linear, uniform transition between start and stop. Greater values of the argument let the color change rate start small, steadily getting bigger. Negative values work vice versa. The bigger the absolute numeric value the bigger the effect. Please have in mind that values over 2 result is a very strong tilt.</p>
<p>Optional is the named argument &quot;in&quot; (color space - details behind link). Tip: use &quot;oklab&quot; and &quot;cieluv&quot; spaces for visually smooth gradients.</p>

<pre>    # we turn to grey
    my @colors = $c-&gt;gradient( to =&gt; $grey, steps =&gt; 5);
    # none linear gradient in HSL space :
    @colors = $c1-&gt;gradient( to =&gt;[14,10,222], steps =&gt; 10, tilt =&gt; 1, in =&gt; 'HSL' );
    @colors = $c1-&gt;gradient( to =&gt;['blue', 'brown', {h =&gt; 30, s =&gt; 44, l =&gt; 50}] );
</pre> <h3>cluster</h3>
<p>Computes a set of colors that are all similar but not the same. The method accepts three named arguments: &quot;radius&quot;, &quot;distance&quot; and &quot;in&quot;, of which the first two are required.</p>
<p>The produced colors form a ball or cuboid in a color space around the given color, depending on what the argument &quot;radius&quot; got. If it is a single number, it will be a ball with the given radius. If it is an ARRAY of values you get the a cuboid with the given dimensions.</p>
<p>The minimal distance between any two colors of a cluster is set by the &quot;minimal_distance&quot; argument, which is computed the same way as the method &quot;distance&quot;, in has a short alias &quot;min_d&quot;. In a cuboid shaped cluster- the colors will form a cubic grid - inside the ball shaped cluster they form a cuboctahedral grid, which is packed tighter, but still obeys the minimal distance.</p>

<pre>    my @blues = $blue-&gt;cluster( radius =&gt; 4, minimal_distance =&gt; 0.3 );
    my @c = $color-&gt;cluster( r =&gt; [2,2,3], min_d =&gt; 0.4, in =&gt; YUV );
</pre> <h2>ARGUMENTS</h2>
<p>Some named arguments of the above listed methods reappear in several methods. Thus they are explained here once. Please note that you must NOT wrap the named args in curly braces (HASH ref).</p> <h3>in</h3>
<p>The named argument <i>in</i> expects the name of a color space as listed here. The default color space in this module is <i>RGB</i>. Depending on the chosen space, the results of all methods can be very different, since colors are arranged there very differently and have different distances to each other. Some colors might not even exist in some spaces.</p> <h3>range</h3>
<p>Every color space comes with range definitions for its values. For instance <i>red</i>, <i>green</i> and <i>blue</i> in <i>RGB</i> go usually from zero to 255 (0..255). In order to change that, many methods accept the named argument &quot;range&quot;. When only one interger value provided, it changes the upper bound on all three axis and as lower bound is assumed zero. Let's say you need <i>RGB16</i> values with a range of 0 .. 65536, then you type &quot;range =&gt; 65536&quot; or &quot;range =&gt; 2**16&quot;.</p>
<p>If you provide an ARRAY ref you can change the upper bounds of all axis individually and in order to change even the lower boundaries, use ARRAY refs even inside that. For instance in &quot;HSL&quot; the &quot;hue&quot; is normally 0 .. 359 and the other two axis are 0 .. 100. In order to set &quot;hue&quot; to -100 .. 100 but keep the other two untouched you would have to insert: &quot;range =&gt; [[-100,100],100,100]&quot;.</p> <h3>to</h3>
<p>This argument receives a second or target color. It may come in form of another GTC object or a color definition that is acceptable to the constructor. But it has to be a scalar (string or (HASH) reference), not a value list or hash.</p> <h2>SEE ALSO</h2>
<ul> <li>Color::Scheme</li> <li>Graphics::ColorUtils</li> <li>Color::Fade</li> <li>Graphics::Color</li> <li>Graphics::ColorObject</li> <li>Color::Calc</li> <li>Convert::Color</li> <li>Color::Similarity</li>
</ul> <h2>ACKNOWLEDGEMENT</h2>
<p>These people contributed by providing patches, bug reports and useful comments:</p>
<ul> <li>Petr Pisar (ppisar)</li> <li>Slaven Rezic (srezic)</li> <li>Gabor Szabo (szabgab)</li> <li>Gene Boggs (GENE)</li> <li>Stefan Reddig (sreagle)</li>
</ul> <h2>AUTHOR</h2>
<p>Herbert Breunung, &lt;lichtkind@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2025 Herbert Breunung.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
