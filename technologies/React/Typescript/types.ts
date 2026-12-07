const const_number: number = 10
const const_string: string = "Hello"
const const_boolean: boolean = true
const const_null: null = null


const user: { name: string; age: number } = { name: "Alex", age: 20 }


type UserType = { 
    name: string; 
    age: number;
    car?: { color: string }
}
interface UserInterface {
    name: string; 
    age: number;
    car?: { color: string }
}


const const_array1: string[] = ["1", "2", "3"]
const const_array2: Array<string> = ["1", "2", "3"]


interface UserInList {
    name: string;
    age: number;
    hasJob: boolean;
    getMoreInfo: ( config: any ) => Info ;
}
interface Config {
    status: string;
}
interface Info {
    data: number;
}

const users_array: Array<UserInList> = [
    { 
        name: "Alex",
        age: 20,
        hasJob: true,
        getMoreInfo: (config: any): Info => {
            if (config.status === "ok") {
                return { data: 11 }
            }
            return { data: 0 }
        }
    },
    {
        name: "Mathew",
        age: 25,
        hasJob: false,
        getMoreInfo: (config: any): Info => {
            if (config.status === "ok") {
                return { data: 11 }
            }
            return { data: 0 }
        }
    }
]


type StatusLiteral = "good" | "bad" | "normal"
function getStatus(status: StatusLiteral): {data: number} {
    if (status === "good") {
        return { data: 1}
    } else {
        return { data: 0}
    }
}


type User = {
    name: string;
    age: number;
    carColor: string;
}
type UserCar = Omit<User, "name" | "age">