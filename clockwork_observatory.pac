screen.x = 160
screen.y = 100

thing note: show:true, found:false, x:12, y:12
thing lever: show:true, found:false, x:48, y:12
thing key: show:false, found:false, x:88, y:12
thing lens: show:false, found:false, x:120, y:12
thing dial: show:false, found:false, x:48, y:65
thing passcode: show:false, found:false, x:88, y:65
thing door: show:true, found:false, x:128, y:65

sprite s_note: (8,8) [0 0 220 220 220 220 0 0, 0 220 220 220 220 220 220 0, 220 220 0 0 220 0 0 220, 220 220 220 220 220 220 220 220, 220 220 0 220 220 220 0 220, 220 220 220 220 220 220 220 220, 220 220 0 0 220 0 0 220, 0 0 220 220 220 220 0 0]
sprite s_lever: (8,8) [0 0 0 210 210 0 0 0, 0 0 0 210 210 0 0 0, 0 0 0 210 210 0 0 0, 0 0 0 210 210 0 0 0, 0 0 0 210 210 0 0 0, 0 0 210 210 0 0 0 0, 0 210 210 0 0 0 0 0, 210 210 0 0 0 0 0 0]
sprite s_key: (8,8) [0 0 180 180 0 0 0 0, 0 180 0 0 180 0 0 0, 180 0 0 0 0 180 0 0, 0 180 0 0 180 0 180 0, 0 0 180 180 0 0 180 0, 0 0 0 0 0 180 180 0, 0 0 0 0 0 180 0 0, 0 0 0 0 0 0 0 0]
sprite s_lens: (8,8) [0 0 0 220 220 0 0 0, 0 0 220 0 0 220 0 0, 0 220 0 0 0 0 220 0, 220 0 0 0 0 0 0 220, 220 0 0 0 0 0 0 220, 0 220 0 0 0 0 220 0, 0 0 220 0 0 220 0 0, 0 0 0 220 220 0 0 0]
sprite s_dial: (8,8) [0 0 150 150 150 150 0 0, 0 150 220 220 220 220 150 0, 150 220 0 0 0 0 220 150, 150 220 0 255 255 0 220 150, 150 220 0 255 255 0 220 150, 150 220 0 0 0 0 220 150, 0 150 220 220 220 220 150 0, 0 0 150 150 150 150 0 0]
sprite s_passcode: (8,8) [0 240 240 240 240 240 240 0, 240 240 0 0 240 0 0 240, 240 240 0 0 240 0 0 240, 240 240 240 240 240 240 240 240, 240 240 0 0 0 0 240 240, 240 240 0 0 0 0 240 240, 240 240 0 0 0 0 240 240, 0 240 240 240 240 240 240 0]
sprite s_door: (8,8) [0 90 90 90 90 90 90 0, 0 90 0 0 0 0 90 0, 0 90 180 180 180 180 90 0, 0 90 180 0 0 180 90 0, 0 90 180 0 255 180 90 0, 0 90 180 0 180 180 90 0, 0 90 180 180 180 180 90 0, 0 90 90 90 90 90 90 0]

note.sprite: s_note
lever.sprite: s_lever
key.sprite: s_key
lens.sprite: s_lens
dial.sprite: s_dial
passcode.sprite: s_passcode
door.sprite: s_door

check c_aligned.false
check c_won.false

note.click:
    note.found: true
    inventory.found: note
    note.show: false

lever.click:
    lever.found: true
    inventory.found: lever
    lever.show: false

key.click:
    key.found: true
    inventory.found: key
    key.show: false

lens.click:
    lens.found: true
    inventory.found: lens
    lens.show: false

dial.click:
    dial.found: true
    inventory.found: dial
    dial.show: false

passcode.click:
    passcode.found: true
    inventory.found: passcode
    passcode.show: false

door.click:
    door.found: true
    door.show: false
    c_won.true

note in inventory:
    key.show: true

lever in inventory:
    dial.show: true

key in inventory:
    lens.show: true

dial in inventory:
    passcode.show: true

key and lever -> c_aligned.true
inventory.key and inventory.lens and inventory.passcode and inventory.lever -> door
