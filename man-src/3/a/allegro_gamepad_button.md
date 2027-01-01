---
title: "ALLEGRO_GAMEPAD_BUTTON(3)"
name: "allegro_gamepad_button"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_gamepad_button/"
description: "ALLEGRO_GAMEPAD_BUTTON – Allegro 5 API"
---

<p>ALLEGRO_GAMEPAD_BUTTON – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef enum ALLEGRO_GAMEPAD_BUTTON
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_BUTTON_A - A button</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_BUTTON_B - B button</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_BUTTON_X - X button</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_BUTTON_Y - Y button</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_BUTTON_LEFT_SHOULDER - left shoulder button</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_BUTTON_RIGHT_SHOULDER - right shoulder button</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_BUTTON_BACK - back button (also called select sometimes)</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_BUTTON_START - start button</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_BUTTON_GUIDE - guide/home button (this sometimes is intercepted on the OS level, so do not rely on being able to handle it)</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_BUTTON_LEFT_THUMB - button on the left thumb stick</dd> 
<dt>•</dt> 
<dd>ALLEGRO_GAMEPAD_BUTTON_RIGHT_THUMB - button on the right thumb stick</dd>
</dl> <h2>SINCE</h2>
<p>5.2.11</p> <h2>SEE ALSO</h2>
<p>al_set_joystick_mappings(3alleg5), ALLEGRO_JOYSTICK_TYPE(3alleg5)</p> <p><i>[Unstable API]:</i> New API.</p>
