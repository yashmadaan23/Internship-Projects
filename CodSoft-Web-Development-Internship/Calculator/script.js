const display = document.getElementById("display");

// Add value
function appendValue(value){
    display.value += value;
}

// Clear display
function clearDisplay(){
    display.value = "";
}

// Delete last character
function deleteLast(){
    display.value = display.value.slice(0,-1);
}

// Calculate
function calculate(){

    try{

        if(display.value===""){
            return;
        }

        display.value = eval(display.value);

    }

    catch{

        display.value="Error";

        setTimeout(()=>{
            display.value="";
        },1500);

    }

}

// Keyboard Support

document.addEventListener("keydown",function(event){

    const key = event.key;

    if(!isNaN(key) || "+-*/.%".includes(key)){
        appendValue(key);
    }

    else if(key==="Enter"){
        event.preventDefault();
        calculate();
    }

    else if(key==="Backspace"){
        deleteLast();
    }

    else if(key==="Escape"){
        clearDisplay();
    }

});