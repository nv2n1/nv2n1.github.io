---
title: "bzw(5)"
name: "bzw"
section: "5"
letter: "b"
url: "/docs/linux/man/5-bzw/"
description: "bzw – BZFlag world file format"
---

<p>bzw – BZFlag world file format</p> <h2>DESCRIPTION</h2>
<p>The BZFlag world file format describes a world environment that is used by the BZFlag game server, bzfs. <i>X BZW file format</i></p>
<p>The BZFlag world file format describes and environment that includes the game map, physical world attributes, and automatic world weapons. The map may contain a variety of &quot;obstacles&quot; like buildings, pyramids, and meshes. These obstacles make up the world that the BZFlag tanks will drive around in. Map attributes may be set to create worlds of various sizes, the default size is 800x800.</p>
<dl> 
<dt>Here is small example world:</dt> 

</dl>
<p># simple world containing a box, pyramid, and mesh <br/> <b>world</b> <br/> <b> name</b> Simple World <br/> <b> size</b> 100.0 <br/> <b>end</b> <br/> <b>box</b> <br/> <b> position</b> -20 -20 0 <br/> <b> size</b> 10 20 10 <br/> <b>end</b> <br/> <b>pyramid</b> <br/> <b> position</b> 20 20 0 <br/> <b> size</b> 10 10 20 <br/> <b>end</b> <br/> <b>mesh</b> <br/> <b> vertex</b> -10 0 0 <br/> <b> vertex</b> 10 0 0 <br/> <b> vertex</b> 0 10 0 <br/> <b> face</b> <br/> <b> vertices</b> 0 1 2 <br/> <b> endface</b> <br/> <b>end</b> <br/>
</p>
<p>The .bzw file is a plain text file with a relatively simple file format. The format of this text file consists of any number of objects listed in any order (except that physics, textureMatrix, dynamicColor, and material must come before they are referenced) separated by newlines and grouped into blocks of types. The list of world types consists of: <br/> <b>world</b> <br/> <b>options</b> <br/> <b>waterLevel</b> <br/> <b>dynamicColor</b> <br/> <b>textureMatrix</b> <br/> <b>transform</b> <br/> <b>material</b> <br/> <b>physics</b> <br/> <b>define</b> <br/> <b>group</b> <br/> <b>mesh</b> <br/> <b>meshbox</b> <br/> <b>meshpyr</b> <br/> <b>arc</b> <br/> <b>cone</b> <br/> <b>sphere</b> <br/> <b>tetra</b> <br/> <b>box</b> <br/> <b>pyramid</b> <br/> <b>link</b> <br/> <b>teleporter</b> <br/> <b>base</b> <br/> <b>weapon</b> <br/> <b>zone</b></p>
<p>Each object is described by placing the type on one line, the word <i>end</i> on a following line, and a list of attributes for that object, one per line, in between. The exceptions to the rule are <i>define</i> and <i>face</i>, which are concluded with <i>enddef</i> and <i>endface</i>. Attributes may be listed in any order. Attributes have default values, and if that is good enough, the attribute need not be listed.</p>
<p>Words are always specified in lowercase. Line comments can be specified by placing a # sign at the start of the line.</p>
<p>For documentation purposes, you can tag each object by adding a name attribute. There is no set limit to the number of times you may use any of the objects except for the world, options, and waterLevel objects, they can only be specified once. The options object contains command line arguments that are used to configure the server's game mode, but can not contain server specific options such as -p, -passwd, and -conf.</p>
<p>In the following examples, the values are the defaults.</p>
<p><b>The World object</b> <br/> Header for the world.</p>
<p><b>world</b> <br/> <b> name</b> example_world <br/> <b> size</b> 400.0 <br/> <b> flagHeight</b> 10.0 <br/> <b>end</b></p>
<p><b>The Options object</b> <br/> A world file interface for setting command line options for BZFS.</p>
<p><b>options</b> <br/> -set _tankSpeed 36 <br/> -j +r -ms 3 <br/> +f GM{5} +f SW{5} <br/> <b>end</b></p>

<p><b>The Water Level object</b> <br/> Sets how high the water is, in a matter of units.</p>
<p><b>waterLevel</b> <br/> <b> name</b> example_waterlevel <br/> <b> height</b> -1.0 # anything below 0 turns it off <br/> <b>end</b></p>

<p><b>The Group Definition object</b> <br/> Defines a group, which may include other group instances <br/> This does not place any objects into the world, a group instance must be used to generate world objects from a group definition.</p>
<p><b>define</b> &lt;example_groupdef&gt; <br/> # You can add any object to a group definition, <br/> # except for the following types: <br/> # textureMatrix <br/> # dynamicColor <br/> # material <br/> # physics <br/> # links <br/> # weapon <br/> # zone <br/> <b>enddef</b></p>

<p><b>The Group Instantiation object</b> <br/> Instantiates a group, and possibly modifies subobjects</p>
<p><b>group</b> &lt;example_groupdef&gt; # a valid group definition reference <br/> <b> shift</b> 0 0 0 # (<b>repeatable</b>) <br/> <b> scale</b> 1 1 1 # (<b>repeatable</b>) <br/> <b> shear</b> 0 0 0 # (<b>repeatable</b>) <br/> <b> spin</b> angle nx ny nz # (<b>repeatable</b>) <br/> # angle degrees about vector n <br/> <b> team</b> 0 # change all base colors within group <br/> <b> tint</b> 1 1 1 1 # hierarchically tints objects within this group <br/> <b> drivethrough</b> # make all subobjects drivethrough <br/> <b> shootthrough</b> # make all subobjects shootthrough <br/> <b> ricochet </b> # make all subobjects ricochet <b> phydrv</b> example_phydrv # reassign any valid physics drivers <br/> <b> matref</b> example_material # set material properties</p>
<p> <br/> # (except for the color) <br/> <b> matswap</b> oldMat newMat #replace a given material in the instance <br/> <b>end</b></p>

<p><b>The Dynamic Color object</b></p>
<p><b>dynamicColor</b> <br/> <b> name</b> example_dyncol <br/> # there are 4 channels that can be modified: <br/> # <b>red</b>, <b>green</b>, <b>blue</b>, <b>alpha</b> <br/> # there are 5 types of commands per channel: <br/> # <b>limits</b>, <b>sinusoid</b>, <b>clampUp</b>, <b>clampDown</b>, <b>sequence</b> <br/> # except for &quot;limits&quot; and &quot;sequence&quot;, the commands are <b>repeatable</b> <br/> # if a sequence is used, then clampUps and clampDowns have no effect <br/> # sequences can use three states (0, 1, 2). <br/> # 0 - equivalent to an active clampDown <br/> # 1 - equivalent to no clamps <br/> # 2 - equivalent to an active clampUp <br/> # if both clampUp and clampDown are active, the value is (min+max)/2 <br/> # the sinusoid function starts at the max value <br/> # the sum of a channel's sinusoids is clamped between 0 and 1 <br/> <b> red limits</b> 0 1 # min/max limits <br/> <b> green sinusoid</b> 0.1 0 0.25 # period, offset, weight <br/> <b> blue clampUp</b> 0.1 0 0.75 # period, offset, width <br/> <b> alpha clampDown</b> 0.2 0.5 0.5 # period, offset, width <br/> <b> red sequence</b> 0.0 0.0 2 0 1 1 2 0 ... # period, offset, list of states <br/> <b>end</b></p>

<p><b>The Texture Matrix object</b></p>
<p><b>textureMatrix</b> <br/> <b> name</b> example_texmat <br/> <b> scale</b> 0.0 0.0 1.0 1.0 # u/v freqs, u/v scales <br/> <b> spin</b> 0.0 # rotation freq <br/> <b> shift</b> 0.0 0.0 # u/v freqs <br/> <b> center</b> 0.5 0.5 # dynamic u/v center (for spin and scale) <br/> <b> fixedscale</b> 0.0 0.0 # time invariant u/v scale <br/> <b> fixedspin</b> 0.0 # time invariant rotation <br/> <b> fixedshift</b> 0.0 0.0 # time invariant u/v shift <br/> <b>end</b></p>

<p><b>Material Properties</b></p>
<p>Material properties may be set on several types of objects, including meshes, mesh faces, arcs, cones, spheres, and tetras. Here are the properties:</p>
<p><b>material</b> <br/> <b> name</b> example_material <br/> <b> resetmat</b> # restore default values <br/> <b> matref</b> material_name # copy another material's properties <br/> <b> ambient</b> 0.2 0.2 0.2 1.0 # ambient color <br/> <b> diffuse</b> 1.0 1.0 1.0 1.0 # diffuse color (<b>main color</b>) <br/> <b> color</b> 1.0 1.0 1.0 1.0 # synonym for 'diffuse' <br/> <b> specular</b> 0.0 0.0 0.0 1.0 # specular color <br/> <b> emission</b> 0.0 0.0 0.0 1.0 # emission color <br/> <b> shininess</b> 0.0 # shininess (0.0 – 128.0) <br/> <b> texture</b> filename # set working texture <br/> # - non-interlaced PNG <br/> # - http:// or ftp:// hyperlinks can be used (no spaces) <br/> # - BZFlag default texture names can be used (.png not required) <br/> <b> addtexture</b> filename # add texture <br/> <b> notextures</b> # specify that no textures are to be used <br/> <b> notexalpha</b> # don't use the texture's alpha channel <br/> <b> notexcolor</b> # the color is not applied to the texture <br/> # if a texture is specified, but not found, the default texture <br/> # will be used. if the default texture is also not available, then <br/> # the color will be used (untextured) <br/> <b> spheremap</b> # use spherical texture coordinate mapping <br/> <b> texmat</b> -1 # texture matrix (-1 for none) <br/> <b> dyncol</b> -1 # dynamic color (-1 for none) <br/> <b> noradar</b> # do not display on radar (except normal mode) <br/> <b> noshadow</b> # do not render shadows <br/> <b> noculling</b> # do not cull by face winding (double-sided) <br/> <b> nosorting</b> # do not do front-to-back alpha sorting <br/> <b> nolighting</b> # disable lighting <br/> <b> alphathresh 0.0</b> # alpha thresholding value <br/> <b> groupalpha</b> # sort translucent faces as a group <br/> <b> occluder</b> # faces with this material will occlude <br/> <b>end</b></p>

<p><b>The Physics Driver object</b></p>
<p><b>physics</b> <br/> <b> name</b> example_phydrv <br/> <b> linear</b> 0.0 0.0 0.0 # x/y/z linear velocities <br/> <b> angular</b> 0.0 0.0 0.0 # rotation freq, x/y coordinates <br/> <b> slide</b> 0.0 # time until max velocity (&gt; 0.0 enables) <br/> <b> death</b> Message goes here. <br/> # the 'death' property requires a non-blank message <br/> <b>end</b></p>

<p><b>The Mesh object</b></p>
<p><b>mesh</b> <br/> <b> name</b> example_mesh <br/> # Material properties applied to a mesh apply to all faces <br/> # that follow the setting. Mesh faces will alter their own <br/> # properties without affecting the state of the mesh properties. <br/> # The same pattern is used to apply physics drivers. <br/> <b> vertex</b> 100 200 300 # add a vertex (<b>repeatable</b>) <br/> <b> normal</b> 1.0 0 0 # add a normal (<b>repeatable</b>) <br/> <b> texcoord</b> 0.1 0.75 # add a texture coordinate (<b>repeatable</b>) <br/> <b> inside</b> 5.5 4.5 1.2 # add an inside point (<b>repeatable</b>) <br/> <b> outside</b> 0 0 1000 # add an outside point (<b>repeatable</b>) <br/> <b> shift</b> 0 0 0 # (<b>repeatable</b>) <br/> <b> scale</b> 1 1 1 # (<b>repeatable</b>) <br/> <b> shear</b> 0 0 0 # (<b>repeatable</b>) <br/> <b> spin</b> angle nx ny nz # (<b>repeatable</b>) <br/> <b> phydrv</b> example_phydrv # assign a physics driver <br/> <b> smoothbounce</b> # ricochets use normals <br/> <b> noclusters</b> # render each mesh face individually <br/> <b> face</b> # start a face (<b>repeatable</b>) <br/> # the front-face winding is counter-clockwise <br/> <b> vertices</b> 1 4 0 3 5 # list of vertices (requires at least three) <br/> <b> normals</b> 2 6 0 4 7 # list of normals (optional) <br/> <b> texcoords</b> 0 3 2 4 9 # list of texture coordinates (optional) <br/> <b> phydrv</b> example_phydrv # assign a physics driver <br/> <b> endface</b> # end the face <br/> # <br/> # This next element can be added to increase the rendering speed <br/> # of the mesh object. If the client is capable of using this data, <br/> # then it is used to draw the mesh instead of the face information. <br/> # <br/> <b> drawInfo</b> <br/> <b> dlist</b> # display list for all material sets <br/> <b> decorative</b> # older clients with not see this mesh <br/> <b> angvel</b> &lt;degrees/sec&gt; # rotation about initial Z axis <br/> <b> extents</b> &lt;minX&gt; &lt;minY&gt; &lt;minZ&gt; &lt;maxX&gt; &lt;maxY&gt; &lt;maxZ&gt; <br/> <b> sphere</b> &lt;x&gt; &lt;y&gt; &lt;z&gt; &lt;radiusSquared&gt; <br/> <b> corner</b> &lt;v&gt; &lt;n&gt; &lt;t&gt; (<b>repeatable</b>) <br/> <b> vertex</b> 0.0 0.0 0.0 (<b>repeatable</b>) <br/> <b> normal</b> 0.0 0.0 0.0 (<b>repeatable</b>) <br/> <b> texcoord</b> 0.0 0.0 (<b>repeatable</b>) <br/> <b> lod</b> (<b>repeatable</b>) <br/> <b> lengthPerPixel</b> &lt;value&gt; <br/> <b> matref</b> &lt;name&gt; (<b>repeatable</b>) <br/> <b> dlist</b> # display list for this material set <br/> <b> sphere</b> &lt;x&gt; &lt;y&gt; &lt;z&gt; &lt;radiusSquared&gt; <br/> <b> points</b> 0 (<b>repeatable</b>) <br/> <b> lines</b> 0 1 (<b>repeatable</b>) <br/> <b> lineloop</b> 0 1 (<b>repeatable</b>) <br/> <b> linestrip</b> 0 1 (<b>repeatable</b>) <br/> <b> tris</b> 0 1 2 (<b>repeatable</b>) <br/> <b> tristrip</b> 0 1 2 (<b>repeatable</b>) <br/> <b> trifan</b> 0 1 2 (<b>repeatable</b>) <br/> <b> quads</b> 0 1 2 3 (<b>repeatable</b>) <br/> <b> quadstrip</b> 0 1 2 3 (<b>repeatable</b>) <br/> <b> polygon</b> 0 1 2 (<b>repeatable</b>) <br/> <b> end</b> # matref <br/> <b> end</b> # lod <br/> <b> end</b> # drawInfo <br/> <b>end</b> # mesh</p>

<p><b>The Arc object</b></p>
<p><b>arc</b> <br/> <b> name</b> example_arc <br/> <b> divisions 16</b> # number of subdivisions <br/> <b> flatshading</b> # flat shading (smooth is default) <br/> <b> angle 360</b> # the sweep angle <br/> <b> ratio 1</b> # (outrad - inrad) / outrad <br/> <b> position</b> 0.0 0.0 0.0 <br/> <b> size</b> 10 10 10 <br/> <b> rotation</b> 0.0 <br/> <b> shift</b> 0 0 0 # (<b>repeatable</b>) <br/> <b> scale</b> 1 1 1 # (<b>repeatable</b>) <br/> <b> shear</b> 0 0 0 # (<b>repeatable</b>) <br/> <b> spin</b> angle nx ny nz # (<b>repeatable</b>) <br/> <b> phydrv</b> example_phydrv # assign a physics driver <br/> <b> smoothbounce</b> # ricochets use normals <br/> <b>end</b></p>

<p><b>The Cone object</b></p>
<p><b>cone</b> <br/> <b> name</b> example_cone <br/> <b> divisions 16</b> # number of subdivisions <br/> <b> flatshading</b> # flat shading (smooth is default) <br/> <b> angle 360</b> # the sweep angle <br/> <b> position</b> 0.0 0.0 0.0 <br/> <b> size</b> 10 10 10 <br/> <b> rotation</b> 0.0 <br/> <b> shift</b> 0 0 0 # (<b>repeatable</b>) <br/> <b> scale</b> 1 1 1 # (<b>repeatable</b>) <br/> <b> shear</b> 0 0 0 # (<b>repeatable</b>) <br/> <b> spin</b> angle nx ny nz # (<b>repeatable</b>) <br/> <b> phydrv</b> example_phydrv # assign a physics driver <br/> <b> smoothbounce</b> # ricochets use normals <br/> <b>end</b></p>

<p><b>The Sphere object</b></p>
<p><b>sphere</b> <br/> <b> name</b> example_sphere <br/> <b> divisions 4</b> # number of subdivisions <br/> <b> flatshading</b> # flat shading (smooth is default) <br/> <b> position</b> 0.0 0.0 10.0 <br/> <b> size</b> 10 10 10 <br/> <b> radius 10</b> # sets all size values to this value <br/> <b> rotation</b> 0.0 <br/> <b> shift</b> 0 0 0 # (<b>repeatable</b>) <br/> <b> scale</b> 1 1 1 # (<b>repeatable</b>) <br/> <b> shear</b> 0 0 0 # (<b>repeatable</b>) <br/> <b> spin</b> angle nx ny nz # (<b>repeatable</b>) <br/> <b> phydrv</b> example_phydrv # assign a physics driver <br/> <b> smoothbounce</b> # ricochets use normals <br/> <b>end</b></p>

<p><b>The Tetrahedron object</b></p>
<p><b>tetra</b> <br/> <b> name</b> example_tetra <br/> # there must always be 4 vertices <br/> <b> vertex</b> -10.0 -5.0 0.0 <br/> <b> vertex</b> +10.0 -5.0 0.0 <br/> <b> vertex</b> 0.0 10.0 0.0 <br/> <b> vertex</b> 0.0 5.0 10.0 <br/> <b> shift</b> 0 0 0 # (<b>repeatable</b>) <br/> <b> scale</b> 1 1 1 # (<b>repeatable</b>) <br/> <b> shear</b> 0 0 0 # (<b>repeatable</b>) <br/> <b> spin</b> angle nx ny nz # (<b>repeatable</b>) <br/> <b>end</b></p>

<p><b>The Box object</b> <br/> Adds a simple block.</p>
<p><b>box</b> <br/> <b> name</b> example_box <br/> <b> position</b> 0.0 0.0 0.0 <br/> <b> size</b> 30.0 30.0 9.42 <br/> <b> rotation</b> 0.0 <br/> <b>end</b></p>

<p><b>The Pyramid object</b> <br/> Adds a triangular shaped object.</p>
<p><b>pyramid</b> <br/> <b> name</b> example_pyramid <br/> <b> position</b> 0.0 0.0 0.0 <br/> <b> size</b> 8.2 8.2 10.25 <br/> <b> rotation</b> 0.0 <br/> <b>end</b></p>

<p><b>The Teleporter object</b> <br/> Adds an object that places a tank at another teleporter in a different area when ran through.</p>
<p><b>teleporter</b> [name] <br/> # the [name] tag is used for linkage <br/> <b> name</b> example_teleporter <br/> <b> position</b> 0.0 0.0 0.0 <br/> <b> size</b> 5.06 4.48 20.16 <br/> <b> rotation</b> 0.0 <br/> <b> border</b> 1.12 <br/> <b>end</b></p>

<p><b>The Link object</b> <br/> Adds a route to teleport a tank between two teleporters.</p>
<p># Teleporter names are terminated with either :f (forward) <br/> # or :b (backwards). The forwards link points to 0 degrees, <br/> # and the backwards link points to 180. Links are made by <br/> # pattern matching the teleporter names. The '*' and '?' <br/> # globbing characters can be used to make multiple matches. <br/> # If there are multiple matches for the &quot;to&quot; link, then the <br/> # destination will be selected randomly between the matches. <br/> # in-game.</p>
<p># NOTE: bzfs -d -d -d -d will print the linkage table.</p>
<p><b>link</b> <br/> <b> name</b> example_link <br/> # this will link all teleporters randomly to all other teleporters <br/> <b> from</b> * <br/> <b> to</b> * <br/> <b>end</b></p>
<p># or, to link between known teleporters examp_tele1(front) and examp_tele2(back)</p>
<p><b>link</b> <br/> <b> name</b> example_realLink <br/> <b> from</b> examp_tele1:f <br/> <b> to</b> examp_tele2:b <br/> <b>end</b></p>

<p><b>The Base object</b> <br/> Creates a team base where the corresponding team's flag is stored. The oncap option will fire a world weapon of the specified type when the team flag for this base is captured.</p>
<p><b>base</b> <br/> <b> name</b> example_base <br/> <b> position</b> 0.0 0.0 0.0 <br/> <b> size</b> 60.0 60.0 0.0 <br/> <b> rotation</b> 0.0 <br/> <b> color</b> 0 <br/> <b> oncap</b> V <br/> <b>end</b></p>

<p><b>The Weapon object</b> <br/> Creates a world weapon, or a weapon fired automatically by the world. The weapon can either be timed or be event driven. Timed weapons should use the initdelay and delay fields. Event driven weapons need to use the trigger option to define what the trigger event is. Valid trigger events are; OnCap, for flag capture events. OnSpawn, for player spawn events. OnDie, for player death events. If the weapon is to be triggered only for a specific team then the eventteam option should be used with a team number (1 to 4). An eventteam value of -1 will trigger this weapon for any team. -1 is the default eventteam value.</p>
<p><b>weapon</b> <br/> <b> name</b> example_weapon <br/> <b> position</b> 0.0 0.0 0.0 <br/> <b> rotation</b> 0.0 <br/> <b> tilt</b> 0.0 <br/> <b> initdelay</b> 10.0 <br/> <b> delay</b> 10.0 3.0 5.0 3.0 <br/> <b> type</b> V <br/> <b> trigger</b> flagcap <br/> <b> eventteam</b> V <br/> <b>end</b></p>

<p><b>The Zone object</b> <br/> Specifies a certain range in the world, and what attributes that range has.</p>
<p><b>zone</b> <br/> <b> name</b> example_zone <br/> <b> position</b> 0.0 0.0 0.0 <br/> <b> size</b> 1.0 1.0 1.0 <br/> <b> rotation</b> 0.0 <br/> # where players may spawn <br/> <b> team</b> 0 1 2 3 4 <br/> # where flag may spawn <br/> <b> flag</b> GM SW good bad <br/> # dropped team flags will fly to the closest safety zone <br/> <b> safety</b> 1 2 3 4 <br/> # attach a flag to this zone (always spawn in this zone) <br/> <b> zoneflag</b> GM 3 # type, count (type can be a team flag, ex: R*) <br/> <b>end</b></p>

 <h2>FILE SYNTAX</h2>
<p>The symbol '?' means that the item is optional.</p>
<p>The notation {a..b} means that the number of times the item can be present must be between 'a' and 'b', where '*' mean infinity. ('?' is equivalent to {0..1})</p>
<dl> 
<dt>angle := &lt;float&gt;</dt> 
 
<dt>2dpoint := &lt;float&gt; &lt;float&gt;</dt> 
 
<dt>3dpoint := &lt;float&gt; &lt;float&gt; &lt;float&gt;</dt> 
 
<dt>rgbColor := &lt;float&gt; &lt;float&gt; &lt;float&gt;</dt> 
 
<dt>alpha := &lt;float&gt;</dt> 
 
<dt>rgbaColor := rgbColor alpha? | &lt;color_name&gt; alpha?</dt> 
 
<dt>channel := &quot;red&quot; | &quot;green&quot; | &quot;blue&quot; | &quot;alpha&quot;</dt> 
 
<dt><b>(BZWReader.cxx/parseNormalObject)</b></dt> 
 
<dt>allObjects :=</dt> 
<dd>&quot;box&quot; <br/> | &quot;pyramid&quot; <br/> | &quot;base&quot; <br/> | &quot;link&quot; <br/> | &quot;teleporter&quot; <br/> | &quot;mesh&quot; <br/> | &quot;arc&quot; <br/> | &quot;meshbox&quot; <br/> | &quot;cone&quot; <br/> | &quot;meshpyr&quot; <br/> | &quot;sphere&quot; <br/> | &quot;tetra&quot; <br/> | &quot;weapon&quot; <br/> | &quot;zone&quot; <br/> | &quot;waterLevel&quot; <br/> | &quot;dynamicColor&quot; <br/> | &quot;textureMatrix&quot; <br/> | &quot;material&quot; <br/> | &quot;physics&quot; <br/> | &quot;transform&quot;</dd> 
<dt><b>(BZWReader.cxx/BZWReader::readWorldStream)</b></dt> 
<dd>Note: Blank lines and lines starting with # are discarded.</dd> 
<dt>worldStream :=</dt> 
<dd>&quot;end&quot; <br/> | allObjects <br/> | &quot;define&quot; &lt;group_name&gt; <br/> | &quot;enddef&quot; <br/> | &quot;group&quot; &lt;group_name&gt; <br/> | &quot;teleporter&quot; &lt;name&gt;? <br/> | &quot;options&quot; <br/> | &quot;include&quot; &lt;filename&gt; <br/> | &quot;world&quot;</dd> 
<dt><b>(ParseMaterial.cxx/parseMaterials)</b></dt> 
<dd></dd> 
<dt>material :=</dt> 
<dd>object <br/> | &quot;matref&quot; &lt;material_name&gt; <br/> | &quot;resetmat&quot; <br/> | &quot;dyncol&quot; &lt;dynamic_color_name&gt; <br/> | &quot;ambient&quot; rgbaColor <br/> | (&quot;diffuse&quot; | &quot;color&quot;) rgbaColor <br/> | &quot;specular&quot; rgbaColor <br/> | &quot;emission&quot; rgbaColor <br/> | &quot;shininess&quot; &lt;float&gt; <br/> | &quot;texture &lt;texture_name&gt; <br/> | &quot;notextures&quot; <br/> | &quot;addtexture&quot; &lt;texture_name&gt; <br/> | &quot;texmat&quot; &lt;matrix_name&gt; <br/> | &quot;notexalpha&quot; <br/> | &quot;notexcolor&quot; <br/> | &quot;spheremap&quot; <br/> | &quot;noradar&quot; <br/> | &quot;noshadow&quot; <br/> | &quot;noculling&quot; <br/> | &quot;nosorting&quot; <br/> | &quot;nolighting&quot; <br/> | &quot;alphathresh&quot; &lt;value&gt; <br/> | &quot;groupalpha&quot; <br/> | &quot;occluder&quot; <br/> | &quot;shader&quot; &lt;shader_name&gt; # NOT IMPLEMENTED <br/> | &quot;addshader&quot; &lt;shader_name&gt; # NOT IMPLEMENTED <br/> | &quot;noshaders&quot; # NOT IMPLEMENTED</dd> 
<dt><b>(WorldFileObject:.cxx/WorldFileObject::read)</b></dt> 
<dd></dd> 
<dt>object := &quot;name&quot; &lt;name&gt;</dt> 
<dd></dd> 
<dt><b>(WorldFileLocation.cxx/readWorldFileLocation::read)</b></dt> 
<dd></dd> 
<dt>location :=</dt> 
<dd>(&quot;pos&quot; | &quot;position&quot;) 3dpoint <br/> | &quot;size&quot; 3dpoint <br/> | (&quot;rot&quot; | &quot;rotation&quot;) &lt;float&gt; <br/> | &quot;shift&quot; 3dpoint <br/> | &quot;scale&quot; 3dpoint <br/> | &quot;shear&quot; 3dpoint <br/> | &quot;spin&quot; angle 3dpoint <br/> | &quot;xform&quot; &lt;transform_name&gt; <br/> | object</dd> 
<dt><b>(WorldFileObstacle.cxx/WorldFileObstacle::read)</b></dt> 
<dd></dd> 
<dt>obstacle :=</dt> 
<dd>&quot;drivethrough&quot; <br/> | &quot;shootthrough&quot; <br/> | &quot;passable&quot; <br/> | &quot;ricochet&quot; <br/> | location</dd> 
<dt><b>(CustomArc.cxx/CustomArc::read)</b></dt> 
<dd></dd> 
<dt>meshbox :=</dt> 
<dd>&quot;divisions&quot; &lt;integer&gt; <br/> | &quot;angle&quot; angle <br/> | &quot;ratio&quot; &lt;float&gt; <br/> | &quot;texsize&quot; &lt;float&gt; &lt;float&gt; &lt;float&gt; &lt;float&gt; <br/> | &quot;phydrv&quot; &lt;physics_driver_name&gt; <br/> | &quot;smoothbounce&quot; <br/> | &quot;flatshading&quot; <br/> | material <br/> | (&quot;top&quot; | &quot;bottom&quot; | &quot;inside&quot; | &quot;outside&quot; | &quot;startside&quot; | &quot;endside&quot;) material <br/> | obstacle</dd> 
<dt>arc :=</dt> 
<dd>&quot;divisions&quot; &lt;integer&gt; <br/> | &quot;angle&quot; angle <br/> | &quot;ratio&quot; &lt;float&gt; <br/> | &quot;texsize&quot; &lt;float&gt; &lt;float&gt; &lt;float&gt; &lt;float&gt; <br/> | &quot;phydrv&quot; &lt;physics_driver_name&gt; <br/> | &quot;smoothbounce&quot; <br/> | &quot;flatshading&quot; <br/> | material <br/> | (&quot;top&quot; | &quot;bottom&quot; | &quot;inside&quot; | &quot;outside&quot; | &quot;startside&quot; | &quot;endside&quot;) material <br/> | obstacle</dd> 
<dt><b>(CustomBase.cxx/CustomBase::read)</b></dt> 
<dd></dd> 
<dt>base :=</dt> 
<dd>&quot;color&quot; &lt;integer&gt; <br/> | obstacle</dd> 
<dt><b>(CustomBox.cxx)</b></dt> 
<dd></dd> 
<dt>box := obstacle</dt> 
<dd></dd> 
<dt><b>(CustomCone.cxx/CustomCone::read)</b></dt> 
<dd></dd> 
<dt>meshpyr :=</dt> 
<dd>&quot;divisions&quot; &lt;integer&gt; <br/> | &quot;angle&quot; &lt;float&gt; <br/> | &quot;texsize&quot; &lt;float&gt; &lt;float&gt; <br/> | &quot;phydrv&quot; &lt;physics_driver_name&gt; <br/> | &quot;smoothbounce&quot; <br/> | &quot;flatshading&quot; <br/> | material <br/> | (&quot;edge&quot; | &quot;bottom&quot; | &quot;startside&quot; | &quot;endside&quot;) material <br/> | &quot;flipz&quot; <br/> | obstacle</dd> 
<dt>cone :=</dt> 
<dd>&quot;divisions&quot; &lt;integer&gt; <br/> | &quot;angle&quot; &lt;float&gt; <br/> | &quot;texsize&quot; &lt;float&gt; &lt;float&gt; <br/> | &quot;phydrv&quot; &lt;physics_driver_name&gt; <br/> | &quot;smoothbounce&quot; <br/> | &quot;flatshading&quot; <br/> | material <br/> | (&quot;edge&quot; | &quot;bottom&quot; | &quot;startside&quot; | &quot;endside&quot;) material <br/> | obstacle</dd> 
<dt><b>(CustomDynamicColor.cxx/CustomDynamicColor::read)</b></dt> 
<dd></dd> 
<dt>dynamicColor :=</dt> 
<dd>object <br/> | channel &quot;limits&quot; &lt;float&gt; &lt;float&gt; <br/> | channel &quot;sinusoid&quot; &lt;float&gt; &lt;float&gt; &lt;float&gt; <br/> | channel &quot;clampup&quot; &lt;float&gt; &lt;float&gt; &lt;float&gt; <br/> | channel &quot;clampdown&quot; &lt;float&gt; &lt;float&gt; &lt;float&gt; <br/> | channel &quot;sequence&quot; &lt;float&gt; &lt;float&gt; (&quot;0&quot; &quot;1&quot; &quot;2&quot;){1..*}</dd> 
<dt><b>(CustomGate.cxx/CustomGate::read)</b></dt> 
<dd></dd> 
<dt>teleporter :=</dt> 
<dd>&quot;border&quot; &lt;float&gt; <br/> | &quot;horizontal&quot; # NOT IMPLEMENTED <br/> | obstacle</dd> 
<dt><b>(CustomGroup.cxx/CustomGroup::read)</b></dt> 
<dd></dd> 
<dt>group :=</dt> 
<dd>&quot;team&quot; &lt;integer&gt; <br/> | &quot;tint&quot; rgbaColor <br/> | &quot;phydrv&quot; &lt;physics_driver_name&gt; <br/> | &quot;matref&quot; &lt;material_name&gt; <br/> | obstacle</dd> 
<dt><b>(CustomLink.cxx/CustomLink::read)</b></dt> 
<dd></dd> 
<dt>teleporter_spec :=</dt> 
<dd>&lt;integer&gt; <br/> | &lt;teleporter_name_with_wildcards&gt; (&quot;:f&quot; | &quot;:b&quot;)?</dd> 
<dt>link :=</dt> 
<dd>&quot;from&quot; &lt;teleporter_spec&gt; <br/> | &quot;to&quot; &lt;teleporter_spec&gt; <br/> | object</dd> 
<dt><b>(MeshDrawInfo.cxx/MeshDrawInfo::parseDrawCmd)</b></dt> 
<dd></dd> 
<dt>drawInfoCmd :=</dt> 
<dd>&quot;points&quot; &lt;integer&gt;+ <br/> | &quot;lines&quot; &lt;integer&gt; &lt;integer&gt; &lt;integer&gt;{2}* <br/> | &quot;lineloop&quot; &lt;integer&gt; &lt;integer&gt;+ <br/> | &quot;linestrip&quot; &lt;integer&gt; &lt;integer&gt; &lt;integer{2}* <br/> | &quot;tris&quot; &lt;integer&gt; &lt;integer&gt; &lt;integer&gt; &lt;integer&gt;{3}* <br/> | &quot;tristrip&quot; &lt;integer&gt; &lt;integer&gt; &lt;integer&gt;+ <br/> | &quot;trifan&quot; &lt;integer&gt; &lt;integer&gt; &lt;integer&gt;+ <br/> | &quot;quads&quot; &lt;integer&gt; &lt;integer&gt; &lt;integer&gt; &lt;integer&gt; &lt;integer&gt;{4}* <br/> | &quot;quadstrip&quot; &lt;integer&gt; &lt;integer&gt; &lt;integer&gt;{2}+ <br/> | &quot;polygon&quot; &lt;integer&gt; &lt;integer&gt; &lt;integer&gt; &lt;integer&gt;{3}*</dd> 
<dt><b>(MeshDrawInfo.cxx/MeshDrawInfo::parseDrawSet)</b></dt> 
<dd></dd> 
<dt>drawInfoSet :=</dt> 
<dd>&quot;matref&quot; &lt;material_name&gt; <br/> | &quot;dlist&quot; <br/> | &quot;sphere&quot; 3dpoint &lt;float&gt; <br/> | drawInfoCmd</dd> 
<dt><b>(MeshDrawInfo.cxx/MeshDrawInfo::parseDrawLod)</b></dt> 
<dd></dd> 
<dt>drawInfoLod :=</dt> 
<dd>&quot;lod&quot; <br/> | &quot;lengthPerPixel&quot; &lt;float&gt; <br/> | drawInfoSet</dd> 
<dt><b>(MeshDrawInfo.cxx/MeshDrawInfo::parse)</b></dt> 
<dd></dd> 
<dt>drawInfo :=</dt> 
<dd>&quot;drawInfo&quot; <br/> | &quot;dlist&quot; <br/> | &quot;decorative&quot; <br/> | &quot;angvel&quot; &lt;float&gt; <br/> | &quot;extents&quot; 3dpoint 3dpoint <br/> | &quot;sphere&quot; 3dpoint &lt;float&gt; <br/> | &quot;corner&quot; &lt;integer&gt; &lt;integer&gt; &lt;integer&gt; <br/> | &quot;vertex&quot; 3dpoint <br/> | &quot;normal&quot; 3dpoint <br/> | &quot;texcoord&quot; &lt;float&gt; &lt;float&gt; <br/> | drawInfoLod</dd> 
<dt><b>(CustomMesh.cxx/CustomMesh::read)</b></dt> 
<dd></dd> 
<dt>mesh :=</dt> 
<dd>&quot;face&quot; <br/> | face <br/> | &quot;endface&quot; <br/> | &quot;inside&quot; 3dpoint <br/> | &quot;outside&quot; 3dpoint <br/> | &quot;vertex&quot; 3dpoint <br/> | &quot;normal&quot; 3dpoint <br/> | &quot;texcoord&quot; &lt;float&gt; &lt;float&gt; <br/> | &quot;phydrv&quot; &lt;physics_driver_name&gt; <br/> | &quot;smoothbounce&quot; <br/> | &quot;noclusters&quot; <br/> | drawInfo <br/> | material <br/> | obstacle</dd> 
<dt><b>(CustomMeshFace.cxx/CustomMeshFace::read)</b></dt> 
<dd></dd> 
<dt>face :=</dt> 
<dd>&quot;vertices&quot; &lt;integer&gt;{3..*} <br/> | &quot;normals&quot; &lt;integer&gt;{3..*} <br/> | &quot;texcoords&quot; &lt;integer&gt;{3..*} <br/> | &quot;phydrv&quot; &lt;physics_driver_name&gt; <br/> | &quot;smoothbounce&quot; <br/> | &quot;noclusters&quot; <br/> | &quot;drivethrough&quot; <br/> | &quot;shootthrough&quot; <br/> | &quot;ricochet&quot; <br/> | &quot;passable&quot; <br/> | material</dd> 
<dt><b>(CustomMeshTransform.cxx/CustomMeshTransform::read)</b></dt> 
<dd></dd> 
<dt>transform :=</dt> 
<dd>&quot;shift&quot; 3dpoint <br/> | &quot;scale&quot; 3dpoint <br/> | &quot;shear&quot; 3dpoint <br/> | &quot;spin&quot; angle 3dpoint <br/> | &quot;xform&quot; &lt;transform_name&gt; <br/> | object</dd> 
<dt><b>(CustomPhysicsDriver.cxx/CustomPhysicsDriver::read)</b></dt> 
<dd></dd> 
<dt>physics :=</dt> 
<dd>&quot;linear&quot; 3dpoint <br/> | &quot;angular&quot; &lt;float&gt; 2dpoint <br/> | &quot;radial&quot; &lt;float&gt; 2dpoint # NOT IMPLEMENTED <br/> | &quot;slide&quot; &lt;float&gt; <br/> | &quot;death&quot; &lt;string&gt; <br/> | object</dd> 
<dt><b>(CustomPyramid.cxx/CustomPyramid::read)</b></dt> 
<dd></dd> 
<dt>pyramid :=</dt> 
<dd>&quot;flipz&quot; <br/> | obstacle</dd> 
<dt><b>(CustomSphere.cxx/CustomSphere::read)</b></dt> 
<dd></dd> 
<dt>sphere :=</dt> 
<dd>&quot;divisions&quot; &lt;integer&gt; <br/> | &quot;radius&quot; &lt;float&gt; <br/> | (&quot;hemi&quot; | &quot;hemisphere&quot;) <br/> | &quot;texsize&quot; &lt;float&gt; &lt;float&gt; <br/> | &quot;phydrv&quot; &lt;physics_driver_name&gt; <br/> | &quot;smoothbounce&quot; <br/> | &quot;flatshading&quot; <br/> | material <br/> | (&quot;edge&quot; | &quot;bottom&quot;) material <br/> | obstacle</dd> 
<dt><b>(CustomTetra.cxx/CustomTetra::read)</b></dt> 
<dd>Note: At most 4 vertices can be specified. <br/> Note2: material will apply to all vertices when specified first, otherwise like &quot;normals&quot; and &quot;texcoords&quot; they apply to the previous vertex.</dd> 
<dt>tetra :=</dt> 
<dd>&quot;vertex&quot; 3dpoint <br/> | &quot;normals&quot; 3dpoint <br/> | &quot;texcoords&quot; 2dpoint <br/> | material <br/> | obstacle</dd> 
<dt><b>(CustomTextureMatrix.cxx/CustomTextureMatrix::read)</b></dt> 
<dd></dd> 
<dt>textureMatrix :=</dt> 
<dd>&quot;fixedshift&quot; 2dpoint <br/> | &quot;fixedscale&quot; 2dpoint <br/> | &quot;fixedspin&quot; angle <br/> | &quot;fixedcenter&quot; 2dpoint <br/> | &quot;shift&quot; &lt;float&gt; &lt;float&gt; <br/> | &quot;spin&quot; &lt;float&gt; <br/> | &quot;scale&quot; &lt;float&gt; &lt;float&gt; &lt;float&gt; &lt;float&gt; <br/> | &quot;center&quot; 2dpoint <br/> | object</dd> 
<dt><b>(CustomWaterLevel.cxx/CustomWaterLevel::read)</b></dt> 
<dd></dd> 
<dt>waterLevel :=</dt> 
<dd>&quot;height&quot; &lt;float&gt; <br/> | material <br/> | object</dd> 
<dt><b>(CustomWeapon.cxx/CustomWeapon::read)</b></dt> 
<dd></dd> 
<dt>weapon :=</dt> 
<dd>&quot;initdelay&quot; &lt;float&gt; <br/> | &quot;delay&quot; &lt;float&gt;{1..*} <br/> | &quot;type&quot; &lt;flag_short_name&gt; <br/> | location</dd> 
<dt><b>(CustomWorld.cxx/CustomWorld::read)</b></dt> 
<dd></dd> 
<dt>world :=</dt> 
<dd>&quot;size&quot; &lt;float&gt; <br/> | &quot;flagHeight&quot; &lt;float&gt; <br/> | object</dd> 
<dt><b>(CustomZone.cxx/CustomZone::read)</b></dt> 
<dd></dd> 
<dt>zone :=</dt> 
<dd>&quot;team&quot; &lt;integer&gt;{1..*} <br/> &quot;flag&quot; (&quot;good&quot; | &quot;bad&quot; | &lt;flag_short_name&gt;){1..*} <br/> | &quot;safety&quot; &lt;integer&gt;{1..*} <br/> | &quot;zoneflag&quot; &lt;flag_short_name&gt; &lt;integer&gt;? <br/> | location  </dd>
</dl> <h2>SEE ALSO</h2>
<p>bzflag(6), bzadmin(6), bzfs(6)</p>
