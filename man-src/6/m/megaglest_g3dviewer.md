---
title: "megaglest_g3dviewer(6)"
name: "megaglest_g3dviewer"
section: "6"
letter: "m"
url: "/docs/linux/man/6-megaglest_g3dviewer/"
description: "Using – G3D Model editor for the popular 3D realtime strategy game"
---

<p>Using – G3D Model editor for the popular 3D realtime strategy game</p> <h2>DESCRIPTION</h2>
<p>Using wxWidgets version [3.2.9.0]</p>
<p>megaglest_g3dviewer v3.13.0, [Using wxWidgets 3.2.9] usage:</p>
<p>megaglest_g3dviewer [G3D FILE]</p>
<p>Displays glest 3D-models and unit/projectile/splash particle systems. rotate with left mouse button, zoom with right mouse button or mousewheel. Use ctrl to load more than one particle system. Press R to restart particles, this also reloads all files if they are changed.</p>
<p>optionally you may use any of the following: Parameter: Description: <b>----------------------</b> <b>------------</b> <b>--help</b> displays this help text. <b>--load-unit</b>=<i>x</i></p>
<dl> 
<dt>Auto load the unit / skill information specified</dt> 
<dd>in path/filename x Where x is a g3d filename to load separated with a comma and one or more skill names to try loading: example:</dd>
<dd>megaglest_g3dviewer <b>--load-unit</b>=<i>techs</i>/megapack/factions/tech/units/battle_machine,attack_skill,stop_skill</dd></dl>
<p><b>--load-model</b>=<i>x</i> Auto load the model specified in path/filename x</p>
<dl> 
<dt>Where x is a g3d filename to load:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--load-model</b>=<i>techs</i>/megapack/factions/tech/units/battle_machine/models/battle_machine_dying.g3d</dd></dl>
<p><b>--load-model-animation-value</b>=<i>x</i> Animation value when loading a model</p>
<dl> 
<dt>Where x is a decimal value from <b>-1</b>.0 to 1.0:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--load-model-animation-value</b>=<i>0</i>.5</dd></dl>
<p><b>--auto-screenshot</b>=<i>x</i></p>
<dl> 
<dt>Automatically takes a screenshot of the items you</dt> 
<dd>are loading. Where x is a comma-delimited list of one or more</dd> 
<dt>of the optional settings:</dt> 
<dd>transparent, enable_grid, enable_wireframe, enable_normals, disable_grid, disable_wireframe, disable_normals, saveas-&lt;filename&gt;, resize-wxh example:</dd>
<dd>megaglest_g3dviewer <b>--auto-screenshot</b>=<i>transparent</i>,disable_grid,saveas-test.png,resize-800x600 <b>--load-model</b>=<i>techs</i>/megapack/factions/tech/units/battle_machine/models/battle_machine_dying.g3d</dd></dl>
<p><b>--load-particle</b>=<i>x</i></p>
<dl> 
<dt>Auto load the particle specified in path/filename x</dt> 
<dd>Where x is a Particle XML filename to load: example:</dd>
<dd>megaglest_g3dviewer <b>--load-particle</b>=<i>techs</i>/megapack/factions/persian/units/genie/glow_particles.xml</dd></dl>
<p><b>--load-projectile-particle</b>=<i>x</i></p>
<dl> 
<dt>Auto load the projectile particle specified in</dt> 
<dd>path/filename x Where x is a Projectile Particle Definition XML</dd> 
<dt>filename to load:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--load-projectile-particle</b>=<i>techs</i>/megapack/factions/persian/units/genie/particle_proj.xml</dd></dl>
<p><b>--load-splash-particle</b>=<i>x</i></p>
<dl> 
<dt>Auto load the splash particle specified in</dt> 
<dd>path/filename x Where x is a Splash Particle Definition XML</dd> 
<dt>filename to load:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--load-splash-particle</b>=<i>techs</i>/megapack/factions/persian/units/genie/particle_splash.xml</dd></dl>
<p><b>--load-particle-loop-value</b>=<i>x</i></p>
<dl> 
<dt>Particle loop value when loading one or more</dt> 
<dd>particles Where x is an integer value from 1 to particle count: example:</dd>
<dd>megaglest_g3dviewer <b>--load-particle-loop-value</b>=<i>25</i></dd></dl>
<p><b>--zoom-value</b>=<i>x</i> Zoom value when loading a model</p>
<dl> 
<dt>Where x is a decimal value from 0.1 to 10.0:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--zoom-value</b>=<i>4</i>.2</dd></dl>
<p><b>--rotate-x-value</b>=<i>x</i> X Coordinate Rotation value when loading a model</p>
<dl> 
<dt>Where x is a decimal value from <b>-10</b>.0 to 10.0:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--rotate-x-value</b>=<i>2</i>.2</dd></dl>
<p><b>--rotate-y-value</b>=<i>x</i> Y Coordinate Rotation value when loading a model</p>
<dl> 
<dt>Where x is a decimal value from <b>-10</b>.0 to 10.0:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--rotate-y-value</b>=<i>2</i>.2</dd></dl>
<p><b>--screenshot-format</b>=<i>x</i> Specify which image format to use for screenshots.</p>
<dl> 
<dt>Where x is one of the following supported formats</dt> 
<dd>png,jpg,tga,bmp *NOTE: png is the default (and supports transparency) example:</dd>
<dd>megaglest_g3dviewer <b>--screenshot-format</b>=<i>jpg</i></dd></dl>
<p>Invalid argument: <b>--version</b></p>
<p>megaglest_g3dviewer v3.13.0, [Using wxWidgets 3.2.9] usage:</p>
<p>megaglest_g3dviewer [G3D FILE]</p>
<p>Displays glest 3D-models and unit/projectile/splash particle systems. rotate with left mouse button, zoom with right mouse button or mousewheel. Use ctrl to load more than one particle system. Press R to restart particles, this also reloads all files if they are changed.</p>
<p>optionally you may use any of the following: Parameter: Description: <b>----------------------</b> <b>------------</b> <b>--help</b> displays this help text. <b>--load-unit</b>=<i>x</i></p>
<dl> 
<dt>Auto load the unit / skill information specified</dt> 
<dd>in path/filename x Where x is a g3d filename to load separated with a comma and one or more skill names to try loading: example:</dd>
<dd>megaglest_g3dviewer <b>--load-unit</b>=<i>techs</i>/megapack/factions/tech/units/battle_machine,attack_skill,stop_skill</dd></dl>
<p><b>--load-model</b>=<i>x</i> Auto load the model specified in path/filename x</p>
<dl> 
<dt>Where x is a g3d filename to load:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--load-model</b>=<i>techs</i>/megapack/factions/tech/units/battle_machine/models/battle_machine_dying.g3d</dd></dl>
<p><b>--load-model-animation-value</b>=<i>x</i> Animation value when loading a model</p>
<dl> 
<dt>Where x is a decimal value from <b>-1</b>.0 to 1.0:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--load-model-animation-value</b>=<i>0</i>.5</dd></dl>
<p><b>--auto-screenshot</b>=<i>x</i></p>
<dl> 
<dt>Automatically takes a screenshot of the items you</dt> 
<dd>are loading. Where x is a comma-delimited list of one or more</dd> 
<dt>of the optional settings:</dt> 
<dd>transparent, enable_grid, enable_wireframe, enable_normals, disable_grid, disable_wireframe, disable_normals, saveas-&lt;filename&gt;, resize-wxh example:</dd>
<dd>megaglest_g3dviewer <b>--auto-screenshot</b>=<i>transparent</i>,disable_grid,saveas-test.png,resize-800x600 <b>--load-model</b>=<i>techs</i>/megapack/factions/tech/units/battle_machine/models/battle_machine_dying.g3d</dd></dl>
<p><b>--load-particle</b>=<i>x</i></p>
<dl> 
<dt>Auto load the particle specified in path/filename x</dt> 
<dd>Where x is a Particle XML filename to load: example:</dd>
<dd>megaglest_g3dviewer <b>--load-particle</b>=<i>techs</i>/megapack/factions/persian/units/genie/glow_particles.xml</dd></dl>
<p><b>--load-projectile-particle</b>=<i>x</i></p>
<dl> 
<dt>Auto load the projectile particle specified in</dt> 
<dd>path/filename x Where x is a Projectile Particle Definition XML</dd> 
<dt>filename to load:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--load-projectile-particle</b>=<i>techs</i>/megapack/factions/persian/units/genie/particle_proj.xml</dd></dl>
<p><b>--load-splash-particle</b>=<i>x</i></p>
<dl> 
<dt>Auto load the splash particle specified in</dt> 
<dd>path/filename x Where x is a Splash Particle Definition XML</dd> 
<dt>filename to load:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--load-splash-particle</b>=<i>techs</i>/megapack/factions/persian/units/genie/particle_splash.xml</dd></dl>
<p><b>--load-particle-loop-value</b>=<i>x</i></p>
<dl> 
<dt>Particle loop value when loading one or more</dt> 
<dd>particles Where x is an integer value from 1 to particle count: example:</dd>
<dd>megaglest_g3dviewer <b>--load-particle-loop-value</b>=<i>25</i></dd></dl>
<p><b>--zoom-value</b>=<i>x</i> Zoom value when loading a model</p>
<dl> 
<dt>Where x is a decimal value from 0.1 to 10.0:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--zoom-value</b>=<i>4</i>.2</dd></dl>
<p><b>--rotate-x-value</b>=<i>x</i> X Coordinate Rotation value when loading a model</p>
<dl> 
<dt>Where x is a decimal value from <b>-10</b>.0 to 10.0:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--rotate-x-value</b>=<i>2</i>.2</dd></dl>
<p><b>--rotate-y-value</b>=<i>x</i> Y Coordinate Rotation value when loading a model</p>
<dl> 
<dt>Where x is a decimal value from <b>-10</b>.0 to 10.0:</dt> 
<dd>example:</dd>
<dd>megaglest_g3dviewer <b>--rotate-y-value</b>=<i>2</i>.2</dd></dl>
<p><b>--screenshot-format</b>=<i>x</i> Specify which image format to use for screenshots.</p>
<dl> 
<dt>Where x is one of the following supported formats</dt> 
<dd>png,jpg,tga,bmp *NOTE: png is the default (and supports transparency) example:</dd>
<dd>megaglest_g3dviewer <b>--screenshot-format</b>=<i>jpg</i></dd></dl>
